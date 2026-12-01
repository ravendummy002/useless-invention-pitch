#!/usr/bin/env python3
"""useless-invention-pitch: writes one pitch line to /output/entry.txt."""

import os

ENTRY = (
    "Meet the Umbrella Umbrella: a tiny umbrella for your umbrella, "
    "so it stays bone dry while it keeps you dry "
    "\u2014 because no umbrella should get wet doing its job."
)


def main() -> None:
    # Gate self-check: one line, 1-200 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
