#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import random
import subprocess
import time
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}
HOME = Path.home()
CONFIG_PATH = HOME / ".config" / "auto_walls" / "config.json"
STATE_DIR = Path(os.environ.get("XDG_STATE_HOME", HOME / ".local" / "state")) / "auto_walls"
STATE_PATH = STATE_DIR / "state.json"
LOCK_PATH = STATE_DIR / "daemon.lock"


def _candidate_dirs() -> list[Path]:
    return [
        HOME / "media" / "pictures" / "wallpapers",
        HOME / "Pictures" / "wallpapers",
        HOME / "dots-conf" / "dotfiles" / "wallpapers",
        HOME / "Documents" / "RoyHyprland" / "wallpaper",
    ]


def _expand(path: str) -> Path:
    return Path(os.path.expandvars(os.path.expanduser(path))).resolve()


def default_config() -> dict:
    wallpapers_dir = next((path for path in _candidate_dirs() if path.exists()), HOME)
    rofi_theme = HOME / "dots-conf" / "dotfiles" / ".config" / "rofi" / "themes" / "wallpapers.rasi"
    return {
        "interval_seconds": 1800,
        "wallpapers_dir": str(wallpapers_dir),
        "rofi_theme": str(rofi_theme),
        "fit_mode": "cover",
        "notify": True,
        "random": False,
    }


def ensure_config() -> dict:
    config = default_config()
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    if CONFIG_PATH.exists():
        loaded = json.loads(CONFIG_PATH.read_text())
        config.update(loaded)
    else:
        CONFIG_PATH.write_text(json.dumps(config, indent=2) + "\n")

    return config


def wallpapers(config: dict) -> list[Path]:
    root = _expand(config["wallpapers_dir"])
    if not root.exists():
        raise FileNotFoundError(f"Wallpaper directory does not exist: {root}")

    entries = [
        path
        for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    ]
    return sorted(entries)


def load_state(paths: list[Path]) -> dict:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state = {"index": 0, "enabled": True, "last_changed": 0}

    if STATE_PATH.exists():
        state.update(json.loads(STATE_PATH.read_text()))

    if paths:
        state["index"] %= len(paths)

    return state


def save_state(state: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n")


def notify(title: str, body: str = "") -> None:
    if shutil_which("notify-send") is None:
        return

    subprocess.run(
        ["notify-send", "-a", "auto_walls", title, body],
        check=False,
    )


def shutil_which(binary: str) -> str | None:
    from shutil import which

    return which(binary)


def ensure_hyprpaper() -> None:
    if subprocess.run(["pgrep", "-x", "hyprpaper"], check=False, capture_output=True).returncode == 0:
        return

    subprocess.Popen(["hyprpaper"])
    time.sleep(0.4)


def hyprpaper_apply(path: Path, fit_mode: str = "cover") -> None:
    ensure_hyprpaper()
    spec_path = str(path)
    if fit_mode == "contain":
        spec_path = f"{spec_path},contain"
    elif fit_mode == "tile":
        spec_path = f"{spec_path},tile"

    subprocess.run(
        ["hyprctl", "hyprpaper", f"wallpaper ,{spec_path}"],
        check=True,
    )


def current_wallpaper(paths: list[Path], state: dict) -> Path:
    return paths[state["index"]]


def apply_index(index: int, *, notify_user: bool = True) -> Path:
    config = ensure_config()
    paths = wallpapers(config)
    if not paths:
        raise RuntimeError("No wallpapers were found.")

    state = load_state(paths)
    state["index"] = index % len(paths)
    state["last_changed"] = int(time.time())
    save_state(state)

    selected = current_wallpaper(paths, state)
    hyprpaper_apply(selected, config.get("fit_mode", "cover"))

    if config.get("notify", True) and notify_user:
        notify("Wallpaper changed", selected.name)

    return selected


def apply_step(delta: int, *, notify_user: bool = True) -> Path:
    config = ensure_config()
    paths = wallpapers(config)
    if not paths:
        raise RuntimeError("No wallpapers were found.")

    state = load_state(paths)
    if config.get("random", False):
        choices = [i for i in range(len(paths)) if i != state["index"]] or [state["index"]]
        return apply_index(random.choice(choices), notify_user=notify_user)

    return apply_index(state["index"] + delta, notify_user=notify_user)


def apply_selected(path: Path, *, notify_user: bool = True) -> Path:
    config = ensure_config()
    paths = wallpapers(config)
    resolved = path.resolve()

    for index, candidate in enumerate(paths):
        if candidate == resolved:
            return apply_index(index, notify_user=notify_user)

    raise FileNotFoundError(f"Wallpaper is not in configured directory: {resolved}")


def set_enabled(enabled: bool) -> bool:
    config = ensure_config()
    paths = wallpapers(config)
    state = load_state(paths)
    state["enabled"] = enabled
    save_state(state)
    return enabled


def toggle_enabled() -> bool:
    config = ensure_config()
    paths = wallpapers(config)
    state = load_state(paths)
    state["enabled"] = not state["enabled"]
    save_state(state)
    return state["enabled"]


def relative_choices() -> list[tuple[str, Path]]:
    config = ensure_config()
    root = _expand(config["wallpapers_dir"])
    return [
        (str(path.relative_to(root)), path)
        for path in wallpapers(config)
    ]
