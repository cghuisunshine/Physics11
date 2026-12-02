#!/usr/bin/env python3
"""AI-authored, algebra-based visuals for the remaining optics examples.

All curves and image positions are ideal model calculations, not measured data.
Ray diagrams use solid directed light paths and dashed virtual extensions.
"""
from html import escape
from math import asin, cos, radians, sin
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets/optics-notes'


class Drawing:
    def __init__(self, title, description, height=500):
        self.height = height
        self.parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs><style>
text{{font-family:Arial,Helvetica,sans-serif;font-size:21px;fill:#203440}}
.title{{font-size:27px;font-weight:bold;fill:#075d64}}
.small{{font-size:19px}}.bold{{font-weight:bold}}
</style>''']
        for name, colour in [('light', '#ad4b1b'), ('out', '#086b72'), ('image', '#a32d78'), ('object', '#203440')]:
            self.parts.append(f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 10 5 0 10Z" fill="{colour}"/></marker>')
        self.parts += ['</defs>', f'<rect width="960" height="{height}" rx="12" fill="white"/>']
        self.text(28, 40, title, 'title')

    def text(self, x, y, value, cls='', anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(value)}</text>')

    def line(self, points, colour='#83979f', dash=False, arrow=None, width=2):
        coords = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
        self.parts.append(f'<polyline points="{coords}" fill="none" stroke="{colour}" stroke-width="{width}"'
                          + (' stroke-dasharray="7 6"' if dash else '')
                          + (f' marker-end="url(#{arrow})"' if arrow else '') + '/>')

    def ray(self, points, reflected=False, dash=False):
        self.line(points, '#086b72' if reflected else '#ad4b1b', dash,
                  None if dash else ('out' if reflected else 'light'), 3)

    def dimension(self, x1, x2, y, label):
        self.line([(x1, y-6), (x1, y+6), (x1, y), (x2, y), (x2, y-6), (x2, y+6)])
        self.text((x1+x2)/2, y-12, label, 'small', 'middle')

    def lens(self, x, y, diverging=False, extent=105):
        # Thin-lens symbol: inward arrowheads for diverging, outward for converging.
        self.line([(x, y-extent), (x, y+extent)], '#075d64', width=4)
        for sign in (-1, 1):
            tip = y + sign*(extent-18 if diverging else extent)
            base = tip + sign*18 if diverging else tip-sign*18
            self.line([(x-12, base), (x, tip), (x+12, base)], '#075d64', width=3)

    def save(self, slug):
        ASSETS.mkdir(exist_ok=True)
        (ASSETS / f'{slug}.svg').write_text('\n'.join(self.parts + ['</svg>']) + '\n')


# slug, height, accessible description, caption. Placement is explicit in the manuscript.
FIGURES = (
    ('orange-frequency-graph', 520,
     'Vacuum frequency in units of 10¹⁴ Hz versus wavelength in nm. The calculated inverse curve passes through 600 nm and 5.00 × 10¹⁴ Hz; dashed guides connect that point to both axes.',
     'Read 600 nm horizontally, then read 5.00 × 10¹⁴ Hz vertically. This is a calculated vacuum relation, not a ray path or measured data.'),
    ('distant-lamp-focus', 460,
     'Nearly parallel rays from a very distant lamp reflect from a concave mirror and meet on a screen near F. The screen is 18 cm in front of the vertex V. C is approximately 36 cm from V.',
     'Measure from V to the sharp screen image. For a very distant lamp, the screen lies near F, so f ≈ +18 cm. The lamp is off the drawing to the left.'),
    ('water-critical-angle', 500,
     'Two water-to-air ray diagrams. At the critical angle 48.8 degrees, the transmitted ray is along the surface. At 55 degrees, only a reflected ray is drawn in water, also 55 degrees to the normal; no refracted ray propagates into air.',
     'Compare the limiting critical ray with the question’s 55° ray. Angles are measured from the dashed normals. Partial reflection at the critical angle is omitted.'),
    ('glare-polarizer', 530,
     'Front views looking along the light direction compare horizontally polarized glare with a horizontal transmission axis, which passes it, and a vertical axis, which suppresses it. Field direction and transmission axis are labelled separately.',
     'Rotate a camera filter to compare these orientations. Horizontal glare is suppressed by a vertical transmission axis. Real glare is often only partly polarized, so it need not disappear.'),
    ('lens-shape-trials', 700,
     'Three schematic ray-box trials. A converging lens brings parallel rays to a real focus; a diverging lens spreads them as if from a focus on the incoming side. Equal and opposite thin lenses in contact leave the bundle approximately parallel.',
     'Follow the solid light arrows from left to right. Dashed lines locate the diverging lens’s virtual focus. The contact pair has zero net power only for equal and opposite powers in the ideal thin-lens approximation.'),
    ('lens-screen-example', 480,
     'An object 4.0 cm high is 30.0 cm to the left of a converging lens with focal length 20.0 cm. Two rays cross 60.0 cm to the right, at the tip of an inverted image 8.0 cm high on a screen.',
     'The parallel ray passes through the far F; the central ray continues straight. Their crossing puts the screen 60.0 cm away. The image arrow is twice as tall and inverted. Both axes use the same length scale.'),
    ('lens-at-two-f', 470,
     'An upright object at 2F on the left of a converging lens forms an inverted real image at 2F on the right. The object and image arrows have equal heights; solid rays meet on a screen.',
     'At 2f, the screen receives a real, inverted image of the same height: m = −1. Distances are shown as multiples of f; no numerical focal length is assumed.'),
    ('lens-inside-focus', 470,
     'An upright object halfway between the near focus and a converging lens sends two outgoing rays that diverge. Their dashed backward extensions meet on the object side at an upright virtual image twice as tall. No screen on the outgoing side receives it.',
     'One illustrative position inside f: dₒ = 0.5f gives dᵢ = −f and m = +2. Solid rays spread apart; only their dashed backward extensions meet. The investigation supplies no numerical distances.'),
    ('myopia-correction', 620,
     'Two schematic eye models. Without correction, incoming parallel rays focus in front of the retina. With a diverging lens before the eye, rays enter the eye spreading apart, then meet farther back at the retina.',
     'A diverging lens reduces the convergence produced by this eye. The corrected focus moves back to the retina. This schematic uses an ideal thin-lens eye; dimensions and lens strengths are illustrative.'),
    ('life-size-photo', 470,
     'An object and sensor are at twice the focal length on opposite sides of a converging lens. Two solid rays meet at an inverted image the same height as the object.',
     'For a life-size photograph, object-to-lens and lens-to-sensor distances are both 2f. Equal arrow heights show |m| = 1; the image is inverted.'),
)


def frequency_graph():
    _, height, desc, _ = FIGURES[0]
    d = Drawing('Orange light: wavelength and vacuum frequency', desc, height)
    left, bottom, w, h = 115, 402, 770, 280
    X = lambda nm: left + (nm-380)/380*w
    Y = lambda freq: bottom - (freq-3)/5*h
    for nm in (400, 500, 600, 700, 760):
        d.line([(X(nm), 116), (X(nm), bottom)], '#e1e9eb')
        d.text(X(nm), 432, str(nm), 'small', 'middle')
    for freq in range(3, 9):
        d.line([(left, Y(freq)), (885, Y(freq))], '#e1e9eb')
        d.text(98, Y(freq)+7, str(freq), 'small', 'end')
    d.line([(left, 116), (left, bottom), (885, bottom)], '#203440')
    d.line([(X(nm), Y(3000/nm)) for nm in range(380, 761, 2)], '#086b72', width=4)
    x, y = X(600), Y(5)
    d.line([(x, bottom), (x, y), (left, y)], '#ad4b1b', dash=True)
    d.parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#ad4b1b"/>')
    d.text(460, 169, '600 nm → 5.00 × 10¹⁴ Hz', 'bold')
    d.text(115, 90, 'Frequency (×10¹⁴ Hz)')
    d.text(500, 474, 'Vacuum wavelength (nm)', anchor='middle')
    d.save('orange-frequency-graph')


def distant_focus():
    d = Drawing('Distant lamp: find the sharp screen image', FIGURES[1][2], 460)
    axis, v, f, c = 228, 800, 548, 296
    d.text(28, 86, 'Nearly parallel light arrives from the distant lamp.', 'small')
    d.line([(70, axis), (910, axis)])
    d.line([(f, 155), (f, 300)], '#a32d78', width=7)
    d.text(420, 135, 'Screen near F', 'bold')
    for y in (175, 281):
        d.ray([(80, y), (v, y)])
        end = (330, axis + (axis-y)/(f-v)*(330-f))
        d.ray([(v, y), (f, axis), end], True)
    d.parts.append('<path d="M780 120Q820 228 780 336" fill="none" stroke="#075d64" stroke-width="6"/>')
    for x, label in ((c, 'C'), (f, 'F'), (v, 'V')):
        d.text(x, axis+32, label, 'bold', 'middle')
    d.dimension(f, v, 355, '18 cm ≈ f')
    d.dimension(c, v, 413, 'R ≈ 36 cm')
    d.save('distant-lamp-focus')


def critical_angle():
    d = Drawing('Water to air: compare the critical angle with 55°', FIGURES[2][2], 500)
    critical = asin(1/1.33)
    for cx, theta, title in ((245, critical, 'At θc ≈ 48.8°'), (715, radians(55), 'Above θc: 55°')):
        d.text(cx, 91, title, 'bold', 'middle')
        d.parts.append(f'<rect x="{cx-210}" y="220" width="420" height="175" fill="#e9f5f6"/>')
        d.line([(cx-210, 220), (cx+210, 220)], '#075d64')
        d.line([(cx, 130), (cx, 390)], dash=True)
        d.text(cx-200, 153, 'Air: n ≈ 1.00', 'small')
        d.text(cx-200, 384, 'Water: n = 1.33', 'small')
        dx, dy = 170*sin(theta), 170*cos(theta)
        d.ray([(cx-dx, 220+dy), (cx, 220)])
        # Arc below the surface, from the downward normal to the incident path.
        d.line([(cx-55*sin(t*theta/30), 220+55*cos(t*theta/30)) for t in range(31)], '#ad4b1b')
        d.text(cx-70, 331, '48.8°' if cx == 245 else '55°', 'small')
        if cx == 245:
            d.ray([(cx, 220), (cx+200, 220)], True)
            d.text(cx+20, 193, '90° to normal', 'small')
        else:
            d.ray([(cx, 220), (cx+dx, 220+dy)], True)
            d.text(cx+46, 331, '55°', 'small')
            d.text(cx, 120, 'No refracted ray in air', 'small', 'middle')
    d.text(28, 450, 'Dashed: normals. Solid arrows: light. The 55° ray stays in water.', 'small')
    d.save('water-critical-angle')


def polarization():
    d = Drawing('Rotate the transmission axis to reduce glare', FIGURES[3][2], 530)
    d.text(28, 83, 'Front views: look along the direction the light travels.', 'small')
    for cx, vertical in ((245, False), (715, True)):
        d.text(cx, 130, 'Horizontal axis' if not vertical else 'Vertical axis', 'bold', 'middle')
        d.parts.append(f'<rect x="{cx-150}" y="160" width="300" height="220" rx="12" fill="#f0f6f6" stroke="#86a9ad"/>')
        if vertical:
            d.line([(cx, 180), (cx, 355)], '#086b72', width=5)
            d.text(cx, 414, 'Horizontal glare suppressed', 'small', 'middle')
        else:
            d.line([(cx-120, 270), (cx+120, 270)], '#086b72', width=9)
            d.text(cx, 414, 'Horizontal glare transmitted', 'small', 'middle')
        # Offset the incoming field symbol to keep the two labelled directions distinct.
        d.line([(cx-70, 220), (cx+70, 220)], '#ad4b1b', arrow='light', width=3)
        d.text(cx, 193, 'Glare electric field ↔', 'small', 'middle')
    d.text(28, 465, 'Orange: incoming field direction. Teal: filter transmission axis.', 'small')
    d.save('glare-polarizer')


def shape_trials():
    d = Drawing('Ray-box trials: converging, diverging, and in contact', FIGURES[4][2], 700)
    for y, label, mode in ((190, 'Convex cross-section: converging', 'converge'),
                           (400, 'Concave cross-section: diverging', 'diverge'),
                           (610, 'Equal and opposite powers, in contact', 'contact')):
        d.text(28, y-95, label, 'bold')
        d.line([(65, y), (900, y)])
        d.lens(480, y, mode == 'diverge', extent=70)
        if mode == 'contact':
            d.lens(495, y, True, extent=70)
        for offset in (-40, 40):
            d.ray([(80, y+offset), (480, y+offset)])
            if mode == 'converge':
                d.ray([(480, y+offset), (720, y), (840, y-offset/2)], True)
            elif mode == 'diverge':
                d.ray([(480, y+offset), (840, y+offset*2.5)], True)
                d.ray([(480, y+offset), (240, y)], True, True)
            else:
                d.ray([(495, y+offset), (870, y+offset)], True)
        if mode != 'contact':
            d.text(720 if mode == 'converge' else 240, y+31, 'F', 'bold', 'middle')
    d.save('lens-shape-trials')


def lens_image(slug, title, focal=120, distance=240, ho=50, lens=480,
               labels=None, screen=True, height=470):
    """Use the same SVG scale for x and y, with signed thin-lens geometry."""
    desc = next(item[2] for item in FIGURES if item[0] == slug)
    d = Drawing(title, desc, height)
    axis = 225
    di = focal*distance/(distance-focal)
    hi = -di/distance*ho
    obj, img = lens-distance, lens+di
    d.line([(40, axis), (920, axis)])
    d.lens(lens, axis)
    for x, label in ((lens-focal, 'F'), (lens+focal, 'F')):
        d.line([(x, axis-5), (x, axis+5)], '#203440')
        d.text(x, axis+29, label, 'bold', 'middle')
    d.line([(obj, axis), (obj, axis-ho)], '#203440', arrow='object', width=4)
    d.line([(img, axis), (img, axis-hi)], '#a32d78', dash=di < 0, arrow='image', width=4)
    if screen:
        d.line([(img+7, axis-90), (img+7, axis-hi+12)], '#637b85', width=4)
        d.text(img, axis-108, 'Screen' if slug != 'life-size-photo' else 'Sensor', 'small', 'middle')
    if di < 0:
        d.text(235, 130, 'Virtual image', 'small', 'middle')
        d.line([(304, 125), (img-8, axis-hi)])
        d.text(600, 145, 'Object inside F', 'small', 'middle')
        d.line([(520, 148), (obj+6, axis-ho)])
    else:
        d.text(obj, axis-ho-24, 'Object' if not labels else 'Object: 4.0 cm', 'small', 'middle')
        d.text(img, axis-hi+30, 'Image: −8.0 cm' if labels else 'Inverted image', 'small', 'middle')
    # Parallel ray through far F, and undeviated central ray.
    d.ray([(obj, axis-ho), (lens, axis-ho)])
    d.ray([(obj, axis-ho), (lens, axis)])
    # Keep diverging rays above distance guides, with their arrowheads in view.
    end = img if di > 0 else min(890, lens+120*distance/ho)
    d.ray([(lens, axis-ho), (end, axis-ho+(end-lens)*ho/focal)], True)
    d.ray([(lens, axis), (end, axis+(end-lens)*ho/distance)], True)
    if di < 0:
        d.ray([(lens, axis-ho), (img, axis-hi)], True, True)
        d.ray([(lens, axis), (img, axis-hi)], True, True)
    d.dimension(obj, lens, 376, labels[0] if labels else ('dₒ = 0.5f' if di < 0 else 'dₒ = 2f'))
    d.dimension(img, lens, 430, labels[1] if labels else ('dᵢ = −f (object side)' if di < 0 else 'dᵢ = 2f'))
    if labels:
        d.text(32, 82, 'Converging lens: f = +20.0 cm. All distances start at the lens.', 'small')
    else:
        d.text(32, 82, 'Ideal thin lens. Solid arrows: light. Dashed: backward extensions.', 'small')
    d.save(slug)


def correction():
    d = Drawing('Nearsighted eye: move the focus back to the retina', FIGURES[8][2], 620)
    for axis, corrected in ((210, False), (480, True)):
        d.text(28, axis-100, 'With a diverging correction' if corrected else 'Without correction', 'bold')
        eye, retina = 490, 700
        d.line([(65, axis), (890, axis)])
        d.lens(eye, axis, extent=80)
        d.line([(retina, axis-90), (retina, axis+90)], '#a32d78', width=4)
        d.text(eye, axis+109, 'Eye (simplified)', 'small', 'middle')
        d.text(retina, axis-103, 'Retina', 'bold', 'middle')
        if corrected:
            d.lens(310, axis, True, extent=85)
            d.text(310, axis+109, 'Diverging lens', 'small', 'middle')
        for offset in (-36, 36):
            if corrected:
                slope = offset/240
                ey = offset+180*slope
                d.ray([(65, axis+offset), (310, axis+offset)])
                d.ray([(310, axis+offset), (eye, axis+ey)], True)
                d.ray([(eye, axis+ey), (retina, axis)], True)
            else:
                d.ray([(65, axis+offset), (eye, axis+offset)])
                d.ray([(eye, axis+offset), (630, axis), (retina, axis-offset/2)], True)
        d.text(800, axis+55, 'On retina' if corrected else 'Too far forward', 'small', 'middle')
        if not corrected:
            d.line([(775, axis+25), (638, axis+5)])
    d.save('myopia-correction')


def build_example_figures():
    frequency_graph()
    distant_focus()
    critical_angle()
    polarization()
    shape_trials()
    lens_image('lens-screen-example', 'Screen position and image height', focal=160,
               distance=240, ho=32, lens=360, labels=('dₒ = 30.0 cm', 'dᵢ = +60.0 cm'), height=480)
    lens_image('lens-at-two-f', 'Predict and test: object at 2f')
    lens_image('lens-inside-focus', 'Predict and test: object inside f', distance=60, screen=False)
    correction()
    lens_image('life-size-photo', 'A life-size photograph: equal distances, equal heights')
    print(f'Built {len(FIGURES)} optics example SVGs.')


if __name__ == '__main__':
    build_example_figures()
