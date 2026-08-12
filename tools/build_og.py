#!/usr/bin/env python3
"""Render the social preview card (assets/img/og.jpg, 1200x630).

Draws the same aperture the home page shows, plus the name and role, in the
site palette. Run again if the wording or palette changes.

    python3 tools/build_og.py
"""
import math
import os
import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1200, 630

BG = (247, 242, 230)        # parchment
BRASS = (154, 122, 24)
BRASS_HI = (190, 151, 32)
TEXT = (23, 17, 8)          # espresso
MUTED = (95, 84, 69)

SERIF = '/System/Library/Fonts/Supplemental/Georgia.ttf'
SERIF_IT = '/System/Library/Fonts/Supplemental/Georgia Italic.ttf'
SANS = '/System/Library/Fonts/Supplemental/Arial.ttf'


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def aperture(d, cx, cy, r_out, r_in):
    """Brass blade ring with an octagonal opening over dark glass."""
    # glass
    for i in range(r_in, 0, -1):
        t = i / r_in
        col = (int(8 + 52 * (1 - t)), int(13 + 61 * (1 - t)), int(17 + 68 * (1 - t)))
        d.ellipse([cx - i, cy - i, cx + i, cy + i], fill=col)

    oct_pts = [(cx + r_in * math.cos(math.radians(22.5 + 45 * k)),
                cy + r_in * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]

    # blade ring: draw the annulus as a filled ring, then punch the octagon
    ring = Image.new('L', (W, H), 0)
    rd = ImageDraw.Draw(ring)
    rd.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], fill=255)
    rd.polygon(oct_pts, fill=0)

    # diagonal brass: lit from the upper left, falling away to the lower right
    grad = Image.new('RGB', (W, H))
    gd = ImageDraw.Draw(grad)
    stops = [(0.00, (227, 196, 107)), (0.34, (176, 141, 34)),
             (0.62, (122, 99, 24)), (1.00, (201, 162, 39))]
    for k in range(0, W + H, 2):
        t = k / (W + H)
        for j in range(len(stops) - 1):
            if stops[j][0] <= t <= stops[j + 1][0]:
                lo, hi = stops[j], stops[j + 1]
                f = (t - lo[0]) / (hi[0] - lo[0] or 1)
                col = tuple(int(lo[1][i] + (hi[1][i] - lo[1][i]) * f)
                            for i in range(3))
                break
        gd.line([(k, 0), (0, k)], fill=col, width=3)

    return ring, grad, oct_pts


def main():
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)

    # warm vignette
    glow = Image.new('RGB', (W, H), BG)
    gd = ImageDraw.Draw(glow)
    for i in range(360, 0, -3):
        a = (1 - i / 360) * 0.20
        gd.ellipse([966 - i, 300 - i, 966 + i, 300 + i],
                   fill=(int(247 - 40 * a), int(242 - 52 * a), int(230 - 110 * a)))
    img = Image.blend(img, glow, 0.7)
    d = ImageDraw.Draw(img)

    cx, cy, r_out, r_in = 966, 315, 178, 105
    ring, grad, oct_pts = aperture(d, cx, cy, r_out, r_in)
    img.paste(grad, (0, 0), ring)
    d = ImageDraw.Draw(img)

    # blade seams, swept off each corner of the opening
    for k in range(8):
        a1 = math.radians(22.5 + 45 * k)
        a2 = a1 + math.radians(18)
        d.line([(cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)),
                (cx + r_out * math.cos(a2), cy + r_out * math.sin(a2))],
               fill=(38, 30, 12), width=2)

    # rings and inner lip
    for rr, col in ((r_out + 28, (214, 200, 168)), (r_out + 58, (228, 217, 191))):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col, width=2)
    d.polygon(oct_pts, outline=BRASS_HI)
    d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out],
              outline=BRASS, width=2)

    # type — kept clear of the aperture
    d.text((88, 236), 'Rohan Gangakhedkar', font=font(SERIF, 54), fill=TEXT)
    d.text((88, 320), 'Bringing machine vision', font=font(SERIF, 36), fill=MUTED)
    d.text((88, 366), 'into focus.', font=font(SERIF_IT, 36), fill=BRASS)

    d.line([(90, 202), (146, 202)], fill=BRASS, width=2)
    d.text((88, 168), 'SENIOR R&D ENGINEER  ·  EYEBOT  ·  BOSTON',
           font=font(SANS, 16), fill=BRASS)

    out = ROOT / 'assets/img/og.jpg'
    img.save(out, 'JPEG', quality=90, optimize=True)
    print(f'  {out.relative_to(ROOT)}  {W}x{H}  {os.path.getsize(out)/1024:.0f} KB')


if __name__ == '__main__':
    main()
