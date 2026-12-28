"""One-line pancake recipe with a crackling sugar top.

The sugar goes on while the top is still wet, so the flip turns it into the crust.
"""

import os
import sys
from pathlib import Path

LIMIT = 200

BATTER = "Mix 1 cup flour, 2 tsp baking powder, ¾ cup milk and 1 egg, rest 10 min"
PAN = "fry in butter at 375°F till bubbles stay open"
CRUST = "then sugar the wet tops, flip, and give them 2 min to crackle like crème brûlée"


def recipe():
    return f"{BATTER}, {PAN}, {CRUST}."


def check(line):
    """Stop unless batter, pan and crust all stand in the line, whole and in that order."""
    if not 0 < len(line) <= LIMIT or "\n" in line:
        sys.exit(f"one line of 1 to {LIMIT} characters, got {len(line)}")
    rest = line
    for part, words, after in (("batter", BATTER, ", "), ("pan", PAN, ", "), ("crust", CRUST, ".")):
        if not rest.startswith(words + after):
            sys.exit(f"the {part} is not complete where the cook needs it: {rest[:40]!r}")
        rest = rest[len(words + after):]
    if rest:
        sys.exit(f"nothing may follow the crust, found {rest!r}")


def main():
    line = recipe()
    check(line)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(line.encode("utf-8"))
    print(f"{line}\n{len(line)} characters, {len(line.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
