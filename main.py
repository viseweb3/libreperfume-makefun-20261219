"""Kitchen Libre: an original inspired-by perfume recipe for one small bottle.

The brief asks for every ingredient in grams, top/heart/base notes drawn
from Libre's public note list, simple mixing and maceration steps a
beginner can finish at a kitchen table, and one patch-test safety note,
all inside 800 characters. The formula below totals exactly 10.0 g, so a
cheap 0.1 g kitchen scale can weigh every line, and lavender is listed
once even though it bridges the top and the heart.
"""

from pathlib import Path

LINES = [
    "Kitchen Libre (original inspired-by blend, one 10 g bottle)",
    "Top: mandarin oil 0.3 g, blackcurrant bud absolute 0.1 g, "
    "petitgrain oil 0.2 g",
    "Heart: lavender oil 0.5 g, orange blossom absolute 0.3 g, "
    "jasmine absolute 0.2 g",
    "Base: musk oil 0.2 g, vanilla absolute 0.1 g, cedarwood oil 0.1 g, "
    "ambergris accord 0.1 g",
    "Carrier: perfumer's alcohol 7.9 g",
    "1. Weigh the base into a clean glass bottle, then the heart, then "
    "the top; lavender links top to heart.",
    "2. Add the alcohol, cap, and swirl gently for one minute.",
    "3. Macerate in a dark cupboard 14 days, shaking once a day; rest "
    "2 more days, then pour into a spray bottle (filter through a "
    "coffee filter only if cloudy).",
    "Patch test first: dab one drop inside your elbow, wait 24 hours, "
    "and do not use it if skin reddens or itches.",
]

ENTRY = "\n".join(LINES)


def main() -> None:
    # Gate: UTF-8 text of 1 to 800 characters.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    # Every public note must be named, and every amount is in grams.
    for note in (
        "lavender", "mandarin", "blackcurrant", "petitgrain",
        "orange blossom", "jasmine", "musk", "vanilla", "cedar",
        "ambergris",
    ):
        assert note in ENTRY, note
    # Mixing, maceration and the patch test must all survive edits.
    for step in ("Weigh", "Macerate", "Patch test"):
        assert step in ENTRY, step
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
