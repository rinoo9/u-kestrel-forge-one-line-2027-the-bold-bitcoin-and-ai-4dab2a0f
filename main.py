"""One Line 2027 — The Bold Bitcoin and AI.

Writes a single bold sentence about Bitcoin and AI in 2027 to
/output/entry.txt. Pure standard library, deterministic: the same
bytes on every run.
"""

import os

ENTRY = (
    "By 2027, AI agents will settle Bitcoin between themselves a "
    "thousand times a second — and the last human trader will still "
    "be waiting for his bank to open on Monday."
)

LIMIT = 200


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= LIMIT, "entry exceeds the 200 character limit"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        assert handle.read().strip() == line, "written entry does not match"
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
