#!/usr/bin/env python3
"""Generate projects/index.html from assets/data/projects.json.

Output is plain static HTML committed to the repo — GitHub Pages serves it
directly. Re-run this whenever projects.json changes.

    python3 tools/build_cards.py
"""
import json
import pathlib

from project_drawings import svg

ROOT = pathlib.Path(__file__).resolve().parent.parent


def card(p):
    slug = p["slug"]
    return f"""      <a class="proj reveal" href="../{slug}/">
        <div class="proj__when"><b>{p["year"]}</b><span>{p["tag"]}</span></div>
        <div class="proj__what">
          <h3 class="proj__title">{p["title"]}</h3>
          <p class="proj__org">{p["org"]}</p>
          <p class="proj__blurb">{p["blurb"]}</p>
        </div>
        <div class="proj__lens">{svg(slug)}</div>
      </a>"""


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Projects — Rohan Gangakhedkar</title>
<meta name="description" content="Selected academic work in perception, controls and mechanical design — NYU and the University of Auckland, 2020–2023.">
<meta property="og:type" content="website">
<meta property="og:title" content="Projects — Rohan Gangakhedkar">
<meta property="og:description" content="Selected academic work in perception, controls and mechanical design, 2020–2023.">
<meta property="og:image" content="https://rohang9929.github.io/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate icon" href="../assets/img/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/site.css">
</head>
<body>

<header class="head">
  <div class="head__in">
    <a class="head__name" href="../">Rohan Gangakhedkar<span>.</span></a>
    <nav class="head__nav">
      <a href="../#work">Work</a>
      <a href="./">Projects</a>
      <a href="../#about" class="is-hide-xs">About</a>
      <a href="../resume/" class="is-cta">Résumé</a>
    </nav>
  </div>
</header>

<main>
<section class="sec">
  <div class="shell">
    <div class="sec__head">
      <h2 class="sec__title">Projects</h2>
      <span class="sec__num">Academic · 2020–2023</span>
    </div>

    <p class="lede" style="margin:-16px 0 20px">
      Coursework and research from my master's at NYU and my degree in Auckland —
      perception, optimal control, reinforcement learning and mechanical design.
      It predates my work at Eyebot, but it is where most of this started.
    </p>

    <div class="projs">
{cards}
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="shell foot__in">
    <div class="foot__cta">
      <p class="kicker kicker--muted">Get in touch</p>
      <p class="display" style="margin-top:14px">Always happy to talk <em>optics, vision<br>and hard measurements.</em></p>
      <div class="foot__links">
        <a href="mailto:rohang9929@gmail.com">Email</a>
        <a href="https://www.linkedin.com/in/rohan-gangakhedkar/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="https://github.com/RohanG9929" target="_blank" rel="noopener">GitHub</a>
        <a href="../resume/">Résumé</a>
      </div>
    </div>
    <div class="foot__meta">
      Auckland → New York → Boston<br>
      © <span id="yr">2026</span> Rohan Gangakhedkar
    </div>
  </div>
</footer>

<script src="../assets/js/site.js"></script>
</body>
</html>
"""


def main():
    projects = json.loads((ROOT / "assets/data/projects.json").read_text())
    out = ROOT / "projects"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(
        PAGE.format(cards="\n".join(card(p) for p in projects)), encoding="utf-8"
    )
    print(f"wrote projects/index.html with {len(projects)} projects")


if __name__ == "__main__":
    main()
