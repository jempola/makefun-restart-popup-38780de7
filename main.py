#!/usr/bin/env python3
"""Entry for 'Restart Required to Update: The Honest One-Line Popup'.

Writes exactly one brutally honest popup line to /output/entry.txt
(no trailing newline). Stdlib only, no network, no input files.
"""

import os

LINE = (
    "Restart required. Your 40 unsaved tabs will close now \u2014 including "
    "the resignation letter you rewrote 11 times and never sent. "
    "The update, unlike you, is committed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
