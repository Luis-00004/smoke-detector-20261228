#!/usr/bin/env python3
"""Write a one-line restaurant review, translated from smoke-detector beeps.

Stdlib only. Writes the single review line to /output/entry.txt as UTF-8.
"""
import os
import sys

LINE = (
    "Translated from beeps: appetizer, 'concerning'; "
    "entrée, 'evacuate'; and the chef still asked if anyone wanted seconds."
)


def main() -> int:
    if not (1 <= len(LINE) <= 180):
        raise ValueError(f"line must be 1-180 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("line must not be whitespace only")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
