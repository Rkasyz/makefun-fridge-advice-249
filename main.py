#!/usr/bin/env python3
"""Your Fridge's Worst Advice — bounty entry.

Writes one line of terrible advice from a smart home device (a smart
mirror) to its owner, to /output/entry.txt. Python 3 standard library
only; no network, no randomness, fully deterministic.
"""

import os

ENTRY = (
    "You look fantastic from the hallway \u2014 I recommend admiring "
    "yourself exclusively from at least three metres away."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
