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


def main():
    line = recipe()
    if len(line) > LIMIT:
        sys.exit(f"{len(line)} characters, at most {LIMIT} fit")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
