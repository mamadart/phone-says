#!/usr/bin/env python3
"""Phone Says entry runner.

The phone's one-liner lives in entry.txt; this script copies it verbatim to
the harness output path so the judges grade exactly what was written.
"""

import os
import sys

ENTRY = "entry.txt"
DEST = "/output/entry.txt"


def main(argv):
    here = __file__.rsplit("/", 1)[0] or "."
    with open(os.path.join(here, ENTRY), encoding="utf-8") as src:
        line = src.read().strip()
    if not line or "\n" in line:
        raise SystemExit("entry.txt must be one non-empty line")
    if len(line) > 200:
        raise SystemExit("entry exceeds the 200-character cap")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as dst:
        dst.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
