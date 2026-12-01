"""Build square (1080x1080) evergreen posts for "King Irving".

Sources are the poemtobook build: each 3400x1700 slide is two square pages,
so "L"/"R" picks the left or right page. Output goes straight to archive/images/.
"""
import sys
from pathlib import Path
from PIL import Image

SRC = Path("/home/aabel/github/poemtobook/kingirving")
OUT = Path(__file__).resolve().parents[2] / "archive" / "images"
SIZE = 1080

CROPS = {
    "ki-cover": ("build/kingirving-front-cover.jpg", "full"),
    "ki-juggling-pudding": ("build/slides/08-spread-08.png", "L"),
    "ki-dripping-duckling": ("build/slides/10-spread-10.png", "R"),
}


def crop(src, spec):
    im = Image.open(SRC / src).convert("RGBA")
    flat = Image.new("RGB", im.size, "white")
    flat.paste(im, mask=im.getchannel("A"))
    im = flat
    if spec == "L":
        im = im.crop((0, 0, im.height, im.height))
    elif spec == "R":
        im = im.crop((im.width - im.height, 0, im.width, im.height))
    return im.resize((SIZE, SIZE), Image.LANCZOS)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    for pid, (src, spec) in CROPS.items():
        crop(src, spec).save(out / f"{pid}.jpg", quality=90)
        print(pid)
