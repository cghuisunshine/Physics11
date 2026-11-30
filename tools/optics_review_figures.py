"""Equation-led, offline SVG figures for the Grade 11 optics review.

Coordinates and curves use the stated ideal models; ray drawings use a
schematic thin lens or paraxial mirror. No browser or plotting dependency.
"""
from html import escape
import base64
from math import asin, cos, degrees, radians, sin


def text(x, y, label, cls='', anchor='start'):
    return f'<text x="{x:g}" y="{y:g}" class="{cls}" text-anchor="{anchor}">{escape(label)}</text>'


def line(points, cls='axis', arrow=False):
    points = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
    marker = ' marker-end="url(#arrow)"' if arrow else ''
    return f'<polyline points="{points}" class="{cls}"{marker}/>'


def dot(x, y):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="#8b345b"/>'


def plot(x, y, w, h, xmax, ymin, ymax, xlabel, ylabel, xticks, yticks):
    def point(a, b):
        return x + a / xmax * w, y + (ymax - b) / (ymax - ymin) * h
    parts = [text(x, y - 12, ylabel, 'small')]
    for a in xticks:
        px, py = point(a, ymin)
        parts += [line([(px, y), (px, y+h)], 'grid'), text(px, py+19, str(a), 'small', 'middle')]
    for b in yticks:
        px, py = point(0, b)
        parts += [line([(x, py), (x+w, py)], 'grid'), text(px-8, py+4, str(b), 'small', 'end')]
    parts += [line([(x, y), (x, y+h), (x+w, y+h)]), text(x+w/2, y+h+40, xlabel, 'small', 'middle')]
    if ymin < 0 < ymax:
        parts.append(line([point(0, 0), point(xmax, 0)]))
    return parts, point


def wave_reflection():
    p, xy = plot(52, 49, 255, 142, 800, 0, 10, 'Vacuum wavelength λ (nm)',
                 'Frequency f (10¹⁴ Hz)', [0, 200, 400, 600, 800], [0, 5, 10])
    p += [line([xy(a, 3000/a) for a in range(300, 801, 2)], 'curve'),
          dot(*xy(400, 7.5)), dot(*xy(800, 3.75)),
          text(158, 74, 'f = c/λ', 'bold'), text(157, 113, 'Double λ → halve f', 'small')]
    p += [text(393, 30, 'Reflection: θᵢ = θᵣ', 'bold'),
          line([(372, 191), (672, 191)], 'surface'),
          line([(522, 49), (522, 204)], 'dash'),
          text(531, 57, 'Normal', 'small'),
          line([(431, 82), (522, 191)], 'ray', True),
          line([(522, 191), (613, 82)], 'ray', True),
          '<path d="M492 155 A47 47 0 0 1 552 155" class="angle"/>',
          text(495, 133, 'θᵢ', 'small', 'middle'), text(550, 133, 'θᵣ', 'small', 'middle'),
          text(522, 235, 'Angles start at the normal.', 'small', 'middle')]
    return p


def curved_mirror():
    # F is 100 drawing units from V; parallel rays cross there.
    v, axis = 585, 118
    return [text(24, 28, 'Concave mirror: parallel rays reflect through F', 'bold'),
            line([(80, axis), (660, axis)]),
            f'<path d="M575 40 Q595 118 575 195" class="surface"/>',
            line([(160, 73), (585, 73), (359, 175)], 'ray', True),
            line([(160, 163), (585, 163), (359, 61)], 'ray', True),
            dot(v-100, axis), dot(v-200, axis),
            text(385, 140, 'C', 'small', 'middle'), text(485, 140, 'F', 'small', 'middle'),
            text(600, 140, 'V', 'small'),
            line([(385, 205), (585, 205)], 'measure'), text(485, 226, 'Radius R', 'small', 'middle'),
            line([(485, 158), (585, 158)], 'measure'), text(535, 180, 'f ≈ R/2', 'small', 'middle'),
            text(24, 252, 'V: vertex   F: focus   C: centre of curvature; rays close to the axis.', 'small')]


def image_graphs():
    p = []
    for x, ylabel, ymin, ymax, fn, ticks in (
        (53, 'Image distance dᵢ (cm)', -40, 60, lambda a: 10*a/(a-10), [-40, 0, 20, 40, 60]),
        (404, 'Magnification m (no units)', -4, 4, lambda a: -10/(a-10), [-4, -2, 0, 2, 4]),
    ):
        a, xy = plot(x, 57, 257, 140, 40, ymin, ymax, 'Object distance dₒ (cm)',
                     ylabel, [0, 10, 20, 30, 40], ticks)
        p += a
        p.append(line([xy(10, ymin), xy(10, ymax)], 'dash'))
        # Split at the focal distance and trim out-of-frame points.
        for lo, hi in ((.1, 9.99), (10.01, 40)):
            pts = [xy(a, fn(a)) for a in (lo+(hi-lo)*i/700 for i in range(701)) if ymin <= fn(a) <= ymax]
            p.append(line(pts, 'curve'))
        p += [dot(*xy(30, fn(30)))]
    p += [text(20, 24, 'Fixed focal length: f = +10 cm; real objects (dₒ > 0)', 'bold'),
          text(168, 88, 'dᵢ > 0: real', 'small'), text(165, 180, 'dᵢ < 0: virtual', 'small'),
          text(532, 88, 'm > 0: upright', 'small'), text(521, 177, 'm < 0: inverted', 'small'),
          text(350, 262, 'Dashed line: dₒ = f; no finite image. Dots: dₒ = 30 cm → dᵢ = 15 cm, m = −0.50.', 'small', 'middle')]
    return p


def refraction():
    p = [text(24, 28, 'Air → glass: n₁ sin θ₁ = n₂ sin θ₂', 'bold'),
         '<rect x="24" y="121" width="300" height="111" fill="#eef5f4"/>',
         line([(24, 121), (324, 121)]), line([(174, 50), (174, 226)], 'dash'),
         line([(174-85*sin(radians(40)), 121-85*cos(radians(40))), (174, 121)], 'ray', True),
         line([(174, 121), (174+95*sin(asin(sin(radians(40))/1.5)), 121+95*cos(asin(sin(radians(40))/1.5)))], 'ray', True),
         text(196, 69, 'Normal', 'small'), text(35, 104, 'Air: n₁ ≈ 1.00', 'small'),
         text(35, 217, 'Glass: n₂ = 1.50', 'small'), text(137, 77, '40°', 'small'),
         text(190, 177, '25.4°', 'small')]
    a, xy = plot(403, 64, 246, 127, .6, 0, 1, 'sin θ(glass) (no units)',
                 'sin θ(air) (no units)', [0, .2, .4, .6], [0, .5, 1])
    p += a + [line([xy(0, 0), xy(.6, .9)], 'curve'), dot(*xy(.4, .6)),
              line([xy(.2, .3), xy(.4, .3), xy(.4, .6)], 'measure'),
              text(490, 91, 'Slope = 1.50', 'small'), text(350, 262, 'Sine axes give a straight line; plotting angles themselves does not.', 'small', 'middle')]
    return p


def critical_angle():
    critical = degrees(asin(1/1.5))
    p, xy = plot(55, 52, 378, 145, 70, 0, 90, 'Incidence θ₁ inside glass (°)',
                 'Refraction θ₂ in air (°)', [0, 20, 40, 60], [0, 30, 60, 90])
    p += ['<rect x="'+str(xy(critical, 90)[0])+'" y="52" width="'+str((70-critical)/70*378)+'" height="145" fill="#fcf2eb"/>',
          line([xy(a, degrees(asin(min(1, 1.5*sin(radians(a)))))) for a in (critical*i/300 for i in range(301))], 'curve'),
          line([xy(critical, 0), xy(critical, 90)], 'dash'), dot(*xy(critical, 90)),
          text(286, 89, 'Total internal', 'small'), text(286, 107, 'reflection', 'small'),
          text(476, 62, 'Glass n₁ = 1.50', 'bold'), text(476, 86, 'Air n₂ = 1.00', 'small'),
          text(476, 124, 'At θc, θ₂ = 90°', 'bold'), text(476, 150, 'sin θc = n₂/n₁', 'small'),
          text(476, 176, 'θc ≈ 41.8°', 'small'),
          text(350, 261, 'Beyond θc there is no refracted ray; the curve stops at the boundary.', 'small', 'middle')]
    return p


def lens_panel(offset, focal, title):
    # Local x: real object at -90; lens at 0; f=+60 or -60.
    ox, oy, scale, h = offset+140, 128, 1, 28
    do = 90
    di = focal*do/(do-focal)
    hi = -di/do*h
    def pt(x, y):
        return ox+x*scale, oy-y*scale
    p = [text(offset+14, 28, title, 'bold'), line([pt(-115, 0), pt(195, 0)]),
         line([pt(0, -68), pt(0, 68)], 'surface'),
         line([pt(-do, 0), pt(-do, h)], 'object', True),
         line([pt(di, 0), pt(di, hi)], 'image dash' if di < 0 else 'image', True),
         line([pt(-do, h), pt(0, h)], 'ray', True)]
    # Parallel incident ray exits toward far F (converging), or away from near F (diverging).
    end = 194 if focal > 0 else 105
    p += [line([pt(0, h), pt(end, h-end*h/focal)], 'ray', True),
          line([pt(-do, h), pt(end, -end*h/do)], 'ray', True)]
    if di < 0:
        p += [line([pt(0, h), pt(di, hi)], 'ray dash'),
              line([pt(0, 0), pt(di, hi)], 'ray dash')]
    for f in (-abs(focal), abs(focal)):
        p += [dot(*pt(f, 0)), text(ox+f, oy+19, 'F', 'small', 'middle')]
    p += [text(ox-do, oy+38, 'Object', 'small', 'middle'),
          text(offset+14, 222, 'dᵢ > 0, m < 0: real, inverted' if di > 0 else 'dᵢ < 0, m > 0: virtual, upright', 'small')]
    if di > 0:
        p.append(text(ox+di, oy-hi+21, 'Image', 'small', 'middle'))
    else:
        p += [text(offset+220, 185, 'Virtual image', 'small', 'middle'),
              line([(offset+183, 176), pt(di+5, hi/2)], 'measure')]
    return p


def lenses():
    return lens_panel(0, 60, 'Converging lens: f > 0') + lens_panel(350, -60, 'Diverging lens: f < 0')


def camera():
    p, xy = plot(56, 52, 339, 143, 5, 50, 56, 'Object distance dₒ (m)',
                 'Lens-to-sensor distance dᵢ (mm)', [0, 1, 2, 3, 4, 5], [50, 52, 54, 56])
    p += [line([xy(a/100, 50*(a*10)/(a*10-50)) for a in range(47, 501)], 'curve'),
          line([xy(0, 50), xy(5, 50)], 'dash'),
          text(204, 91, 'Nearer object', 'small'), text(204, 110, '→ sensor farther out', 'small'),
          text(441, 61, 'Camera: f = 50 mm', 'bold'), text(441, 99, 'Very distant object:', 'small'),
          text(441, 123, 'dᵢ approaches f.', 'small'), text(441, 161, 'Keep distance units', 'small'),
          text(441, 185, 'consistent in 1/f = 1/dₒ + 1/dᵢ.', 'small')]
    return p


# Each marker is placed deliberately in the editable Markdown, beside its equation.
FIGURES = {
    'WAVE_REFLECTION': (wave_reflection, 264, 'Wavelength, frequency, and reflection angles',
        'At fixed vacuum speed c, f = c/λ is an inverse relationship. Reflection angles are measured from the dashed normal, not from the surface.'),
    'CURVED_MIRROR': (curved_mirror, 272, 'Concave mirror focal length and radius',
        'For a spherical mirror with rays near the axis, f ≈ R/2. The schematic face reflects parallel rays through F, halfway from V to C.'),
    'IMAGE_GRAPHS': (image_graphs, 280, 'Image distance and magnification versus object distance',
        'Read both graphs at the same object distance. For this concave mirror, dᵢ = fdₒ/(dₒ − f) and m = −dᵢ/dₒ. |m| < 1 means reduced. A thin converging lens has the same curves, with real images on its far side.'),
    'REFRACTION': (refraction, 280, 'Snell law ray diagram and sine graph',
        'Higher n means lower v because v = c/n. Frequency stays fixed, so λ = v/f also decreases. The sine graph has slope n(glass)/n(air) = rise/run = 0.30/0.20 = 1.50.'),
    'CRITICAL_ANGLE': (critical_angle, 280, 'Refracted angle reaches ninety degrees at the critical angle',
        'From glass to air, θ₂ reaches 90° at θc. Substituting sin 90° = 1 into Snell’s law gives sin θc = n₂/n₁. Total internal reflection needs n₁ > n₂ and θ₁ > θc.'),
    'LENSES': (lenses, 242, 'Converging and diverging lens ray constructions',
        'Ideal thin-lens diagrams: solid rays carry light left to right; dashed backward extensions locate a virtual image. Heights are measured from the principal axis: hₒ > 0, and an inverted image has hᵢ < 0, so m = hᵢ/hₒ < 0.'),
    'CAMERA': (camera, 247, 'Camera focusing distance graph',
        'With fixed f, moving the object nearer increases the required sensor distance. The dashed line is the distant-object setting dᵢ ≈ f. The curve continues beyond the displayed range; only real-image positions with dₒ > f are shown.'),
}

STYLE = '''
.equation-figure{margin:12px 0 18px;break-inside:avoid}
.equation-figure svg{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:5px;background:white}
.equation-figure figcaption{font-size:13px;line-height:1.4;color:var(--muted);margin-top:7px}
.equation-figure:focus-visible{outline:3px solid #236eab;outline-offset:3px}
@media screen and (max-width:600px){
 .equation-figure{overflow-x:auto}
 .equation-figure svg{min-width:640px}
 .equation-figure::before{content:'Swipe or use arrow keys to view the full diagram →';display:block;font-size:12px;color:var(--muted);margin-bottom:5px}
}
@media print{
 body{font-size:10pt;line-height:1.28}
 section{min-height:254mm;padding-top:1mm}
 h2{font-size:19pt;margin-bottom:3mm}h3{margin-top:3mm}
 p{margin:1.5mm 0 2mm}li{margin:1.2mm 0}ul{margin-bottom:2mm}
 pre{font-size:9.5pt;line-height:1.35;margin:2mm 0;padding:2mm 3mm}
 .question{padding-bottom:2mm;margin-bottom:2mm}
 .equation-figure{margin:2mm 0 3mm}
 .equation-figure svg{max-height:64mm}
 .equation-figure figcaption{font-size:9pt;line-height:1.25;margin-top:1.5mm}
}
'''


def embed_review_figures(page):
    """Expand source markers into self-contained accessible SVGs."""
    for marker, (draw, height, title, caption) in FIGURES.items():
        prefix = marker.lower().replace('_', '-')
        source = f'<p>OPTICS_REVIEW_{marker}</p>'
        if page.count(source) != 1:
            raise ValueError(f'Expected one source marker: {source}')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 {height}" '
               f'role="img" aria-labelledby="{prefix}-title {prefix}-desc">'
               f'<title id="{prefix}-title">{escape(title)}</title>'
               f'<desc id="{prefix}-desc">{escape(caption)}</desc>'
               '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" '
               'markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
               '<path d="M0 0 10 5 0 10Z" fill="context-stroke"/></marker></defs>'
               '<style>text{font:15px Arial,sans-serif;fill:#20332f}.small{font-size:13px}'
               '.bold{font-weight:bold}.axis,.grid,.dash,.surface,.ray,.curve,.measure,.object,.image,.angle{fill:none;stroke:#63766e;stroke-width:1.3}'
               '.grid{stroke:#e0e7e3}.dash{stroke-dasharray:5 4}.surface{stroke:#24695b;stroke-width:4}'
               '.ray,.curve{stroke:#24695b;stroke-width:2.4}.measure{stroke:#8b345b;stroke-dasharray:3 3}'
               '.object{stroke:#20332f;stroke-width:3}.image{stroke:#8b345b;stroke-width:3}'
               '.angle{stroke:#8b345b}</style>' + ''.join(draw()) + '</svg>')
        # Keep marker IDs unique even if an image is later used inline.
        svg = svg.replace('id="arrow"', f'id="{prefix}-arrow"').replace('url(#arrow)', f'url(#{prefix}-arrow)')
        # An image document isolates the SVG stylesheet from the page and other figures.
        data = base64.b64encode(svg.encode()).decode()
        figure = (f'<figure class="equation-figure" tabindex="0" role="group" aria-label="{escape(title, quote=True)}"><img src="data:image/svg+xml;base64,{data}" '
                  f'width="700" height="{height}" alt="{escape(title + ". " + caption, quote=True)}">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(source, figure)
    page = page.replace('</style>', STYLE.replace('.equation-figure svg', '.equation-figure img') + '</style>', 1)
    return page
