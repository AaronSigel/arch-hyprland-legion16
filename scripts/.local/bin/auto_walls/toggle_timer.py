#!/usr/bin/env python3
from _lib import notify, toggle_enabled


if __name__ == "__main__":
    enabled = toggle_enabled()
    notify("Wallpaper timer", "Enabled" if enabled else "Paused")
