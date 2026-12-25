"""Line drawings for the projects page, one per project slug.

Each is a 160x160 SVG drawn in the site's ink and brass, shown inside a round
lens frame. Colours come from CSS classes (site.css, "project index"):
i = ink line, f = faint ink line, b = brass line, bf = brass fill, p = paper fill.
"""
import math


def _line(cls, *pts):
    return f'<path class="{cls}" d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>'


def _poly(cls, *pts):
    return f'<path class="{cls}" d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z"/>'


def _dot(cls, x, y, r):
    return f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'


def _on_quad(q, u, v):
    """Point at (u, v) in 0..1 inside a four-cornered plane."""
    a, b, c, d = q
    return tuple((1 - u) * (1 - v) * a[k] + u * (1 - v) * b[k] + u * v * c[k] + (1 - u) * v * d[k]
                 for k in (0, 1))


def loftr():
    out = []
    for x in (25, 91):
        out.append(f'<rect class="i" x="{x}" y="50" width="44" height="60" rx="1.5"/>')
        out.append(_line('f', (x, 98), (x + 13, 80), (x + 22, 91), (x + 32, 72), (x + 44, 88)))
    for (x1, y1), (x2, y2) in (((38, 80), (104, 80)), ((57, 72), (123, 72)),
                               ((47, 91), (113, 91)), ((34, 62), (99, 60)), ((61, 101), (126, 103))):
        out += [_line('b', (x1, y1), (x2, y2)), _dot('bf', x1, y1, 2.4), _dot('bf', x2, y2, 2.4)]
    return out


def stitching():
    return ['<rect class="i" x="24" y="52" width="66" height="54" rx="1.5"/>',
            '<rect class="i" x="70" y="56" width="66" height="54" rx="1.5"/>',
            *[_line('b', (70, y), (90, y - 8)) for y in range(66, 107, 7)],
            _line('i', (24, 94), (44, 72), (57, 86), (80, 63), (102, 88), (116, 76), (136, 96))]


def quadrotor():
    def quad(x, y, deg, cls):
        return (f'<g transform="translate({x} {y}) rotate({deg})">'
                f'<path class="{cls}" d="M-14,0 H14 M-14,0 V-6 M14,0 V-6 M-20,-6 H-8 M8,-6 H20"/></g>')
    return ['<g transform="translate(80 80) scale(.84) translate(-80 -82)">',
            '<path class="f dash" d="M20,116 C56,116 42,46 80,46 S104,116 140,116"/>',
            quad(33, 113, -8, 'i'), quad(54, 76, -72, 'i'), quad(80, 46, 180, 'b'),
            quad(106, 76, 72, 'i'), quad(127, 113, 8, 'i'), '</g>']


def pendulum():
    cx, cy, r = 80, 88, 46
    at = lambda deg: (cx + r * math.sin(math.radians(deg)), cy - r * math.cos(math.radians(deg)))
    out = [f'<circle class="f dash" cx="{cx}" cy="{cy}" r="{r}"/>']
    for deg in (170, 125, 82, 40):
        out += [_line('f', (cx, cy), at(deg)), _dot('i p', *at(deg), 4.5)]
    return out + [_line('b thick', (cx, cy), at(0)), _dot('bf', *at(0), 7), _dot('i p', cx, cy, 3.5)]


def pose():
    q = ((30, 104), (94, 84), (134, 108), (66, 134))
    cam = (96, 38)
    out = [_line('b', cam, c) for c in q] + [_poly('i p', *q)]
    n = 4
    for r in range(n):
        for c in range(n):
            u, v, s = (c + .2) / n, (r + .2) / n, .6 / n
            out.append(_poly('bf' if (r, c) == (1, 2) else 'i', *[_on_quad(q, u + a, v + b)
                       for a, b in ((0, 0), (s, 0), (s, s), (0, s))]))
    return out + ['<g transform="translate(96 34) rotate(8)"><rect class="i p" x="-11" y="-7" width="22" '
                  'height="13" rx="2"/><path class="i" d="M-4,6 L-7,12 H7 L4,6"/></g>']


def cube():
    q = ((40, 102), (84, 120), (122, 96), (78, 80))
    top = [(x, y - 44) for x, y in q]
    out = [_poly('i p', *q)]
    for u, v, w, h in ((.16, .16, .22, .44), (.38, .16, .2, .2), (.62, .4, .2, .42), (.36, .62, .26, .2)):
        out.append(_poly('inkf', *[_on_quad(q, u + a, v + b) for a, b in ((0, 0), (w, 0), (w, h), (0, h))]))
    return out + [_poly('b thick', *q), _poly('b thick', *top)] + [_line('b thick', a, b) for a, b in zip(q, top)]


def line_follow():
    return ['<path class="track" d="M14,112 C52,114 46,60 82,62 S112,104 148,82"/>',
            _dot('i p', 104, 48, 8), _dot('f', 104, 48, 13),
            '<g transform="translate(70 66) rotate(-24)"><path class="b" d="M15,-7 L36,-15 M15,7 L36,15"/>'
            '<rect class="i p" x="-17" y="-11" width="32" height="22" rx="4"/>'
            '<path class="i thick" d="M-11,-14 H-2 M-11,14 H-2 M4,-14 H11 M4,14 H11"/>'
            '<circle class="bf" cx="8" cy="0" r="3"/></g>']


def gripper():
    out = [_dot('b thick', 80, 104, 19), '<path class="b" d="M70,98 A14,14 0 0 1 80,91"/>',
           '<rect class="i p" x="70" y="24" width="20" height="14" rx="1.5"/>',
           '<rect class="i p" x="52" y="38" width="56" height="10" rx="2"/>']
    for s in (-1, 1):
        a, b, c = (80 + s * 20, 50), (80 + s * 40, 78), (80 + s * 25, 108)
        d = f'M{a[0]},{a[1]} L{b[0]},{b[1]} L{c[0]},{c[1]}'
        out += [f'<path class="link" d="{d}"/><path class="link link--in" d="{d}"/>',
                _dot('i p', *a, 3), _dot('i p', *b, 3)]
    return out


DRAWINGS = {
    'loftr-in-tensorflow': loftr, 'image-stitching': stitching, 'ilqr': quadrotor,
    'q-learning-pendulum': pendulum, 'vision-pose-estimation': pose, 'augmented-cube': cube,
    'line-following': line_follow, 'dexterous-manipulator': gripper,
}


def svg(slug):
    return ('<svg viewBox="0 0 160 160" aria-hidden="true" focusable="false">'
            + ''.join(DRAWINGS[slug]()) + '</svg>')
