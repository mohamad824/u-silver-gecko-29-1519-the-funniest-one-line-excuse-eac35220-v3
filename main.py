#!/usr/bin/env python3
import os
import sys

EXCUSE = "Sorry, I was stress-testing the new focus technique on the quarterly synergy deck, slide 43 - it worked perfectly, it just worked on me."
LIMIT = 160


def main():
    if len(EXCUSE) > LIMIT:
        sys.stderr.write("excuse exceeds %d characters\n" % LIMIT)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())