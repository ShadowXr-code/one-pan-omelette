"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-1000 characters).
Stdlib only, deterministic: two runs are byte-identical.
"""

import os
import sys

RECIPE = """ONE PAN, ONE PERFECT OMELETTE (serves 1)

You need: 3 large eggs, 1 tbsp butter, 2 tbsp Gruyere, 1 tbsp chives, 1/4 tsp salt, pinch of pepper, 1 tsp cold water.

1. Whisk eggs, salt, pepper and water 30 sec until no white streaks; stir in cheese and chives.
2. Melt butter in a 20cm non-stick pan over medium heat 1 min, until foaming and nutty — never brown.
3. Pour in eggs. Stir slowly with a spatula 20 sec, then stop; let the base set 30 sec.
4. Tilt pan, lift edges so runny egg flows under, 20 sec more. Top should still look glossy.
5. Fold in thirds, slide onto a warm plate, rest 30 sec — it finishes cooking as it rests.

Variations: (1) Mushroom & thyme — fry 4 mushrooms in the butter 2 min. (2) Smoked salmon & dill — fold 30g salmon and dill in at step 4, skip the cheese.

Tips: (1) Cold butter in the eggs keeps them tender. (2) Take it off the heat while the top is glossy — carry-over heat finishes it. (3) Salt before whisking, never after, so curds stay soft and golden."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"recipe is {len(text)} chars, gate needs 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
