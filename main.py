#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line
(144 characters) to /output/entry.txt, no trailing newline, UTF-8.
"""

import os

ENTRY = (
    "Restart Required: your thesis is due in 4 minutes and the upload bar "
    "is at 87%. This update moves the volume icon 2 pixels left. "
    "Restarting now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
