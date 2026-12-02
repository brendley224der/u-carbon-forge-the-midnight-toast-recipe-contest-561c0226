"""Midnight Honey-Butter Toast — make.fun entry.

Pure-stdlib program: writes the recipe to /output/entry.txt.
The recipe is one thick slice of sourdough plus four ordinary pantry
ingredients (salted butter, honey, ground cinnamon, flaky sea salt),
kept under the competition's 600-character gate.
"""

import os

RECIPE = """Midnight Honey-Butter Toast

One thick slice of sourdough, toasted until it crackles, drowned in butter and honey, smelling like a bakery at 2 a.m.

You need: 1 thick slice sourdough, 1 tbsp salted butter, 1 tbsp honey, a pinch of ground cinnamon, a pinch of flaky sea salt.

1. Toast the bread deep gold, until the edges crackle.
2. Butter it hot, so the butter sinks into every crumb.
3. Drizzle the honey in slow ribbons and dust over the cinnamon.
4. Finish with flaky salt \u2014 the salty crunch against warm honey is the whole trick. Eat it at the counter while the butter glistens.
"""


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 600
    # characters, not only white space. Fail loudly here instead of
    # shipping a recipe the scorer would refuse.
    text = RECIPE.strip()
    if not text:
        raise SystemExit("recipe is empty")
    if len(RECIPE) > 600:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, over the 600-char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
