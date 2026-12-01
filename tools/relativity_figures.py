#!/usr/bin/env python3
"""Build and embed introductory diagrams for the existing Chapter 8 notes.

Standard library only. Curves are calculated model values, never measurements.
"""
import base64
from html import escape
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets/relativity-notes'
INK, TEAL, BLUE, GREY = '#182e3c', '#086b72', '#185bb5', '#526875'


def text(x, y, label, size=21, anchor='start', colour=INK):
    return (f'<text x="{x}" y="{y}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{colour}">{escape(label)}</text>')


def line(x1, y1, x2, y2, colour=TEAL, dash=False, arrow=False):
    return (f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" fill="none" '
            f'stroke="{colour}" stroke-width="3"'
            + (' stroke-dasharray="7 5"' if dash else '')
            + (' marker-end="url(#arrow)"' if arrow else '') + '/>')


def dot(x, y, colour=TEAL):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{colour}"/>'


def save(name, title, description, height, parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="680" height="{height}" '
           f'viewBox="0 0 680 {height}" role="img" aria-labelledby="title desc">'
           f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>'
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
           'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
           f'<path d="M0 0L10 5L0 10Z" fill="{TEAL}"/></marker></defs>'
           '<g font-family="Arial, Helvetica, sans-serif">'
           f'<rect width="680" height="{height}" fill="white"/>'
           + text(24, 35, title, 25, colour=TEAL) + ''.join(parts) + '</g></svg>\n')
    (ASSETS / f'{name}.svg').write_text(svg)


def build_figures():
    ASSETS.mkdir(parents=True, exist_ok=True)
    save('reference-frames', 'One boat, velocities in different frames',
         'Downstream is positive, to the right. Boat relative to water: +10 km/h; '
         'water relative to Earth: +5.0 km/h; boat relative to Earth: +15 km/h. '
         'Arrow lengths share a common scale. These are ordinary speeds.', 340, [
             text(24, 74, 'Downstream is +x →   ·   ordinary-speed model', 20),
             text(24, 120, 'Boat / water: +10 km/h'), line(305, 114, 505, 114, arrow=True),
             text(24, 176, 'Water / Earth: +5.0 km/h'), line(305, 170, 405, 170, arrow=True),
             text(24, 232, 'Boat / Earth: +15 km/h'), line(305, 226, 605, 226, arrow=True),
             text(24, 287, '+10 + (+5.0) = +15 km/h', 23),
             text(24, 320, 'Earth / boat: −15 km/h (upstream in the boat frame)', 20),
         ])
    save('simultaneity', 'Compare emission times, not arrival times',
         'Platform lamps A and B are fixed, with B farther along positive x. '
         'The train moves right. Synchronized platform clocks assign the same '
         'emission time to A and B. The train frame assigns B an earlier emission '
         'than A, after correcting for signal travel time. The drawing is schematic.', 370, [
             text(24, 77, 'Platform positions (schematic):'),
             line(74, 130, 605, 130, GREY), dot(105, 130), dot(545, 130),
             text(105, 111, 'A', 24, 'middle'), text(545, 111, 'B', 24, 'middle'),
             text(325, 160, 'Δx = xB − xA > 0   ·   +x →', 20, 'middle'),
             line(260, 196, 420, 196, arrow=True), text(24, 202, 'Train velocity +v'),
             text(24, 253, 'Platform frame: tB = tA', 23),
             text(24, 291, 'Train frame: t′B < t′A   →   B emits first', 23),
             text(24, 340, 'Each frame corrects for the light’s travel time.', 21),
         ])
    # The outside-frame triangle is a 3:4:5 triangle for beta = 0.80.
    # h = 0.45 m, each diagonal = 0.75 m, each horizontal leg = 0.60 m.
    save('light-clock', 'The same tick, two light paths',
         'An illustrative clock has mirror separation h = 0.45 m and a 3.0 ns '
         'rest-frame round trip. In the outside frame at 0.80c, one leg is a '
         'right triangle of height 0.45 m, base 0.60 m and light path 0.75 m. '
         'The full outside tick takes 5.0 ns. Both frames measure c.', 515, [
             text(24, 77, 'Clock rest frame', 23), text(286, 77, 'Outside frame · v = 0.80c', 23),
             line(90, 130, 160, 130, GREY), line(90, 280, 160, 280, GREY),
             line(116, 278, 116, 134, arrow=True), line(136, 134, 136, 278, arrow=True),
             text(24, 318, 'h = 0.45 m'), text(24, 350, 'Up, then down'),
             # 150/200 pixel legs preserve the physical 3:4:5 proportions.
             line(230, 280, 630, 280, GREY, dash=True),
             line(230, 280, 430, 130, arrow=True), line(430, 130, 630, 280, arrow=True),
             line(430, 130, 430, 280, GREY, dash=True),
             line(410, 130, 450, 130, GREY),
             line(210, 280, 250, 280), line(610, 280, 650, 280),
             text(300, 150, '0.75 m', 20, 'middle'),
             text(447, 224, 'h = 0.45 m', 19),
             text(330, 312, '0.60 m', 20, 'middle'),
             text(430, 350, 'Clock moves right during the tick →', 19, 'middle'),
             text(24, 404, 'Δτ = 3.0 ns'), text(286, 404, 'Δt = 5.0 ns'),
             text(24, 445, 'Each leg: (cΔt/2)² = h² + (vΔt/2)²', 23),
             text(24, 486, 'Longer path at the same c → longer measured time.', 21),
         ])
    build_curve('time-dilation', 'Moving-clock time grows with speed',
                'Vertical axis is the dimensionless ratio Δt/Δτ = γ. Horizontal '
                'axis is speed fraction v/c, dimensionless, from 0 to 1. The '
                'curve begins at 1 and grows without bound as v approaches c. '
                'At 0.80c the ratio is 1.667; 3.0 ns becomes 5.0 ns.',
                lambda b: 1/sqrt(1-b*b), 5, [0, 1, 2, 3, 4, 5],
                'Time ratio Δt/Δτ = γ (no units)', 0.80, '0.80c → 1.667',
                'A 3.0 ns proper tick takes 5.0 ns outside.',
                'Curve continues upward; v = c is excluded.')
    build_curve('length-contraction', 'Moving length shrinks along the motion',
                'Vertical axis is the dimensionless length ratio L/L₀. Horizontal '
                'axis is speed fraction v/c, dimensionless, from 0 to 1. The '
                'curve decreases from 1 toward zero, with v = c excluded. At '
                '0.995c the ratio is about 0.100. A 1.00 m rest-length stick '
                'is measured as 0.100 m using simultaneous endpoints.',
                lambda b: sqrt(1-b*b), 1, [0, .2, .4, .6, .8, 1],
                'Length ratio L/L₀ (no units)', .995, '0.995c → 0.100',
                '1.00 m at rest → 0.100 m at 0.995c.',
                'Measure both endpoints simultaneously in your frame.')


def build_curve(name, title, description, function, ymax, yticks, ylabel,
                example, example_label, takeaway, note):
    # Plot domain ends strictly below c. The light-speed boundary is not a datum.
    left, right, top, bottom = 85, 625, 125, 415
    x = lambda b: left + (right-left)*b
    y = lambda value: bottom - (bottom-top)*value/ymax
    parts = [text(24, 78, ylabel, 21)]
    for tick in yticks:
        parts += [line(left, y(tick), right, y(tick), '#dce4e7'),
                  text(left-13, y(tick)+7, f'{tick:g}', 19, 'end')]
    for tick in [0, .2, .4, .6, .8, 1]:
        parts += [line(x(tick), bottom, x(tick), bottom+7, GREY),
                  text(x(tick), bottom+30, f'{tick:g}', 19, 'middle')]
    parts += [line(left, top, left, bottom, GREY), line(left, bottom, right, bottom, GREY),
              line(right, top, right, bottom, GREY, dash=True),
              text(355, 481, 'Speed fraction v/c (no units)', 21, 'middle')]
    # Include the annotated sample exactly, as well as smooth model samples.
    betas = sorted(set([i/1000 for i in range(1000)] + [example]))
    points = [(x(b), y(function(b))) for b in betas if function(b) <= ymax]
    path = 'M' + 'L'.join(f'{a:.3f} {b:.3f}' for a, b in points)
    parts += [f'<path d="{path}" fill="none" stroke="{TEAL}" stroke-width="4"/>',
              dot(x(example), y(function(example)), BLUE)]
    # Put annotations in open space, with a leader to the calculated point.
    lx, ly = (300, 270) if name == 'time-dilation' else (300, 350)
    parts += [text(lx, ly, example_label, 23, colour=BLUE),
              line(lx+110, ly+10, x(example)-7, y(function(example)), BLUE, dash=True),
              text(24, 526, takeaway, 23), text(24, 561, note, 20)]
    save(name, title, description, 585, parts)


FIGURES = (
    ('FRAMES', 'reference-frames',
     'Signed downstream velocities: boat relative to water +10 km/h, water relative to Earth +5.0 km/h, boat relative to Earth +15 km/h.',
     'Ordinary-speed velocity addition. Arrow lengths use one scale; each label names both the object and its reference frame.'),
    ('SIMULTANEITY', 'simultaneity',
     'Platform lamp B is ahead of lamp A in the train’s direction. Simultaneous platform emissions are assigned different emission times in the train frame: B first.',
     'The same two emissions, timed in two frames. This schematic compares assigned event times after correcting for signal travel, rather than the order in which light is seen.'),
    ('LIGHT_CLOCK', 'light-clock',
     'Light-clock rest tick 3.0 ns, mirror separation 0.45 m. At 0.80c the outside triangle has legs 0.45 m and 0.60 m and hypotenuse 0.75 m; the round trip takes 5.0 ns.',
     'Illustrative geometry for the existing 0.80c example, using c ≈ 0.300 m/ns. One tick is a full round trip. The outside triangle shows one half-tick; h is perpendicular to motion.'),
    ('TIME_DILATION', 'time-dilation',
     'Calculated Δt/Δτ versus v/c: 1 at rest, 1.667 at 0.80c, increasing without bound toward c. The plotted vertical range stops at 5; v = c is excluded.',
     'Calculated time-dilation model: Δt/Δτ = 1/√(1 − (v/c)²). Both axes are ratios without units. The curve continues above the displayed range as v approaches c.'),
    ('LENGTH', 'length-contraction',
     'Calculated L/L₀ versus v/c decreases from 1 at rest toward zero near c. At 0.995c, L/L₀ ≈ 0.100. The endpoint v = c is excluded.',
     'Calculated longitudinal length-contraction model: L/L₀ = √(1 − (v/c)²). The marked point uses the existing metre-stick example. Only lengths parallel to motion contract.'),
)


def embed_figures(page):
    for marker, name, alt, caption in FIGURES:
        token = f'<p>RELATIVITY_FIGURE_{marker}</p>'
        assert page.count(token) == 1, marker
        data = base64.b64encode((ASSETS / f'{name}.svg').read_bytes()).decode()
        figure = (f'<figure class="diagram relativity-diagram" id="figure-{name}">'
                  f'<div class="relativity-figure-scroll" tabindex="0" role="region" '
                  f'aria-label="{escape(name.replace("-", " "))} diagram; scroll horizontally on narrow screens">'
                  f'<img src="data:image/svg+xml;base64,{data}" alt="{escape(alt, quote=True)}" loading="lazy">'
                  '</div><figcaption><span class="relativity-scroll-hint">Scroll sideways to see the full diagram; keyboard users can focus it and use the arrow keys. </span>AI-authored instructional diagram. '
                  f'{escape(caption)}</figcaption></figure>')
        page = page.replace(token, figure)
        # The shared builder indexes manuscript text before embedding figures.
        page = page.replace(f'relativity_figure_{marker.lower()}', escape(alt.lower(), quote=True))
    assert 'RELATIVITY_FIGURE_' not in page
    return page.replace('</style>', '''
.relativity-figure-scroll{overflow-x:auto}
.relativity-figure-scroll img{min-width:560px}
.relativity-figure-scroll:focus-visible{outline:3px solid var(--blue);outline-offset:4px}
.relativity-scroll-hint{display:none}
@media(max-width:640px){.relativity-scroll-hint{display:block;margin-bottom:6px}}
@media print{.relativity-scroll-hint{display:none}.relativity-figure-scroll{overflow:visible}.relativity-figure-scroll img{min-width:0;width:100%;max-height:210mm;object-fit:contain}.relativity-diagram{break-inside:avoid}}
</style>''', 1)


if __name__ == '__main__':
    build_figures()
