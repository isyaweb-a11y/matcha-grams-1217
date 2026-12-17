"""Writes the iced matcha latte recipe to /output/entry.txt.

One glass, everything in grams, nothing in the cup that does not earn its
place: ceremonial matcha whisked into a paste first (dry pockets are where
the bitterness hides), sweetener dissolved in the milk while it is still
un-iced, and the matcha poured last over the ice so it floats in a green
layer you stir down yourself.  The single tip is the water temperature,
because boiling water is the one mistake that ruins good matcha outright.
"""

import os

RECIPE = """Iced Matcha Latte
4 g ceremonial matcha
60 g water
10 g honey or sugar
150 g cold milk
100 g ice

Sift matcha into a bowl, add water, whisk fast in a W for 20 seconds until glossy, foamy, lump-free.
Stir sweetener into the milk until dissolved. Fill glass with ice, add milk, then pour matcha slowly over a spoon's back so it layers green on top. Stir to drink.
Tip: water at 75-80°C, never boiling — hotter scorches matcha bitter and dulls the green."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
