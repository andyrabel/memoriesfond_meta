"""Build square (1080x1080) teaser/promo posts for "Zac with a Basket" (Easter 2027).

Sources are the poemtobook build: each 3400x1700 slide is two square pages,
so "L"/"R" picks the left or right page. Output goes straight to archive/images/.
"""
import sys
from pathlib import Path
from PIL import Image

SRC = Path("/home/aabel/github/poemtobook/zacwithabasket")
OUT = Path(__file__).resolve().parents[2] / "archive" / "images"
SIZE = 1080

# id -> (source, crop) ; crop is "L", "R", "full", or (x0, y0, side) — out-of-bounds areas are padded white
CROPS = {
    "zwb-teaser-door": ("build/slides/01-spread-01.png", "L"),
    "zwb-teaser-note": ("build/slides/02-spread-02.png", (0, 0, 1640)),
    "zwb-teaser-friends": ("build/slides/03-spread-03.png", "R"),
    "zwb-teaser-goodies": ("build/slides/05-spread-05.png", "L"),
    "zwb-teaser-cover-reveal": ("build/zacwithabasket-front-cover.png", "full"),
    "zwb-teaser-empty-basket": ("build/slides/04-spread-04.png", "R"),
    "zwb-launch": ("build/slides/13-back-03.png", (150, -650, 3100)),
    "zwb-promo-simnel": ("build/slides/09-spread-09.png", "R"),
    "zwb-promo-hooray": ("build/slides/07-spread-07.png", "R"),
    "zwb-promo-meet-friends": ("build/slides/13-back-01.png", (150, -800, 3100)),
    "zwb-promo-tree": ("build/slides/06-spread-06.png", "R"),
    "zwb-promo-tea": ("build/slides/10-spread-10.png", "R"),
    "zwb-promo-good-friday": ("build/slides/08-spread-08.png", "R"),
    "zwb-promo-easter": ("build/slides/11-spread-11.png", "R"),
}


def crop(src, spec):
    im = Image.open(SRC / src).convert("RGBA")
    flat = Image.new("RGB", im.size, "white")  # transparent art -> white, not black
    flat.paste(im, mask=im.getchannel("A"))
    im = flat
    if spec == "full":
        box = (0, 0, im.width, im.height)
    elif spec == "L":
        box = (0, 0, im.height, im.height)
    elif spec == "R":
        box = (im.width - im.height, 0, im.width, im.height)
    else:
        x, y, s = spec
        box = (x, y, x + s, y + s)
    # Image.crop pads out-of-bounds areas with black; pad with white instead.
    side = box[2] - box[0]
    sq = Image.new("RGB", (side, box[3] - box[1]), "white")
    sq.paste(im, (-box[0], -box[1]))
    return sq.resize((SIZE, SIZE), Image.LANCZOS)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    for pid, (src, spec) in CROPS.items():
        crop(src, spec).save(out / f"{pid}.jpg", quality=90)
        print(pid)
