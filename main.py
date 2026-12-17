"""Write one short iced matcha latte recipe (in grams) to /output/entry.txt."""

import os

RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 50g water, 150g cold milk, 10g honey, 100g ice.
1. Sift matcha into a bowl. Add water at 70°C and whisk fast in an M shape for 20 seconds, until smooth and lightly frothy; stir in the honey.
2. Put ice and cold milk in a glass. Slowly pour the matcha over the ice so it layers on top. Stir before drinking.
Tip: keep the water near 70°C, never boiling—hotter water makes ceremonial matcha taste bitter.
"""


def main() -> None:
    # The gate accepts 1-500 characters of UTF-8 text; fail loudly if a
    # future edit ever pushes the recipe outside that window.
    assert 1 <= len(RECIPE) <= 500, f"recipe is {len(RECIPE)} chars, gate is 500"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
