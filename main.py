"""Kitchen Bleu: a 100 g inspired-by perfume, mixed at the kitchen table.

The proportions are the whole recipe, really. Citrus and mint open it,
ginger warms the middle, and cedar, sandalwood and incense are what is
still there on a shirt the next morning. Twenty grams of oils in eighty
grams of alcohol keeps it strong without turning harsh.
"""

import os

RECIPE = """Kitchen Bleu, 100 g bottle
Weigh into a clean glass: cedarwood 4.5 g, sandalwood 3.5 g, incense 2 g.
Swirl, then add ginger 2 g and grapefruit 3.5 g. Swirl again, then lemon
3.5 g and mint 1 g last, so the bright notes stay bright: 20 g of oils.
Pour in 80 g perfumer's alcohol (or 190-proof vodka) slowly, stirring.
Cap and shake gently for 30 seconds.
Macerate 3 weeks in a cool, dark cupboard, shaking daily the first week.
Rest 2 days, coffee-filter if cloudy, bottle, and store away from light.
Lemon-mint opens, ginger-grapefruit warms, cedar and sandalwood linger.
Patch test first: dab a little on your inner forearm, wait 24 hours, and
skip it if skin reddens or itches. Keep off broken skin, away from eyes
and flame, and out of strong sun on sprayed skin."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
