#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe (exact amounts, timed steps with heat,
two variations, three tips) to /output/entry.txt. Deterministic, no network.
"""

import os

RECIPE = """THE PERFECT ONE-PAN OMELETTE
You need: 3 large eggs, 1 tbsp butter, 1 tbsp whole milk, 1/4 tsp fine salt, a pinch of pepper, 40 g Gruyere, 2 tbsp diced ham.
1. Whisk eggs, milk, salt and pepper 30 seconds until just blended.
2. Melt butter in a 20 cm nonstick pan over medium-low heat, 45 seconds, until foaming.
3. Pour in eggs. Stir gently with a spatula 20 seconds, then let set 40 seconds.
4. Scatter Gruyere and ham over one half. Cook 60 seconds more, until just glossy.
5. Fold in half, slide onto a warm plate, rest 30 seconds. Serve at once.
Variations: (1) Spinach & feta: swap the ham for 30 g wilted spinach and 30 g feta, plus lemon zest. (2) Mushroom & thyme: saute 50 g mushrooms in the butter 2 minutes first, add thyme.
Tips: (1) Take the pan off the heat while the eggs still look wet; carryover heat finishes them. (2) Low heat is everything: high heat squeezes out moisture and turns eggs rubbery. (3) Warm the plate first so the omelette stays hot and fluffy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
