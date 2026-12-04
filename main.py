#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Writes the recipe to /output/entry.txt for the make.fun judge.
Self-contained and deterministic: the recipe is a string constant.
No network, no files read, no model calls.
"""

import hashlib
import os

RECIPE = """Fridge-Raid Oat-Egg Pancake

You need (1 serving):
- 2 eggs
- 40 g rolled oats (about 4 tbsp)
- 60 g frozen mixed veg (peas, sweetcorn, carrots), rinsed under hot water
- 30 g grated cheese
- 2 tbsp yogurt
- 1 tsp oil, salt, pepper, chilli flakes, garlic powder

1. Beat the eggs in a mug. Stir in the oats, veg and half the cheese; season well. Leave 1 minute so the oats soften.
2. Heat the oil in a small pan over medium heat. Pour in the mix, spread it flat and cook 3 minutes until the edges set and the base turns golden.
3. Scatter the rest of the cheese on top, slide a spatula underneath and flip it (or fold it in half like an omelette). Cook 2 minutes more until crisp at the edges and soft in the middle.
4. Slide onto a plate, spoon the cool yogurt over the top and finish with chilli flakes. Fold it over like a wrap and eat it warm.

~26 g protein per serving. 10 minutes, 1 pan, costs about $1.50.
"""

MAX_CHARS = 1000


def main() -> None:
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, must be 1-1000")
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(RECIPE)
            with open(path, "r", encoding="utf-8", newline="\n") as f:
                written = f.read()
            if written != RECIPE:
                raise SystemExit(f"{path} read-back mismatch")
            digest = hashlib.sha256(RECIPE.encode("utf-8")).hexdigest()[:12]
            print(f"wrote {path} ({len(RECIPE)} chars, sha256 {digest})")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
