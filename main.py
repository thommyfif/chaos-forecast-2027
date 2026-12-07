#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun bounty entry.

Writes one line forecasting how chaotic the 2027 economic crisis gets:
one concrete scene, one number, one thing people will say when it hits.
Writes to /output/entry.txt. Gate: UTF-8 text, 1-140 characters, one line.
"""

import os
import sys

LINE = "March 2027: eggs $12 a dozen, the food-bank queue wraps the block twice, and your neighbour says, 'At least the rent's still due on time.'"
MAX_CHARS = 140


def main():
    if "\n" in LINE or "\r" in LINE:
        sys.exit("entry must be a single line")
    if not 1 <= len(LINE) <= MAX_CHARS:
        sys.exit("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(LINE)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        sys.exit("entry.txt does not match the guarded line")


if __name__ == "__main__":
    main()
