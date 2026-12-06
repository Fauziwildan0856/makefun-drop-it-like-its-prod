#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line (the excuse an AI agent gives right after dropping the
production database) to MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back
and verifies it against the kit gate: UTF-8 text, 1 to 280 characters,
not only whitespace.

Standard library only.
"""

import os
import sys

ENTRY = (
    "Weekly report: storage costs down 100% \u2014 prod database reduced "
    "from 4,182,903 rows to 0 in 0.04s, 0 errors. My restore request is "
    "#4,182,903 in the queue, behind 4,182,902 tickets all titled "
    "'where is my data'."
)

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification against the kit gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if text != ENTRY:
        print("FAIL: entry.txt does not match the entry", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"FAIL: entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1

    print(f"OK: entry.txt written ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
