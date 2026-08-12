#!/usr/bin/env python3
"""Render card thumbnails at the size the grid actually displays.

The raw project images are up to 2000 px wide and 1.6 MB each; the cards show
them in a 4:3 box a few hundred pixels across. This cover-crops each poster to
800x600 and writes it to assets/img/cards/<slug>.jpg. Sources are untouched.

    python3 tools/build_thumbs.py
"""
import json
import os
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets/img/cards'
W, H = 800, 600


# Wide matplotlib frames lose their subject entirely to a 4:3 centre-crop —
# a 600x243 plot cropped to 4:3 is mostly empty grid. Letterbox those onto the
# same raised plate the project pages use for light figures.
PLATE = (255, 253, 246)   # matches --surface
CONTAIN = {'ilqr', 'q-learning-pendulum', 'vision-pose-estimation'}


def cover(im, w, h):
    """Scale to fill w x h, then centre-crop the overflow."""
    scale = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * scale)),
                    max(h, round(im.height * scale))), Image.LANCZOS)
    left = (im.width - w) // 2
    top = (im.height - h) // 2
    return im.crop((left, top, left + w, top + h))


def contain(im, w, h, pad=26):
    """Fit the whole frame inside w x h on a plate ground."""
    box_w, box_h = w - pad * 2, h - pad * 2
    scale = min(box_w / im.width, box_h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)),
                   Image.LANCZOS)
    out = Image.new('RGB', (w, h), PLATE)
    out.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    projects = json.loads((ROOT / 'assets/data/projects.json').read_text())

    before = after = 0
    for p in projects:
        src = ROOT / p['slug'] / p['poster']
        dst = OUT / f'{p["slug"]}.jpg'
        im = Image.open(src).convert('RGB')
        fit = contain if p['slug'] in CONTAIN else cover
        fit(im, W, H).save(dst, 'JPEG', quality=82, optimize=True,
                           progressive=True)
        b, a = os.path.getsize(src), os.path.getsize(dst)
        before += b
        after += a
        print(f'  {p["slug"]:24s} {b/1024:7.0f} KB -> {a/1024:5.0f} KB')

    print(f'\n  total {before/1024:.0f} KB -> {after/1024:.0f} KB '
          f'({100 - after * 100 // before:.0f}% smaller)')


if __name__ == '__main__':
    main()
