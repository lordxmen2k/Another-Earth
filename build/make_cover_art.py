#!/usr/bin/env python3
"""
Cover plates for "Another Earth".

History of the cover, recorded rather than reconstructed:

- Draw 1, seeded on the book's own title, landed on *blueprint* and was
  used for the first edition cover: a flat drafting plate, a system chart
  on the front and a sail elevation on the back.
- The owner then asked for a photorealistic cover, natural in tone, a
  roadmap to the stars in the manner of the old atlases. Photographic
  realism is not one of the fourteen styles in the house pool, so the
  plate was directed to that brief instead of drawn; the instruction and
  the pool draw it superseded are both recorded in
  research/cover_draw.json.

The plates themselves are photographs (plate_front.jpg, plate_back.jpg),
produced to that brief and placed in figures/.  This script does not draw
them; it checks they are there and are the 2:3 portrait the trim needs,
and writes the record.
"""
import json
import pathlib
import sys

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FIG = ROOT / "figures"
RESEARCH = ROOT / "research"

STYLE_POOL = [
    "watercolour", "swiss", "blueprint", "holographic", "vaporwave",
    "minimalist geometric", "retro sci-fi pulp", "woodcut", "isometric 3D",
    "paper-cut layers", "vintage NASA poster", "cyberpunk neon",
    "art deco", "ink and line art",
]

PLATES = ("plate_front.jpg", "plate_back.jpg")


def check():
    for name in PLATES:
        path = FIG / name
        if not path.exists():
            print("missing plate: %s" % path, file=sys.stderr)
            return False
        width, height = Image.open(path).size
        ratio = height / width
        if not 1.46 < ratio < 1.54:
            print("plate %s is not 2:3 portrait (%.3f)" % (name, ratio),
                  file=sys.stderr)
            return False
    return True


def record():
    import hashlib

    title = "Another Earth"
    s1 = int(hashlib.sha256(title.encode("utf-8")).hexdigest()[:8], 16)
    second = "Another Earth photographic plate"
    s2 = int(hashlib.sha256(second.encode("utf-8")).hexdigest()[:8], 16)

    out = {
        "pool_size": len(STYLE_POOL),
        "pool": STYLE_POOL,
        "draws": [
            {
                "draw": 1,
                "seed_material": title,
                "seed": s1,
                "index": s1 % len(STYLE_POOL),
                "style": STYLE_POOL[s1 % len(STYLE_POOL)],
                "used": False,
                "reason": "First draw, used for the first edition cover of this "
                          "book: a flat drafting plate, system chart on the front "
                          "and sail elevation on the back. Superseded at the "
                          "owner's request for a photorealistic cover.",
            },
            {
                "draw": 2,
                "seed_material": second,
                "seed": s2,
                "index": s2 % len(STYLE_POOL),
                "style": STYLE_POOL[s2 % len(STYLE_POOL)],
                "used": False,
                "reason": "Second draw, taken under the owner's request for a "
                          "photorealistic cover, natural in tone, a roadmap to "
                          "the stars in the manner of the old atlases. The draw "
                          "landed in the pool, but photographic realism is not "
                          "one of the fourteen pool styles, so the plate was "
                          "directed to the brief instead of drawn, and this "
                          "draw is recorded unused.",
            },
        ],
        "directed_plate": {
            "instruction": "The cover needs to be photorealistic; natural in "
                           "tone, a roadmap to the stars that emotes yearning "
                           "for discovery, like an old atlas full of pictures.",
            "plate": {
                "front": "A wild coast at the last light of day, the sea in "
                         "deep teal and gold, a low sun on the horizon and "
                         "the sky above deepening to stars; a luminous arc "
                         "rises from the sunset to a bright star, with a "
                         "small sail riding on it and a faint beam trail.",
                "back": "A still mountain lake at night under concentric star "
                        "trails wheeling around a red star; a thin beam "
                        "leaves the far shore skyward; the lake mirrors the "
                        "whole sky.",
            },
            "method": "Directed image generation to the owner's brief; the "
                      "photographs are placed in figures/ as plate_front.jpg "
                      "and plate_back.jpg and the cover typography, the "
                      "legibility scrim and the caption card are vector work "
                      "over them, so the photograph is never re-drawn.",
            "flat_and_full_bleed": "2:3 portrait, full bleed, no spine, no "
                                   "page edges, no perspective, no watermark.",
            "front_and_back_different": True,
        },
        "redraws": [1],
    }
    (RESEARCH / "cover_draw.json").write_text(json.dumps(out, indent=2),
                                               encoding="utf-8")


if __name__ == "__main__":
    if not check():
        sys.exit(1)
    record()
    print("plates checked: %s" % ", ".join(PLATES))
