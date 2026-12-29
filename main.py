"""One-line pancake recipe entry for make.fun.

Writes the single recipe line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), UTF-8, one line, under the 200-char cap.
"""

import os
from pathlib import Path

LINE = (
    "Brown 4 tbsp butter; whisk 2 cups flour, 2 tsp baking powder, "
    "1/2 tsp each soda+salt, 2 tbsp malt into 1 3/4 cups buttermilk, "
    "2 eggs, butter; rest 10 min, griddle 375°F, flip when bubbles hold open."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
