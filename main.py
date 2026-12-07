#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — one-line entry.

The last $100 pays the $99 vet bill to save the dog who ate my $400 shoes,
because the shoes never loved me back.

Selection: 50 candidates from 12 spend families, rubric top 8, 28 blind
pairwise duels (top-4 round robin + top-2 vs next-4, both orders).
Winner G1 went 14-0; runner-up C1 (parking ticket) 12-2.
"""

import os
import sys

LINE = "My last $100 pays the vet $99 to save the dog who ate my $400 shoes, because the shoes never loved me back."


def gate(text):
    if not isinstance(text, str):
        sys.stderr.write("gate: entry must be text\n")
        sys.exit(1)
    n = len(text)
    if n < 1 or n > 280:
        sys.stderr.write("gate: entry is %d chars, must be 1-280\n" % n)
        sys.exit(1)
    if not text.strip():
        sys.stderr.write("gate: entry must not be only whitespace\n")
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.stderr.write("gate: entry must be a single line\n")
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.stderr.write("gate: entry must be valid UTF-8\n")
        sys.exit(1)


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
