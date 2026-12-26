"""One-line pancake recipe finished with a burst of steam."""

import os
from pathlib import Path

RECIPE = (
    "Mix 1 cup flour, 2 tsp baking powder, ¾ cup milk and 1 egg, rest 10 minutes, "
    "fry in butter at 325°F, flip when bubbles stay open, then add 1 tsp water and "
    "cover 2 minutes so steam lifts them tall."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(RECIPE, encoding="utf-8")
