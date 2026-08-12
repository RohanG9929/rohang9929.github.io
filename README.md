# My Portfolio Website

🌎 [rohang9929.github.io](https://rohang9929.github.io)

Static site — no build step, no dependencies. GitHub Pages serves the committed
HTML directly, so a push to `main` is a deploy.

## Layout

```
index.html                  home — hero, work, about
projects/index.html         academic work, 2020–2023 (generated)
resume/index.html           résumé (print stylesheet → "Download as PDF")
<project>/index.html        one page per project (generated)
assets/
  css/site.css              the whole design system
  js/site.js                card motion, scroll reveal
  data/projects.json        single source of truth for the project list
  img/                      social card, card thumbnails, favicons
tools/                      regeneration scripts (not shipped to visitors)
```

The aperture in the hero is inline SVG in `index.html` — brass blades, an
octagonal opening, ground glass behind. No images, no script.

## Palette

"Parchment": a warm paper ground with espresso ink and brass as the accent.
Tokens live at the top of `assets/css/site.css` and are named for their role
(`--bg`, `--text`, `--brass`) rather than their colour, so the palette can be
retuned in one block.

Every normal-size text pair clears WCAG AA (4.5:1) against the ground. If you
change `--brass` or `--muted-dim`, re-check them — brass in particular is easy
to push too light to survive as small type on parchment.

## Regenerating

Only needed after editing project content or the project list.

```bash
python3 tools/build_cards.py       # projects.json  -> projects/index.html
python3 tools/build_projects.py    # project content -> the 8 project pages
```

Project page prose lives in `PAGES` inside `tools/build_projects.py`; the card
list and metadata live in `assets/data/projects.json`. Don't hand-edit the
generated pages — the next run overwrites them.

Three more, rarely needed:

- `tools/build_thumbs.py` — 800×600 card crops into `assets/img/cards/`. The raw
  project images are up to 1.6 MB each; the cards never show them that large.
- `tools/optimize_gifs.py` — re-encodes the oversized demo GIFs to `*-web.gif`
  (half frame rate, shared 256-colour palette, no dithering; roughly half the
  bytes). Originals are kept, only the `-web` versions are referenced.
- `tools/build_og.py` — the social preview card at `assets/img/og.jpg`.

## Local preview

```bash
python3 -m http.server 4321
```
