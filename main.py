#!/usr/bin/env python3
"""Release Notes From Real Life — writes one brutally honest changelog line.

The entry is a single line (<=160 characters) written to /output/entry.txt,
exactly as the competition's gate requires: UTF-8 text, 1-160 characters.
"""

import os

ENTRY = (
    "v0.0.1 — Gym membership renewed for a third year. "
    "Visits this year: 0. "
    "The membership works perfectly. "
    "The member remains the bug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
