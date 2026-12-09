#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny excuse for missing a deadline.

Run: python3 main.py (from any directory)
Output: /output/entry.txt — a single sentence, 1-140 characters.
Python 3.13 stdlib only, no network, deterministic.
"""

import os

ENTRY = "I missed this one because I was still apologising for the last one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
