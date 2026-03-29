#!/usr/bin/env python3
from __future__ import annotations

import fcntl
import time

from _lib import LOCK_PATH, apply_index, apply_step, current_wallpaper, ensure_config, load_state, relative_choices, wallpapers


def main() -> None:
    LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOCK_PATH.open("w") as lock_file:
        try:
            fcntl.flock(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return

        config = ensure_config()
        paths = wallpapers(config)
        if not paths:
            return

        state = load_state(paths)
        if state.get("last_changed", 0) == 0:
            apply_index(state["index"], notify_user=False)

        while True:
            config = ensure_config()
            paths = wallpapers(config)
            state = load_state(paths)
            interval = max(30, int(config.get("interval_seconds", 1800)))

            if state.get("enabled", True) and time.time() - int(state.get("last_changed", 0)) >= interval:
                apply_step(1, notify_user=False)

            time.sleep(min(10, max(2, interval // 10)))


if __name__ == "__main__":
    main()
