#!/usr/bin/env python3
"""Entry for the make.fun bounty: One-Line Recipe for the Perfect
Pancakes.

Writes the one-line pancake recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""

import os

# The recipe, one line, 147 characters (gate: 1-200): barely mixing
# and a 10-minute rest keep the crumb tender, the set edges are the
# flip cue, and the blueberries go on before the flip so they stay
# in the pancake instead of rolling off the stack.
LINE = (
    "Mix dry and wet separately, combine barely, rest 10 minutes, "
    "ladle onto a hot buttered pan, flip when edges set; "
    "blueberries go on before the flip."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
