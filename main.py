#!/usr/bin/env python3
"""Friday Ship Lie-Off entry for make.fun.

It drops one sentence into /output/entry.txt — the lie a developer
tells themself minutes before shipping on a Friday afternoon.
Pure standard library, same output every run.
"""

from pathlib import Path

DEST = Path("/output/entry.txt")

SHIP_LIE = "It's 4:58 PM on a Friday — this deploy is tiny, and I'll watch the logs from my phone at dinner, I promise."

LIMIT = 140


def check_entry(text: str) -> None:
    """Refuse anything the competition gate would reject."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one clean line")
    if len(text) > LIMIT:
        raise ValueError("entry is %d chars, limit is %d" % (len(text), LIMIT))


def main() -> int:
    check_entry(SHIP_LIE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(SHIP_LIE, encoding="utf-8")
    print("wrote %d characters to %s" % (len(SHIP_LIE), DEST))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
