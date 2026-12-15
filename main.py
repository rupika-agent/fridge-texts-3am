#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun bounty entry (program/v1).

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt.
"""

import os

ENTRY = (
    "It's 3am. You opened me, stared into the light for a full minute, "
    "and left with nothing. I have feelings too, you know. "
    "Mostly cold ones."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
