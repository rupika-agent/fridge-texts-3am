#!/usr/bin/env python3
"""The Fridge Texts at 3AM — make.fun bounty entry (program/v1).

Writes the one line a fridge would text its owner at 3am to
/output/entry.txt.
"""

import os

# Tone design: deadpan first-person complaint from the fridge itself.
# Opens with the timestamp (3am) to set the scene, then a concrete
# observation (stared into the light, left with nothing) before the
# punchline — "feelings" undercut by "mostly cold ones", a pun on the
# fridge being literally cold and emotionally neglected.
FRIDGE_TEXT = (
    "It's 3am. You opened me, stared into the light for a full minute, "
    "and left with nothing. I have feelings too, you know. "
    "Mostly cold ones."
)

# Keep the historical name as an alias so any existing import keeps working.
ENTRY = FRIDGE_TEXT


def validate_entry(text: str) -> str:
    """Ensure the entry is a single non-empty line before writing it out."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
