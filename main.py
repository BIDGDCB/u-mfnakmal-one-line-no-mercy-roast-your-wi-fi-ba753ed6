#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt (or argv[1]).

Revision: roast re-checked as one line inside the character gate.
"""
import os
import sys

ENTRY = 'My Wi-Fi has full bars, zero follow-through, and the commitment issues of a cat at a closed door: it begs to connect, then vanishes when I actually need it.'


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
