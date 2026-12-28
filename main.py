#!/usr/bin/env python3
"""Write a one-line restaurant review, translated from smoke-detector beeps.

The joke is a course-by-course beep translation: the detector is treated
as the kitchen's only honest critic, and each course is rendered in its
own alarm vocabulary. The appetizer earns a wary "concerning"; by the
entrée the verdict has escalated from opinion to instruction —
"evacuate" — while the chef, oblivious to his own alarm, still offers
seconds. That gap between the escalating detector and the unbothered
kitchen is the scathing part: the building is reviewing the meal more
accurately than anyone seated at a table.

Validation keeps the entry honest to its format before anything is
written: the line must be 1-180 characters, must not be whitespace
only, and must contain no newline, so the output is always exactly one
review line. Stdlib only. Writes that single line to /output/entry.txt
as UTF-8, creating /output if needed, so repeat runs are byte-identical.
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
