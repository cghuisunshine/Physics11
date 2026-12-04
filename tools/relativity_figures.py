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
    save('interferometer', 'The interferometer test · split and recombine',
         'Simplified top view: lamp light reaches a 45-degree beam splitter. '
         'One part travels right to mirror 1 and back; the other travels up '
         'to mirror 2 and back. Returning light recombines toward a viewing '
         'telescope, where interference fringes are observed. The whole '
         'apparatus is rotated to test for an orientation-dependent fringe shift. '
         'Outgoing and returning rays are drawn apart for clarity; not to scale.', 625, [
             text(24, 73, 'Simplified top view · arrows show light travel', 20),
             # Ray separation is schematic; each arm is one round-trip path.
             '<rect x="46" y="252" width="80" height="46" rx="8" '
             'fill="#edf5f5" stroke="#526875" stroke-width="2"/>',
             text(86, 281, 'Lamp', 20, 'middle'),
             line(126, 275, 273, 275, arrow=True),
             line(300, 275, 321, 267), line(321, 267, 520, 267),
             line(350, 267, 440, 267, arrow=True),
             line(520, 283, 321, 283), line(321, 283, 300, 275),
             line(460, 283, 370, 283, arrow=True),
             line(300, 275, 292, 250), line(292, 250, 292, 105),
             line(292, 230, 292, 160, arrow=True),
             line(308, 105, 308, 250), line(308, 250, 300, 275),
             line(308, 150, 308, 220, arrow=True),
             '<path d="M520 245V305M270 105H330" stroke="#182e3c" stroke-width="7"/>',
             text(540, 268, 'Mirror 1', 20),
             text(300, 94, 'Mirror 2', 20, 'middle'),
             text(375, 246, 'Arm 1', 20), text(203, 177, 'Arm 2', 20),
             # A / splitter reflects incoming rightward light upward and
             # returning leftward light downward toward the telescope.
             '<path d="M273 302L327 248" stroke="#185bb5" stroke-width="6"/>',
             line(211, 338, 280, 300, GREY),
             text(45, 355, 'Beam splitter', 20, colour=BLUE),
             text(45, 381, '(partly reflecting)', 18),
             line(300, 304, 300, 414, arrow=True),
             text(326, 346, 'Returning light', 19),
             text(326, 372, 'recombines', 19),
             '<rect x="280" y="422" width="40" height="52" rx="4" '
             'fill="#edf5f5" stroke="#526875" stroke-width="2"/>',
             text(344, 444, 'Viewing telescope', 20),
             text(344, 472, 'Bright / dark bands (fringes)', 18),
             '<path d="M489 178A43 43 0 1 1 550 178" fill="none" '
             'stroke="#086b72" stroke-width="3" marker-end="url(#arrow)"/>',
             text(519, 204, 'Rotate the whole', 18, 'middle'),
             text(519, 228, 'apparatus', 18, 'middle'),
             text(24, 518, 'Test: do the bright / dark bands move when turned?', 21),
             text(24, 552, 'Ether model: turning should move the bands measurably.', 20),
             text(24, 583, 'Result: the shift was far smaller than predicted.', 20),
             text(24, 612, 'Schematic; return rays separated for clarity; not to scale.', 18, colour=GREY),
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
    mirror_top, mirror_bottom = 150, 300
    snapshots = [(230, '0 ns', 'Emit'), (430, '2.5 ns', 'Reflect'), (630, '5.0 ns', 'Return')]
    snapshot_parts = []
    for x, time, event in snapshots:
        snapshot_parts.extend([
            line(x, mirror_top, x, mirror_bottom, GREY, dash=True),
            f'<rect x="{x - 24}" y="{mirror_top - 3}" width="48" height="6" fill="{INK}"/>',
            f'<rect x="{x - 24}" y="{mirror_bottom - 3}" width="48" height="6" fill="{INK}"/>',
            text(x, 354, time, 20, 'middle'),
            text(x, 378, event, 18, 'middle'),
        ])
    save('light-clock', 'The same tick, two light paths',
         'An illustrative clock has mirror separation h = 0.45 m and a 3.0 ns '
         'rest-frame round trip. In the outside frame at 0.80c, three snapshots show '
         'both mirrors vertically aligned at 0, 2.5, and 5.0 ns. The light leaves '
         'the bottom mirror, reflects at the top, and returns to the bottom. Each '
         'diagonal leg is 0.75 m, with a 0.60 m horizontal shift and 0.45 m vertical '
         'separation. Both frames measure c.', 542, [
             text(24, 77, 'Clock rest frame', 23), text(286, 77, 'Outside frame · v = 0.80c', 23),
             text(430, 112, 'Both mirrors at three clock positions', 20, 'middle'),
             line(90, mirror_top, 160, mirror_top, INK),
             line(90, mirror_bottom, 160, mirror_bottom, INK),
             line(116, mirror_bottom - 2, 116, mirror_top + 4, arrow=True),
             line(136, mirror_top + 4, 136, mirror_bottom - 2, arrow=True),
             text(24, 354, 'h = 0.45 m'), text(24, 378, 'Up, then down', 18),
             # 150/200 pixel legs preserve the physical 3:4:5 proportions.
             line(230, mirror_bottom, 630, mirror_bottom, GREY, dash=True),
             *snapshot_parts,
             line(230, mirror_bottom, 430, mirror_top),
             line(430, mirror_top, 630, mirror_bottom),
             line(310, 240, 330, 225, arrow=True), line(510, 210, 530, 225, arrow=True),
             dot(230, mirror_bottom), dot(430, mirror_top), dot(630, mirror_bottom),
             text(310, 187, '0.75 m', 20, 'middle'),
             text(447, 251, 'h = 0.45 m', 19),
             text(330, 326, '0.60 m', 19, 'middle'), text(530, 326, '0.60 m', 19, 'middle'),
             text(24, 419, 'Each pair: top and bottom mirrors at the labelled time.', 20),
             text(24, 453, 'Δτ = 3.0 ns'), text(286, 453, 'Δt = 5.0 ns'),
             text(24, 489, 'Each leg: (cΔt/2)² = h² + (vΔt/2)²', 23),
             text(24, 523, 'Longer path at the same c → longer measured time.', 21),
         ])
    save('muon-frames', 'One decay, two descriptions',
         'Two snapshots at the muon’s creation, with later motion indicated '
         'by arrows. In the Earth frame, the muon moves down through the '
         'atmosphere toward stationary ground, and its population has a '
         'time-dilated mean lifetime. In the muon frame, the muon is at rest '
         'and the ground moves up through a shorter, length-contracted '
         'atmosphere; its proper mean lifetime is unchanged. Both frames '
         'agree whether this muon reaches the ground before decaying. '
         'Individual lifetimes vary. Schematic, not to scale.', 660, [
             text(24, 73, 'At creation · idealized constant-speed motion', 20),
             '<rect x="24" y="94" width="306" height="456" rx="12" '
             'fill="#f8fbfc" stroke="#dce4e7"/>',
             '<rect x="350" y="94" width="306" height="456" rx="12" '
             'fill="#f8fbfc" stroke="#dce4e7"/>',
             text(44, 127, 'Earth frame', 23, colour=TEAL),
             text(370, 127, 'Muon frame', 23, colour=TEAL),
             # Both panels start at the same creation event. Heights are
             # qualitative, so no speed or numerical contraction is implied.
             '<rect x="45" y="173" width="264" height="215" fill="#e5f1f7"/>',
             '<rect x="371" y="173" width="264" height="88" fill="#e5f1f7"/>',
             line(45, 173, 309, 173, GREY, dash=True),
             line(371, 173, 635, 173, GREY, dash=True),
             text(44, 157, 'Muon created here', 18),
             text(370, 157, 'Same creation event', 18),
             '<circle cx="91" cy="173" r="15" fill="white" stroke="#185bb5" stroke-width="3"/>',
             text(91, 180, 'μ', 22, 'middle', BLUE),
             '<circle cx="417" cy="173" r="15" fill="white" stroke="#185bb5" stroke-width="3"/>',
             text(417, 180, 'μ', 22, 'middle', BLUE),
             line(91, 202, 91, 365, arrow=True),
             text(113, 246, 'Muon moves', 19),
             text(113, 272, 'down at speed v', 19),
             text(113, 331, 'Atmosphere', 19, colour=GREY),
             text(441, 211, 'Muon at rest', 19),
             text(441, 241, 'Shorter atmosphere', 18, colour=GREY),
             line(45, 388, 309, 388, INK),
             text(44, 418, 'Ground at rest', 19),
             line(371, 261, 635, 261, INK),
             # In this frame Earth approaches the stationary muon.
             line(417, 365, 417, 286, arrow=True),
             text(441, 318, 'Ground moves', 19),
             text(441, 344, 'up at speed v', 19),
             text(44, 462, 'Time dilation', 22, colour=TEAL),
             text(44, 495, 'Longer mean lifetime', 20),
             text(44, 524, 'for the moving muons', 19),
             text(370, 462, 'Length contraction', 22, colour=TEAL),
             text(370, 495, 'Shorter trip for the ground', 19),
             text(370, 524, 'Same proper mean lifetime', 19),
             text(24, 583, 'Same outcome: reaches the ground or decays first in both frames.', 20),
             text(24, 615, 'Mean lifetime is an average; each muon’s decay time varies.', 19),
             text(24, 646, 'Arrows indicate later motion. Schematic; not to scale.', 18, colour=GREY),
         ])
    save('round-trip-clocks', 'Compare clocks when they meet again',
         'Schematic spacetime diagram in the Earth frame, with time increasing '
         'upward and distance from Earth increasing rightward. The Earth clock '
         'stays at one position. The traveller leaves at the departure event, '
         'moves away, changes direction at the turnaround, and returns to the '
         'Earth clock at the reunion event. Both paths share departure and '
         'reunion. For equal cruising speed magnitudes, the traveller’s elapsed '
         'proper time is the sum of the Earth-frame cruise durations divided '
         'by gamma. Turnaround time is neglected; the graph is not to scale.', 710, [
             text(24, 73, 'Earth-frame spacetime diagram · read upward in time', 20),
             # Time and position are schematic coordinates, not a numerical
             # slope scale. Both worldlines share the same endpoint events.
             line(64, 440, 64, 110, GREY, arrow=True),
             line(64, 440, 623, 440, GREY, arrow=True),
             '<g transform="translate(31 283) rotate(-90)">'
             + text(0, 0, 'Earth-frame time', 19, 'middle') + '</g>',
             text(360, 474, 'Distance from Earth →', 20, 'middle'),
             line(185, 400, 185, 125, GREY, dash=True),
             text(123, 248, 'Earth', 19, 'middle', GREY),
             text(123, 274, 'clock', 19, 'middle', GREY),
             line(185, 400, 410, 262, arrow=True),
             line(410, 262, 185, 125, arrow=True),
             dot(185, 400, BLUE), dot(410, 262, BLUE), dot(185, 125, BLUE),
             text(207, 120, 'Reunion · compare clocks here', 21, colour=BLUE),
             text(207, 422, 'Departure · clocks set together', 20, colour=BLUE),
             text(365, 174, 'Return cruise', 20),
             text(365, 200, 'toward Earth', 18, colour=GREY),
             text(295, 359, 'Outward cruise', 20),
             text(295, 385, 'away from Earth', 18, colour=GREY),
             text(431, 257, 'Turnaround', 21, colour=BLUE),
             text(431, 285, 'Traveller changes', 18),
             text(431, 310, 'cruising frame', 18),
             '<rect x="24" y="495" width="632" height="146" rx="12" '
             'fill="#edf5f5" stroke="#dce4e7"/>',
             text(42, 524, 'Add the traveller’s proper times on the cruise legs:', 20),
             text(42, 559, 'Δτ = Δt_out / γ + Δt_back / γ', 24, colour=TEAL),
             text(42, 592, 'Same speed magnitude: Δτ = (Δt_out + Δt_back) / γ', 21),
             text(42, 622, 'Δt_out and Δt_back: Earth-frame cruise durations.', 19),
             text(24, 671, 'γ = 1/√(1 − (v/c)²); v is the cruising speed magnitude.', 19),
             text(24, 699, 'Brief turnaround time neglected. Schematic; not to scale.', 18, colour=GREY),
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
    ('INTERFEROMETER', 'interferometer',
     'Lamp light splits into perpendicular round trips to two mirrors, then recombines at a viewing telescope. Rotating the whole apparatus tests for a fringe shift; the observed shift was far smaller than the stationary-ether prediction.',
     'Simplified Michelson interferometer: both returning beams contribute to interference fringes at the telescope. Outgoing and returning rays are separated for clarity. Schematic; not to scale; repeated reflections and the glass compensating plate of the historical apparatus are omitted.'),
    ('SIMULTANEITY', 'simultaneity',
     'Platform lamp B is ahead of lamp A in the train’s direction. Simultaneous platform emissions are assigned different emission times in the train frame: B first.',
     'The same two emissions, timed in two frames. This schematic compares assigned event times after correcting for signal travel, rather than the order in which light is seen.'),
    ('LIGHT_CLOCK', 'light-clock',
     'Light-clock rest tick 3.0 ns. The outside frame shows both mirrors aligned vertically, 0.45 m apart, at 0, 2.5, and 5.0 ns. The light goes from the bottom mirror to the top and back to the bottom, covering 0.75 m diagonally per leg as the clock moves 0.60 m right.',
     'Three snapshots of one clock moving right at 0.80c. Each pair shows the top and bottom mirrors at the same outside-frame time. The teal path connects emission, reflection, and return across the snapshots.'),
    ('TIME_DILATION', 'time-dilation',
     'Calculated Δt/Δτ versus v/c: 1 at rest, 1.667 at 0.80c, increasing without bound toward c. The plotted vertical range stops at 5; v = c is excluded.',
     'Calculated time-dilation model: Δt/Δτ = 1/√(1 − (v/c)²). Both axes are ratios without units. The curve continues above the displayed range as v approaches c.'),
    ('MUON_FRAMES', 'muon-frames',
     'At creation, the Earth frame shows a downward-moving muon above stationary ground, with a longer mean lifetime. The muon frame shows the muon at rest above a shorter atmosphere, with the ground moving upward and the proper mean lifetime unchanged. Both frames agree whether it reaches the ground before decaying.',
     'The same muon in two inertial frames, approximating its motion as constant and straight. Each panel shows positions at creation, simultaneous in that panel’s frame; arrows indicate subsequent motion at relative speed v. Shaded regions mark the distance to the ground. An individual decay time is not fixed by the population mean. Schematic; not to scale.'),
    ('LENGTH', 'length-contraction',
     'Calculated L/L₀ versus v/c decreases from 1 at rest toward zero near c. At 0.995c, L/L₀ ≈ 0.100. The endpoint v = c is excluded.',
     'Calculated longitudinal length-contraction model: L/L₀ = √(1 − (v/c)²). The marked point uses the existing metre-stick example. Only lengths parallel to motion contract.'),
    ('ROUND_TRIP_CLOCKS', 'round-trip-clocks',
     'Earth-frame spacetime diagram: the Earth clock stays at one position while the traveller goes outward, turns around, and returns. The clocks share departure and reunion events. With equal cruising speed magnitudes, add the Earth-frame leg durations divided by γ to obtain the traveller’s elapsed proper time.',
     'Time increases upward; position increases rightward. Dashed: Earth clock; solid arrows: traveller. Compare elapsed readings directly at reunion. The traveller switches inertial cruising frames at turnaround. Δτ is the traveller’s elapsed cruise time, and Δt_out and Δt_back are measured in the Earth frame. One γ applies only when both cruise speeds have the same magnitude; for different speeds, use each leg’s own γ. Brief turnaround time is neglected. Schematic; not to scale.'),
)


def embed_figures(page, figures=FIGURES):
    for marker, name, alt, caption in figures:
        token = f'<p>RELATIVITY_FIGURE_{marker}</p>'
        assert page.count(token) == 1, marker
        data = base64.b64encode((ASSETS / f'{name}.svg').read_bytes()).decode()
        example_class = ' example-diagram' if name.startswith('example-') else ''
        caption += ' Schematic; not to scale.' if example_class else ''
        figure = (f'<figure class="diagram relativity-diagram{example_class}" id="figure-{name}">'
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
