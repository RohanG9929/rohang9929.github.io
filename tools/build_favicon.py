#!/usr/bin/env python3
"""Render assets/img/favicon.ico to match assets/img/favicon.svg.

Same aperture as the hero, reduced to what survives at 16 px: a brass ring with
an octagonal opening on an espresso ground. Drawn at 8x and downsampled so the
curves stay clean.

    python3 tools/build_favicon.py
"""
import math
import os
import pathlib

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = 256                      # working size; 8x the 32px design grid
K = S / 32                   # design units -> pixels

GROUND = (23, 17, 8)
SIZES = [16, 32, 48, 64, 128, 256]


def linear_brass(size):
    """Diagonal brass sweep, same stops as the SVG gradient."""
    stops = [(0.00, (240, 214, 138)), (0.38, (217, 180, 67)),
             (0.72, (165, 129, 28)), (1.00, (217, 180, 67))]
    img = Image.new('RGB', (size, size))
    d = ImageDraw.Draw(img)
    for k in range(size * 2):
        t = k / (size * 2 - 1)
        for j in range(len(stops) - 1):
            lo, hi = stops[j], stops[j + 1]
            if lo[0] <= t <= hi[0]:
                f = (t - lo[0]) / ((hi[0] - lo[0]) or 1)
                col = tuple(int(lo[1][i] + (hi[1][i] - lo[1][i]) * f)
                            for i in range(3))
                break
        d.line([(k, 0), (0, k)], fill=col, width=2)
    return img


def build():
    base = Image.new('RGBA', (S, S), (0, 0, 0, 0))

    # espresso ground, rounded like an app icon
    ground = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(ground).rounded_rectangle(
        [0, 0, S - 1, S - 1], radius=int(7 * K), fill=GROUND + (255,))
    base = Image.alpha_composite(base, ground)

    # brass blade ring
    r = 11.0 * K
    cx = cy = S / 2
    ring_mask = Image.new('L', (S, S), 0)
    ImageDraw.Draw(ring_mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    base.paste(linear_brass(S), (0, 0), ring_mask)

    # octagonal opening, dark glass with a lit upper-left
    ro = 7.2 * K
    pts = [(cx + ro * math.cos(math.radians(22.5 + 45 * k)),
            cy + ro * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    glass = Image.new('RGB', (S, S), (11, 17, 22))
    gd = ImageDraw.Draw(glass)
    for i in range(int(ro), 0, -1):
        t = 1 - i / ro
        gd.ellipse([cx - 0.32 * S - i, cy - 0.36 * S - i,
                    cx - 0.32 * S + i, cy - 0.36 * S + i],
                   fill=(int(11 + 40 * t), int(17 + 49 * t), int(22 + 54 * t)))
    oct_mask = Image.new('L', (S, S), 0)
    ImageDraw.Draw(oct_mask).polygon(pts, fill=255)
    base.paste(glass, (0, 0), oct_mask)

    out = ROOT / 'assets/img/favicon.ico'
    base.save(out, format='ICO',
              sizes=[(n, n) for n in SIZES])
    print(f'  {out.relative_to(ROOT)}  {SIZES}  {os.path.getsize(out)/1024:.0f} KB')


if __name__ == '__main__':
    build()
