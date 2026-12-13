#!/usr/bin/env python3
"""Entry for make.fun's Coco Mademoiselle copycat perfume contest.

Writes one short inspired-by DIY recipe to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Gate: UTF-8, 1-800 chars.
Public notes only: orange/bergamot top, rose/jasmine/lychee heart,
patchouli/vetiver/vanilla/white musk base. Drops, steps, 48h rest.
"""

import os
import sys

RECIPE = (
    "Paris After Rain (inspired-by, not the original) — 30 ml spray. "
    "You need: a 30 ml glass spray bottle, 25 ml perfumer's alcohol "
    "(or 190-proof vodka), essential/fragrance oils, a funnel. "
    "1) Base first: patchouli 6 drops, vetiver 3, vanilla 5, "
    "white musk 6. 2) Heart: rose 8, jasmine 6, lychee 4. "
    "3) Top: bergamot 12, sweet orange 10. 4) Add the alcohol, "
    "cap and shake 30 seconds. 5) Rest 48 hours in a dark cupboard, "
    "shaking once a day — no long maceration. 6) Test on a paper "
    "strip: bright citrus first, rose-jasmine heart, warm musky "
    "patchouli dry-down. Too sharp? Add 2 drops vanilla. Too soft? "
    "Add 2 drops bergamot. Patch-test on skin; keep away from flame."
)

MAX_CHARS = 800


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("recipe must be non-empty, no surrounding space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, gate is {MAX_CHARS}")
    for note in ("bergamot", "rose", "jasmine", "patchouli", "musk"):
        if note not in text:
            raise ValueError(f"recipe must carry the public note {note}")


def main() -> int:
    validate(RECIPE)
    # Base, heart, top: that order keeps the citrus from vanishing.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != RECIPE:
        raise ValueError("read-back does not match the recipe")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
