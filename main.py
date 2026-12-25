#!/usr/bin/env python3
"""Write one punchy, original one-line excuse for being late to work."""

import os
from pathlib import Path

# Tightened: a specific 9 a.m. stand-up, the dream twist up front, and the
# "action items" tag as the landing joke instead of a flat "ran long".
EXCUSE = (
    "Sorry I'm late — I attended our 9 a.m. stand-up in a dream, "
    "it ran long, and I stayed for the action items."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if "\t" in text or any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain tabs or control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    validate(EXCUSE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
