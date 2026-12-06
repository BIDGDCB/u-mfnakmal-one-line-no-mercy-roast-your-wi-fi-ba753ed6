"""Full Bars, Zero Follow-Through — writes the one-line Wi-Fi roast."""

import sys
from pathlib import Path

ENTRY = "My Wi-Fi has full bars, zero follow-through, and the commitment issues of a cat at a closed door: it begs to connect, then vanishes when I actually need it."


def main():
    # Default destination, overridable from the command line.
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    assert ENTRY.strip() and "\n" not in ENTRY
    written = out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {written} characters to {out}")


if __name__ == "__main__":
    main()
