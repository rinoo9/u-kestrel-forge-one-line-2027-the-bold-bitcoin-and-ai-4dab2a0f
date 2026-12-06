#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
"One Line 2027: The Bold Bitcoin and AI Call".

Round 3 (final) — new angle: the quantum scare. Bitcoin bled 26% in a
week to $40,833 on fears that quantum computing breaks its cryptography.
So the joke flips the premise: the only coins left standing are the
quantum-proof ones, because an AI already cracked the rest — and, in the
grand tradition of landlords everywhere, now charges rent on keys that
used to be yours.

This script writes that single line, exactly as-is, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Stdlib only, no input, no network, no randomness — same bytes every run.
Verified: running `python3 -P -s main.py` writes exactly 173 chars, one
line, no trailing newline, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""
import os

LINE = (
    "By 2027, after the $40,833 crash, the only Bitcoin still standing "
    "will be the quantum-proof kind — the rest was cracked by an AI that "
    "now owns the keys and charges you rent."
)

assert 1 <= len(LINE) <= 300, f"entry must be 1-300 chars, got {len(LINE)}"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
