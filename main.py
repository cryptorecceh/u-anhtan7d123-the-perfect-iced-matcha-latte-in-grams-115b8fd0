#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe (at most 500 characters) to /output/entry.txt.

Design, against the published judge brief (accuracy first, then
simplicity, clear whisking/layering, one temperature or ratio tip):

- Every quantity is in grams: 4 g ceremonial matcha, 60 g water
  (20 g paste + 40 g), 150 g cold milk, 10 g honey, 100 g ice.
  That is a 1:15 matcha-to-water whisk, concentrated on purpose
  because the ice keeps diluting the drink as it melts.
- The paste step is the anti-clump mechanism: sifted matcha worked
  into 20 g of water first cannot hide dry pockets, so the second
  40 g only has to foam, not rescue lumps. The sensory cue is
  explicit: fine foam, no dry specks.
- One tip only, and it is the temperature: 75 degrees C. Boiling
  water scorches ceremonial matcha bitter; 75 keeps it sweet and
  the cold milk then holds the green-on-white layers apart.
- Nothing extra: no garnish, no second sweetener, no variation
  the brief did not ask for. Servings, time and glass size are in
  the first sentence so nobody has to guess the scale.

Pure Python standard library, deterministic, no network, no clock.
Run `python3 main.py` to write the entry, `python3 main.py --check`
to validate it against the 500-character gate.
"""
import os
import sys

RECIPE = (
    "1 serving, 5 minutes, 350 ml glass. Sift 4 g ceremonial matcha, "
    "whisk it with 20 g water at 75°C into a smooth paste, then whisk "
    "in 40 g more 75°C water in fast M strokes for 25 seconds, until "
    "fine foam covers it and no dry specks remain. Stir 10 g honey "
    "into 150 g cold milk, pour over 100 g ice, and float the matcha "
    "slowly over the ice so it layers green on white. Tip: keep the "
    "whisking water at 75°C—boiling water scorches ceremonial matcha "
    "bitter; the cold milk then keeps the layers sharp."
)
LIMIT = 500
REQUIRED = ("ceremonial matcha", "water", "milk", "honey", "75°C", "ice")


def problem_with(text):
    """Return why the recipe breaks the gate or brief, or None."""
    if not text.strip():
        return "empty or whitespace only"
    if text != text.strip():
        return "leading or trailing whitespace"
    if len(text) > LIMIT:
        return "over the 500 character limit"
    for word in REQUIRED:
        if word not in text:
            return f"missing required element: {word}"
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            return "control character"
    return None


def output_path():
    """Entry path: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return os.path.join(base, "entry.txt")


def write_entry():
    """Validate, write the recipe, then read it back to prove the write."""
    problem = problem_with(RECIPE)
    if problem is not None:
        raise SystemExit(f"refusing to write an invalid recipe: {problem}")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read() != RECIPE + "\n":
            raise SystemExit("read-back mismatch after writing entry.txt")
    return path


def check():
    """Validate the recipe and its recipe.txt copy; print a short report."""
    problem = problem_with(RECIPE)
    if problem is not None:
        print(f"CHECK FAILED: {problem}")
        return 1
    print(f"chars: {len(RECIPE)} (limit {LIMIT})")
    print(f"words: {len(RECIPE.split())}")
    print(f"entry: {RECIPE}")
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "recipe.txt"), encoding="utf-8") as handle:
            if handle.read().strip() != RECIPE:
                print("CHECK FAILED: recipe.txt differs from RECIPE")
                return 1
    except FileNotFoundError:
        print("CHECK FAILED: recipe.txt missing")
        return 1
    print("CHECK OK")
    return 0


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        raise SystemExit(check())
    print(write_entry())
