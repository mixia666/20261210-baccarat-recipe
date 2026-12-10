"""Write a DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

The recipe is an original inspired-by blend built from the public notes
only: saffron and jasmine on top, amberwood and ambergris in the heart,
and fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
Pure Python 3.13 standard library.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 1000

# One paragraph per list item; blank paragraphs separate the blocks.
PARAGRAPHS = [
    "Baccarat Rouge 540 - Home Recipe (inspired-by, 10 ml eau de parfum, 20%)",
    (
        "Concentrate (1.0 ml): saffron infusion 3 drops, jasmine absolute 4 drops, "
        "amberwood 3 drops, ambergris tincture 2 drops, fir balsam 3 drops, "
        "cedarwood 3 drops, ambroxan 2 drops, oakmoss absolute 1 drop, "
        "sugar-cane accord 2 drops."
    ),
    (
        "1. Add to a 10 ml amber bottle, base first: fir balsam, cedar, ambroxan, "
        "oakmoss; then heart: amberwood, ambergris; then top: saffron, jasmine, "
        "sugar cane. Swirl gently.\n"
        "2. Top up with 8 ml perfumer's alcohol (190 proof). Cap and shake 10 seconds.\n"
        "3. Macerate 4 weeks in a cool dark place, shaking once a week. It is ready "
        "when the sharp alcohol edge fades and the saffron-amber glow comes forward.\n"
        "4. Wear: 1-2 sprays on pulse points. Patch-test on the inner arm first, "
        "wait 24 hours."
    ),
    (
        "Safety: alcohol is flammable - mix away from flame, ventilate, keep out of "
        "eyes. Store upright, away from light and heat. External use only."
    ),
]


def build_recipe():
    return "\n\n".join(PARAGRAPHS)


def validate_recipe(text):
    """The gate needs UTF-8 text of 1 to 1000 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("recipe must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    recipe = build_recipe()
    validate_recipe(recipe)
    write_entry(recipe)
    print(recipe)


if __name__ == "__main__":
    main()
