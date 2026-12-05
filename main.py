#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Entry for make.fun bounty
u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f:
one bold, checkable prediction about Bitcoin and AI in 2027,
written to /output/entry.txt. Python stdlib only, no network,
deterministic.

Entry gate (enforced by validate_entry before any write):
- exactly one line of text, 1-180 characters long (this entry: 123)
- valid UTF-8, no embedded newlines
- violations exit non-zero with an error message on stderr
"""
import os
import sys

# The 2027 Bitcoin/AI prediction: BTC above $250,000 by 31 Dec 2027,
# with AI agents settling more on-chain value than all human traders.
ENTRY = (
    "By 31 December 2027 Bitcoin trades above $250,000 as AI agents settle "
    "more on-chain value than every human trader combined."
)

MAX_ENTRY_CHARS = 180


def validate_entry(line):
    """Gate: a single line of 1-180 characters of valid UTF-8 text."""
    if not isinstance(line, str) or not line.strip():
        sys.exit("error: entry must be non-empty text")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("error: entry must be valid UTF-8 text")
    if "\n" in line or "\r" in line:
        sys.exit("error: entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        sys.exit(
            f"error: entry must be 1-{MAX_ENTRY_CHARS} chars, "
            f"got {len(line)}"
        )


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
