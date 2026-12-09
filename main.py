#!/usr/bin/env python3
"""Describe Your Cat (One Line).

Writes a single-line cat description to /output/entry.txt.
Python 3, standard library only; deterministic output.
"""

import hashlib
import os

ENTRY = "Biscuit, a one-eyed ginger tom, steals one sock a night at 3 a.m., drags it under the fridge, and yowls until someone applauds the heist."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"Entry must be 1-200 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH} (sha256 {digest})")


if __name__ == "__main__":
    main()
