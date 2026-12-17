"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Vanilla Espresso Simmer (room scent only)
500 ml water; 18 g medium-roast coffee beans, cracked; 1 vanilla pod (3 g), split, scraped; 6 g cacao nibs; 8 g brown sugar; 3 g cinnamon; 2 crushed cardamom pods; 4 g orange peel, no pith; 1 tea bag (2 g).
1. Toast coffee, cacao, cinnamon, cardamom dry 90 seconds until fragrant, not smoking.
2. Add water, vanilla, sugar, peel; just boil, then simmer gently uncovered 25 min, adding 100 ml hot water at min 15.
3. Add tea for last 3 min, remove, rest 5 min. Reheat 10 min to revive; discard after a day.
Plush vanilla folds through espresso, deepened by cacao, warmed by spice, lifted by orange; tea softens bitterness so neither note dominates. Room only: never on skin, never drink, no alcohol or flammable solvent."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
