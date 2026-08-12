#!/usr/bin/env python3
"""Re-encode the oversized project GIFs.

The originals were exported without frame-delta optimisation — augment.gif is
7.8 MB for a 182x320 clip. This re-encodes with a shared adaptive palette and
optimisation on, halving the frame rate and writing <name>-web.gif alongside the
original. Frame durations are doubled so playback speed is unchanged.
Originals are left untouched.

    python3 tools/optimize_gifs.py
"""
import os
import pathlib

from PIL import Image, ImageSequence

ROOT = pathlib.Path(__file__).resolve().parent.parent

# (source, max width, keep every Nth frame)
TARGETS = [
    ('augmented-cube/images/augment.gif', 182, 2),
    ('line-following/images/follow.gif', 320, 2),
    ('line-following/images/linefollow.gif', 320, 2),
]


def optimise(rel, max_w, stride):
    src = ROOT / rel
    dst = src.with_name(src.stem + '-web.gif')
    im = Image.open(src)

    rgb, durations = [], []
    for i, frame in enumerate(ImageSequence.Iterator(im)):
        if i % stride:
            continue
        f = frame.convert('RGB')
        if f.width > max_w:
            h = round(f.height * max_w / f.width)
            f = f.resize((max_w, h), Image.LANCZOS)
        rgb.append(f)
        durations.append(frame.info.get('duration', 50) * stride)

    # Per-frame ADAPTIVE palettes produce files some decoders reject outright.
    # One palette for the whole clip, and no dithering: these clips have large
    # flat areas where Floyd-Steinberg adds visible noise *and* costs bytes.
    master = rgb[0].quantize(colors=256, method=Image.MEDIANCUT)
    frames = [f.quantize(palette=master, dither=Image.NONE) for f in rgb]

    frames[0].save(
        dst, save_all=True, append_images=frames[1:],
        duration=durations, loop=0, optimize=True,
    )

    before, after = os.path.getsize(src), os.path.getsize(dst)
    print(f'  {rel}\n    {before/1048576:5.1f} MB  ->  {after/1048576:5.1f} MB '
          f'({100 - after * 100 // before:.0f}% smaller, {len(frames)} frames)')
    return before, after


def main():
    tb = ta = 0
    for rel, w, stride in TARGETS:
        b, a = optimise(rel, w, stride)
        tb += b
        ta += a
    print(f'\n  total {tb/1048576:.1f} MB -> {ta/1048576:.1f} MB '
          f'({(tb-ta)/1048576:.1f} MB saved)')


if __name__ == '__main__':
    main()
