"""One-line pancake recipe finished with a burst of steam.

The brief wants a ratio, the leavening, a rest, a heat, the cue for the flip and one
trick. Each is looked for in the order a cook meets it. The text holds two characters
outside ASCII (the fraction and the degree sign), so it is written as UTF-8 bytes.
"""

import os
import re
import sys
from pathlib import Path

LIMIT = 200

RECIPE = (
    "Mix 1 cup flour, 2 tsp baking powder, ¾ cup milk and 1 egg, rest 10 minutes, "
    "fry in butter at 325°F, flip when bubbles stay open, then add 1 tsp water and "
    "cover 2 minutes so steam lifts them tall."
)

IN_ORDER = (
    ("flour", r"1 cup flour"),
    ("leavening", r"2 tsp baking powder"),
    ("liquid", r"¾ cup milk"),
    ("rest", r"rest \d+ minutes"),
    ("pan heat", r"\d+°F"),
    ("flip cue", r"flip when bubbles stay open"),
    ("steam", r"water and cover \d+ minutes"),
)


def missing(recipe):
    """Names of the parts a cook would not find where they are needed."""
    start = 0
    for name, pattern in IN_ORDER:
        hit = re.compile(pattern).search(recipe, start)
        if hit is None:
            yield name
        else:
            start = hit.end()


def main():
    gaps = list(missing(RECIPE))
    if gaps:
        sys.exit("not cookable as written: " + ", ".join(gaps))
    if len(RECIPE) > LIMIT or "\n" in RECIPE or not RECIPE.endswith("tall."):
        sys.exit("the recipe must be one sentence of at most 200 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    data = RECIPE.encode("utf-8")
    (out / "entry.txt").write_bytes(data)
    print(f"{len(RECIPE)} characters, {len(data)} bytes, {len(IN_ORDER)} parts in order")


if __name__ == "__main__":
    main()
