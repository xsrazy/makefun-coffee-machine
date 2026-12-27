#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday entry.

Writes the winning one-line excuse to /output/entry.txt as UTF-8,
exactly 91 characters, one line, no trailing newline.
"""

import os

ENTRY = (
    "My grinder found a decaf bean this Monday and is trying to grind "
    "the caffeine back into it."
)


def checked_entry() -> str:
    """Return the entry after confirming it fits the 1-160 character gate.

    The winning line is exactly 91 characters; pin that length so an
    accidental edit to the line fails loudly instead of shipping.
    """
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    if len(ENTRY) != 91:
        raise ValueError(f"entry length {len(ENTRY)} is not the winning 91")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    return ENTRY


def main() -> None:
    entry = checked_entry()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
