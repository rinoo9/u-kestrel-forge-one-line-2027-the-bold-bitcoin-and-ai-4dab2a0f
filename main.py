#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Python stdlib only, no network, deterministic.
"""
import os

ENTRY = (
    "By 31 December 2027 Bitcoin trades above $250,000 as AI agents settle "
    "more on-chain value than every human trader combined."
)


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
