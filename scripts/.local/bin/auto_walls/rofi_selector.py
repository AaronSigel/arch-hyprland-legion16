#!/usr/bin/env python3
from __future__ import annotations

import subprocess

from _lib import apply_selected, ensure_config, notify, relative_choices, shutil_which


def main() -> None:
    if shutil_which("rofi") is None:
        notify("Wallpaper selector unavailable", "rofi is not installed")
        return

    config = ensure_config()
    choices = relative_choices()
    if not choices:
        notify("Wallpaper selector", "No wallpapers found")
        return

    command = ["rofi", "-dmenu", "-i", "-p", "Wallpaper"]
    rofi_theme = config.get("rofi_theme")
    if rofi_theme:
        command += ["-theme", rofi_theme]

    selection = subprocess.run(
        command,
        input="\n".join(label for label, _ in choices),
        capture_output=True,
        text=True,
        check=False,
    ).stdout.strip()

    if not selection:
        return

    mapping = dict(choices)
    if selection not in mapping:
        notify("Wallpaper selector", "Unknown selection")
        return

    apply_selected(mapping[selection])


if __name__ == "__main__":
    main()
