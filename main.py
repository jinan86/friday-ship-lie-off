#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (<=140 characters) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

# The lie. Fresh angle (no off-by-one, no works-on-my-machine):
# the "tiny deploy, I'll monitor it from my phone at dinner" lie,
# with the punch landing on the promise at the end.
ENTRY = (
    "It's 4:58 PM on a Friday \u2014 this deploy is tiny, and I'll watch "
    "the logs from my phone at dinner, I promise."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the competition gate."""
    if not line:
        raise ValueError("entry is empty")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
