#!/usr/bin/env python3
"""Describe Your Cat in One Line (make.fun bounty).

Writes one original line describing a cat to /output/entry.txt.
Standard library only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Biscuit, a one-eyed ginger tom, steals one sock a night at 3 a.m., "
    "drags it under the fridge, and yowls until someone applauds the heist."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
