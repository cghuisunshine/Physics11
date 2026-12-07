#!/usr/bin/env python3
"""Build the Chapter 7 optics study notes and Quick Review."""
import base64
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory

from bc_study_pages import ROOT, Chapter, build_study_pages, render_outline
from optics_mirror_position_figures import CASES, build_mirror_position_figures
from optics_focus_figures import build_focus_figures
from optics_distance_graph import build_distance_graph
from mirror_derivation_figures import build_derivation_figures
from optics_refraction_figures import build_refraction_figures
from optics_depth_figures import build_depth_figures
from optics_dispersion_figures import build_dispersion_figures
from optics_plane_image_figures import build_plane_image_figures
from build_optical_devices_comparison import build_optical_devices_comparison
from optics_example_figures import FIGURES as EXAMPLE_FIGURES, build_example_figures


def embed_example_figures():
    """Place each new visual beside its question or inside its worked answer."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for slug, height, alt, caption in EXAMPLE_FIGURES:
        marker = f'<p>{slug.upper().replace("-", "_")}_FIGURE</p>'
        assert page.count(marker) == 1, marker
        data = base64.b64encode((ROOT / 'assets/optics-notes' / f'{slug}.svg').read_bytes()).decode()
        figure = (f'<figure class="diagram example-visual {slug}" tabindex="0" '
                  f'aria-label="{escape(slug.replace("-", " "), quote=True)} diagram; scroll horizontally on narrow screens">'
                  f'<img src="data:image/svg+xml;base64,{data}" width="960" height="{height}" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>AI-authored model illustration · {escape(caption)} '
                  f'On narrow screens, scroll horizontally to read the labels.</figcaption></figure>')
        page = page.replace(marker, figure)
    page = page.replace('</style>', '''
:is(.example-visual,.prism-dispersion-rays,.rainbow-ray-view){overflow-x:auto}
:is(.example-visual,.prism-dispersion-rays,.rainbow-ray-view) img{min-width:600px;max-width:960px}
:is(.example-visual,.prism-dispersion-rays,.rainbow-ray-view):focus-visible{outline:3px solid var(--accent);outline-offset:3px}
@media print{
  :is(.example-visual,.prism-dispersion-rays,.rainbow-ray-view){overflow:visible}
  :is(.example-visual,.prism-dispersion-rays,.rainbow-ray-view) img{min-width:0;max-width:100%}
}
</style>''', 1)
    path.write_text(page)


def link_device_comparison():
    """Keep the full comparison and optional system applications on their own page."""
    destination = ROOT / 'optical-devices-comparison.html'
    assert destination.is_file()
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    label = 'Four optical devices: properties and applications'
    marker = f'[{label}]({destination.name})'
    assert page.count(marker) == 1
    path.write_text(page.replace(marker, f'<a href="{destination.name}">{label}</a>'))


def embed_plane_image_figures():
    """Show Investigation 7-1A's setup and keep its ray explanation in the answer."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for marker, filename, height, alt, caption in (
        ('PLANE_IMAGE_QUESTION_FIGURE', 'plane-image-question.svg', 460,
         'Top-view setup: a lit object is 20.0 cm in front of a clear sheet. '
         'An identical unlit marker can move behind it. Its distance is unknown. '
         'View from the lit-object side and predict the marker position.',
         'Question setup · Measure distances perpendicular to the sheet. '
         'The marker position shown is only a trial; the setup is schematic.'),
        ('PLANE_IMAGE_ANSWER_FIGURE', 'plane-image-answer.svg', 650,
         'Thin-sheet top view: lit point O is 20.0 cm in front of the reflecting '
         'plane. Two solid reflected rays go toward different viewing positions; '
         'their dashed backward extensions meet at I, 20.0 cm behind. '
         'The real unlit marker is placed at I, overlapping the virtual image.',
         'Answer · Equal perpendicular distances put the marker 20.0 cm behind. '
         'Solid arrows show actual light; dashed lines locate the virtual image. '
         'Light from the marker transmitted through the sheet is omitted.'),
        ('PLANE_IMAGE_DOUBLE_REFLECTION_FIGURE', 'plane-image-double-reflection.svg', 490,
         'Enlarged clear-sheet cross-section: one part of the incoming light reflects '
         'at the front surface; another enters the sheet, reflects at the back, '
         'and exits toward the observer on a displaced path. '
         'Thickness is exaggerated and ray paths are schematic.',
         'Faint second image · Two reflecting surfaces give different returning '
         'light paths. Sheet thickness is exaggerated; no numerical separation is implied.'),
    ):
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        data = base64.b64encode((ROOT / 'assets/optics-notes' / filename).read_bytes()).decode()
        figure = (f'<figure class="diagram {filename.removesuffix(".svg")}">'
                  f'<img src="data:image/svg+xml;base64,{data}" width="1000" height="{height}" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(token, figure)
    path.write_text(page)


def embed_dispersion_figures():
    """Connect Topic 10's colour explanations to visible, offline figures."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for marker, filename, width, height, alt, caption in (
        ('PRISM_DISPERSION_FIGURE', 'prism-dispersion-rays.svg', 960, 560,
         'White light enters a triangular glass prism. An inset exaggerates the '
         'small separation between the red and violet rays as they enter at the same '
         'point. Violet bends slightly more toward the normal. At the second face '
         'the rays refract again and spread farther apart, with violet deflected '
         'more toward the base. The main diagram uses illustrative refractive '
         'indices of 1.51 for red and 1.53 for violet.',
         'Prism dispersion · Red and violet begin to separate at the first surface. '
         'The inset exaggerates the small difference in direction. The second '
         'surface spreads the colours farther apart.'),
        ('RAINBOW_PATHS_FIGURE', 'rainbow-reflection-paths.svg', 1000, 628,
         'In both raindrops, red and violet enter together in white sunlight, then '
         'take slightly different paths and exit in different directions. Both '
         'colours reflect once inside the primary drop and twice inside the '
         'secondary drop. The primary bow has red on the outside and violet on '
         'the inside. The secondary bow has violet on the outside and red on the inside.',
         'Follow the red and violet rays through each drop. Both colours refract '
         'on entry and again on exit. The primary paths reflect once inside the '
         'drop and the secondary paths reflect twice.'),
        ('WAVELENGTH_MEDIUM_GRAPH', 'wavelength-in-media.svg', 960, 520,
         'Two red bars compare the wavelength of the same red laser beam: '
         '650 nm in air and approximately 489 nm in water of index 1.33. '
         'Both have the same frequency, approximately 4.62 times 10 to the '
         '14 hertz. Wavelength changes with medium; the single-colour beam stays red.',
         'Same red beam in two media · The water wavelength is shorter by a '
         'factor of 1.33. Both bars represent the same frequency; 489 nm here '
         'is a wavelength in water, not in air.'),
    ):
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        data = base64.b64encode((ROOT / 'assets/optics-notes' / filename).read_bytes()).decode()
        scroll = (' tabindex="0" aria-label="Prism dispersion diagram. Scroll horizontally on narrow screens."'
                  if marker == 'PRISM_DISPERSION_FIGURE' else '')
        image = (f'<img src="data:image/svg+xml;base64,{data}" width="{width}" height="{height}" '
                 f'alt="{escape(alt, quote=True)}" loading="lazy">')
        if marker == 'RAINBOW_PATHS_FIGURE':
            image = ('<div class="rainbow-ray-view" tabindex="0" role="group" '
                     'aria-label="Raindrop ray diagram. Scroll horizontally on narrow screens.">'
                     f'{image}</div>')
        figure = (f'<figure class="diagram {filename.removesuffix(".svg")}"{scroll}>'
                  f'{image}<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(token, figure)
    path.write_text(page)


def embed_depth_figures():
    """Show Topic 8's ray paths and the original investigation's sine graph."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for marker, filename, width, height, alt, caption in (
        ('APPARENT_DEPTH_FIGURE', 'apparent-depth-rays.svg', 960, 570,
         'Two nearby rays leave an actual submerged point in water of index 1.33. '
         'They bend away from the normal into air and travel toward the observer. '
         'Dashed straight backward extensions of the emerging rays meet at a '
         'shallower virtual image; the real object remains deeper. The apparent '
         'position is for this viewing direction.',
         'Apparent depth · Solid paths carry light from the actual object. '
         'Dashed backward extensions locate the virtual image seen by the observer. '
         'Positions are illustrative; partial reflection is omitted.'),
        ('PARALLEL_BLOCK_FIGURE', 'parallel-block-rays.svg', 960, 570,
         'A ray enters a parallel-sided glass block from air at 45.0 degrees '
         'to the normal. In glass of index 1.50 its angle is about 28.1 degrees. '
         'On returning to air it exits at 45.0 degrees, parallel to the original '
         'direction. A dashed continuation of the incoming line shows the '
         'perpendicular sideways displacement.',
         'Parallel-sided block · Two bends restore the direction when both '
         'outside media are the same. The emerging ray is shifted from the '
         'dashed reference line. All labelled angles are measured from the normals; '
         'values are illustrative.'),
        ('REFRACTIVE_INDEX_GRAPH', 'refractive-index-graph.svg', 960, 620,
         'Straight-line model graph with sin of the material angle horizontally '
         'and sin of the air angle vertically. Both coordinates are unitless. '
         'The line passes through the origin and the supplied point (0.200, 0.300). '
         'A slope triangle has run 0.200 and rise 0.300. The slope is the material '
         'index divided by the air index. This is not a measured data set.',
         'Investigation graph · The labelled coordinates are sine values. '
         'Use the rise and run to calculate the slope. The ideal line illustrates '
         'the supplied point; experimental work should use several measured points.'),
    ):
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        data = base64.b64encode((ROOT / 'assets/optics-notes' / filename).read_bytes()).decode()
        figure = (f'<figure class="diagram {filename.removesuffix(".svg")}">'
                  f'<img src="data:image/svg+xml;base64,{data}" width="{width}" height="{height}" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(token, figure)
    path.write_text(page)


def embed_refraction_figures():
    """Keep angle definitions and the Snell-law graph visible in Topic 7."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for marker, filename, width, height, alt, caption in (
        ('REFRACTION_DIRECTIONS_FIGURE', 'refraction-directions.svg', 1000, 570,
         'Two ray diagrams at an air-glass boundary. Both show dashed normals '
         'perpendicular to the surface. Air to glass: n rises from 1.00 to 1.50, '
         'speed decreases and the angle to the normal changes from 35.0 to '
         '22.5 degrees. Glass to air: n decreases and the angles reverse, '
         '22.5 to 35.0 degrees. Every angle is measured from the normal.',
         'Refraction in either direction · Medium 1 is where the ray starts. '
         'Measure both angles from the dashed normal. The same Snell’s law '
         'applies when the path is reversed; frequency stays unchanged.'),
        ('SNELL_ANGLE_GRAPH', 'snell-angle-graph.svg', 960, 620,
         'A model graph for air of index 1.00 into glass of index 1.50. Incident '
         'angle is horizontal and refracted angle vertical, both in degrees '
         'from the normal. The Snell-law curve lies below the dashed equal-angle '
         'line. The marked point is incident angle 35.0 degrees and refracted '
         'angle approximately 22.5 degrees. Both angles are zero at normal incidence.',
         'Air-to-glass angle graph · The point (35.0°, 22.5°) matches the example. '
         'The dashed line is a comparison for equal angles, not a light ray. '
         'These are calculated values for the stated refractive indices.'),
    ):
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        data = base64.b64encode((ROOT / 'assets/optics-notes' / filename).read_bytes()).decode()
        figure = (f'<figure class="diagram {filename.removesuffix(".svg")}">'
                  f'<img src="data:image/svg+xml;base64,{data}" width="{width}" height="{height}" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(token, figure)
    path.write_text(page)


def build_mirror_derivation():
    """Keep the extended proof on a standalone optional page with return links."""
    build_derivation_figures()
    template = (ROOT / 'tools/mirror-equation-derivation-template.html').read_text()
    with TemporaryDirectory(prefix='mirror-proof-') as directory:
        page = render_outline('mirror-equation-derivation.md', template, Path(directory))
    for name, alt, caption in (
        ('reflection-focus',
         'A ray parallel to the axis strikes a concave spherical mirror at P. '
         'The dashed radius PC is the normal. Incoming and reflected rays make '
         'equal angles theta with PC. The reflected ray makes twice theta with '
         'the axis and crosses it close to F, about halfway from V to C.',
         'Why the ray heads toward F · PC is normal to the mirror. Equal angles '
         'about PC send the reflected ray toward the axis. Near the axis, '
         'different parallel rays meet approximately at F, with f ≈ R/2.'),
        ('concave',
         'Concave mirror with positive f and image distance. A parallel orange ray '
         'reflects at P through F. A teal ray reflects at V. The reflected rays '
         'cross at an inverted real image tip I in front, so image height is negative.',
         'Concave example · Solid reflected rays cross at I. Both dᵢ and f are '
         'positive; hᵢ is negative. O and I are object and image tips.'),
        ('convex',
         'Convex mirror with negative f and image distance. A parallel orange ray '
         'reflects at P as if from F behind the mirror. A teal ray reflects at V. '
         'Dashed backward extensions cross at an upright virtual image I, '
         'so image height is positive.',
         'Convex example · Dashed backward extensions cross at I. Both dᵢ and f '
         'are negative; hᵢ is positive. Actual light remains in front.'),
    ):
        marker = f'<p>{name.upper().replace("-", "_")}_DERIVATION_FIGURE</p>'
        assert page.count(marker) == 1
        data = base64.b64encode((ROOT / f'assets/optics-notes/mirror-derivation-{name}.svg').read_bytes()).decode()
        figure = (f'<figure><img src="data:image/svg+xml;base64,{data}" '
                  f'width="960" height="{470 if name == "reflection-focus" else 490}" alt="{escape(alt, quote=True)}">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(marker, figure)
    assert '{{' not in page and '_DERIVATION_FIGURE' not in page
    (ROOT / 'mirror-equation-derivation.html').write_text(page)
    print('Built optional two-ray mirror-equation derivation.')


def link_mirror_derivation():
    """The outline renderer leaves Markdown links literal; resolve this notes link."""
    destination = ROOT / 'mirror-equation-derivation.html'
    assert destination.is_file()
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    label = 'Why does one mirror equation work for both shapes?'
    marker = f'[{label}]({destination.name})'
    assert page.count(marker) == 1
    path.write_text(page.replace(marker, f'<a href="{destination.name}">{label}</a>'))


def embed_distance_graph():
    """Show the equation's positive and negative image distances in the main lesson."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    marker = '<p>MIRROR_DISTANCE_GRAPH</p>'
    assert page.count(marker) == 1
    data = base64.b64encode((ROOT / 'assets/optics-notes/mirror-distance-graph.svg').read_bytes()).decode()
    alt = ('Graph of image distance versus real object distance in cm. Both mirrors '
           'use image distance = focal length times object distance divided by '
           '(object distance minus focal length). Solid teal: concave, f = +20.0 cm; '
           'dashed magenta: convex, f = −20.0 cm. At object distance 100 cm, the '
           'concave image is +25.0 cm and the convex image is −16.7 cm. The concave '
           'image at object distance 10.0 cm is −20.0 cm. Only the concave curve '
           'has no finite value at object distance +20.0 cm. The convex image '
           'distance stays negative for every positive object distance.')
    caption = ('One equation, both mirrors · Use positive f for concave and negative f '
               'for convex. At the same object distance of 100 cm, the image is '
               '+25.0 cm for concave and −16.7 cm for convex. Positive image distance '
               'means real and in front; negative means virtual and behind. '
               'The grey vertical line is a position marker, not a curve.')
    figure = (f'<figure class="diagram mirror-distance-graph">'
              f'<img src="data:image/svg+xml;base64,{data}" width="960" height="720" '
              f'alt="{escape(alt, quote=True)}" loading="lazy">'
              f'<figcaption>{escape(caption)}</figcaption></figure>')
    path.write_text(page.replace(marker, figure))


def embed_mirror_equation_solution():
    """Connect the numerical result to an always-visible ray diagram."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    marker = '<p>MIRROR_EQUATION_SOLUTION_FIGURE</p>'
    assert page.count(marker) == 1
    svg = ROOT / 'assets/optics-notes/mirror-equation-solution.svg'
    data = base64.b64encode(svg.read_bytes()).decode()
    alt = ('A concave mirror with its upright object 100 cm in front of V. '
           'The real image is 25.0 cm in front, between F at 20.0 cm and C at 40.0 cm. '
           'Two reflected rays cross at the inverted image tip. The image arrow '
           'is one quarter as tall as the object, matching magnification −0.250. '
           'Both distance guides start at V.')
    caption = ('Worked-example diagram · Positive image distance puts this real image '
               'in front of the mirror. Negative magnification makes it inverted; '
               '|m| = 0.250 makes it one quarter as tall. The arrow heights are illustrative.')
    figure = (f'<figure class="diagram mirror-equation-solution">'
              f'<img src="data:image/svg+xml;base64,{data}" width="960" height="510" '
              f'alt="{escape(alt, quote=True)}" loading="lazy">'
              f'<figcaption>{escape(caption)}</figcaption></figure>')
    path.write_text(page.replace(marker, figure))


def embed_focus_figures():
    """Keep the focus comparison beside the corresponding explanation, offline."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    for name, alt, caption in (
        ('concave',
         'Light arrives from the left. A concave mirror reflects parallel rays back '
         'to a real focus F in front of the mirror. The axis order is C, F, V. '
         'VF is about half VC; C is the sphere centre, not the focus.',
         'Concave mirror · Follow the solid arrows to the real focus F. '
         'Both C and F are in front of the mirror.'),
        ('convex',
         'Light arrives from the left. A convex mirror reflects parallel rays back '
         'to the left, spreading apart. Dashed backward extensions meet at a virtual '
         'focus F behind the mirror. The axis order is V, F, C; VF is about half VC.',
         'Convex mirror · Solid arrows stay in front. Only dashed backward extensions '
         'meet at F behind the mirror; light does not follow those dashed lines.'),
    ):
        marker = f'<p>{name.upper()}_FOCUS_FIGURE</p>'
        assert page.count(marker) == 1
        data = base64.b64encode((ROOT / f'assets/optics-notes/{name}-focus.svg').read_bytes()).decode()
        figure = (f'<figure class="diagram {name}-focus">'
                  f'<img src="data:image/svg+xml;base64,{data}" width="960" height="490" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        page = page.replace(marker, figure)
    path.write_text(page)


def embed_mirror_height_solution():
    """Keep the explanatory ray diagram inside the example's hidden answer."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()
    marker = '<p>MINIMUM_MIRROR_HEIGHT_SOLUTION_FIGURE</p>'
    assert page.count(marker) == 1
    svg = ROOT / 'assets/optics-notes/minimum-mirror-height-solution.svg'
    data = base64.b64encode(svg.read_bytes()).decode()
    alt = ('Light from the head top A reflects at the upper edge U into the eye E; '
           'light from the feet B reflects at the lower edge L into E. Dashed '
           'backward extensions reach virtual image points equally far behind '
           'the mirror. The equal horizontal distances make U and L vertical '
           'midpoints, so their separation is half the student height: 0.880 m.')
    caption = ('Side-view construction · U is halfway in height between eye and head top; '
               'L is halfway between eye and feet. A shorter mirror would cut off '
               'one of these limiting rays. The eye height shown is illustrative.')
    figure = (f'<figure class="diagram mirror-height-solution">'
              f'<img src="data:image/svg+xml;base64,{data}" width="1000" height="810" '
              f'alt="{escape(alt, quote=True)}" loading="lazy">'
              f'<figcaption>{escape(caption)}</figcaption></figure>')
    path.write_text(page.replace(marker, figure))


def embed_mirror_position_figures():
    """Show prediction setups first and keep the ray constructions in the answer."""
    path = ROOT / 'optics-notes.html'
    page = path.read_text()

    def figure(slug, width, height, alt, caption):
        svg = ROOT / f'assets/optics-notes/mirror-image-positions-{slug}.svg'
        data = base64.b64encode(svg.read_bytes()).decode()
        return (f'<figure class="diagram mirror-positions-{slug}">'
                f'<img src="data:image/svg+xml;base64,{data}" width="{width}" height="{height}" '
                f'alt="{escape(alt, quote=True)}" loading="lazy">'
                f'<figcaption>{escape(caption)}</figcaption></figure>')

    question = figure(
        'question', 1000, 884,
        'Six prediction setups with upright object arrows: five concave-mirror positions '
        'beyond C, at C, between C and F, at F, and inside F; then a convex security mirror. '
        'C, F and V are labelled. Images are not shown.',
        'Prediction setups · O is the object. For the concave cases C and F lie in front '
        'of the mirror; for the convex mirror they lie behind it. Predict before opening the answer.')
    answers = ''.join(figure(
        slug, 960, 454, f'{title}. {prediction}. {screen} '
        'Dark arrow: object; magenta arrow: image. Solid arrows show light; '
        'dashed rays behind the mirror are backward extensions.',
        f'{title} · {prediction}. {screen}')
        for slug, title, ratio, sign, prediction, screen in CASES)
    for marker, figures in (
        ('MIRROR_IMAGE_POSITIONS_QUESTION_FIGURE', question),
        ('MIRROR_IMAGE_POSITIONS_ANSWER_FIGURES', answers),
    ):
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        page = page.replace(token, figures)
    path.write_text(page)


REFERENCES = [
    ('199–203', 204), ('204–207', 209), ('200, 208–211', 205),
    ('212–213, 219–221', 218), ('213–216, 222–225', 219), ('216–218', 222),
    ('226–228', 232), ('233, 237–238, 255', 238), ('229–230, 234', 234),
    ('230–231, 238', 235), ('232, 235–236', 240), ('239–242, 249', 246),
    ('242–244, 250–251', 247), ('244–246', 251), ('247–248, 251–253', 252),
]
# PDF coordinates have their origin at the upper left.
FIGURES = [
    (1, 'The electromagnetic spectrum', 205, (93, 541, 553, 706),
     'The spectrum runs from long radio wavelengths through visible light to short gamma wavelengths.',
     'Figure 7.1.1 · Frequency increases as vacuum wavelength decreases.'),
    (2, 'Draw a normal before measuring angles', 209, (165, 150, 480, 343),
     'An incident and reflected ray make the same angle with a vertical normal above a horizontal mirror.',
     'Figure 7.1.4 · Measure both angles from the normal.'),
    (2, 'A virtual image behind a plane mirror', 209, (165, 491, 548, 648),
     'Reflected rays reaching the viewer trace back through a mirror to an upright virtual image.',
     'Figure 7.1.5 · Follow the straight backward extensions behind the mirror.'),
    (3, 'A pinhole produces a real image', 205, (322, 95, 543, 215),
     'A cup has a small pinhole at one end and a translucent wax paper screen held over the open end.',
     'Textbook warm-up · The wax paper serves as the screen.'),
    (5, 'Trace two rays from the tip', 219, (162, 157, 550, 307),
     'Two rays from the top of a candle reflect from a concave mirror and cross below the principal axis.',
     'Figure 7.2.4 · The crossing locates the tip of a real, inverted image.'),
    (9, 'A ray can remain inside the higher-index material', 234, (180, 210, 558, 378),
     'One ray refracts out of water and partially reflects. The second reaches the interface at the critical angle.',
     'Figure 7.3.4 · At the critical angle, the refracted direction is along the surface.'),
    (11, 'A direction for the electric field', 240, (88, 522, 555, 695),
     'A rope model compares passage of vertically polarized motion with blockage of horizontal motion.',
     'Figure 7.3.13 · The rope illustrates why orientation matters.'),
    (12, 'Converging and diverging lenses', 246, (57, 48, 556, 434),
     'A table compares a parallel ray, a focal ray, and a central ray for converging and diverging lenses.',
     'Table 7.4.1 · Compare how the three principal rays behave for each lens.'),
    (13, 'Investigation 7-4B · Predict and test', 256, (87, 248, 570, 368),
     'A converging lens forms a distant-source image near the focus and a closer-source image farther from the lens.',
     'Figure 7.4.17 · Compare the screen positions for parallel and diverging incident rays.'),
    (14, 'Accommodation and the retina', 251, (45, 125, 558, 253),
     'An eye focuses behind the retina in the first drawing. A converging lens corrects the focus in the second.',
     'Figure 7.4.6 · A converging lens can correct farsightedness.'),
    (14, 'Accommodation and the retina', 251, (122, 357, 558, 484),
     'An eye focuses in front of the retina in the first drawing. A diverging lens corrects the focus in the second.',
     'Figure 7.4.7 · A diverging lens can correct nearsightedness.'),
    (15, 'Compound microscope', 252, (168, 433, 527, 669),
     'The objective bends rays from a small specimen to form a larger, inverted real image. '
     'The eyepiece sends diverging rays toward the eye. Dashed backward extensions locate '
     'the enlarged virtual image on the specimen side of the eyepiece.',
     'Figure 7.4.10 · The objective makes the first image. The eyepiece magnifies the view of that image.'),
    (15, 'Astronomical telescope', 253, (164, 126, 547, 257),
     'Nearly parallel rays from a distant object enter the telescope objective at the left '
     'and meet between the lenses. The eyepiece directs the light to the eye at the right.',
     'Figure 7.4.11 · The objective makes the intermediate image and the eyepiece magnifies the view.'),
]
HERO = '''<svg class="hero-art" viewBox="0 0 260 210" aria-hidden="true">
<path d="M20 107H240" stroke="#b8cfd2" stroke-width="2"/>
<path d="M116 33Q86 107 116 181Q146 107 116 33Z" fill="#e7f3f3" stroke="#086b72" stroke-width="3"/>
<path d="M20 65H116L229 142M20 149H116L229 72" fill="none" stroke="#087cff" stroke-width="2.5"/>
<circle cx="178" cy="107" r="5" fill="#c86442"/><text x="173" y="130" font-size="15" fill="#086b72">F</text>
</svg>'''

CHAPTER = Chapter(
    slug='optics', title='Light and Geometric Optics', number=7, first_page=204, last_page=263,
    references=REFERENCES, figures=FIGURES, hero=HERO, search_hint='Try “Snell” or “critical angle”',
    sources=(('Rainbow background · Met Office',
              'https://weather.metoffice.gov.uk/learn-about/weather/optical-effects/rainbows'),
             ('Rainbow light paths · NOAA',
              'https://www.nesdis.noaa.gov/about/k-12-education/optical-phenomena/what-causes-rainbow'),
             ('Water refractive indices · OpenStax Table 1.2',
              'https://openstax.org/books/university-physics-volume-3/pages/1-5-dispersion')),
    worked_answers=16, review_labels=['Plane mirrors', 'Curved mirrors', 'Mirror equation', 'Refraction',
                                     'Critical angle and colour', 'Lenses', 'Optical instruments'],
    illustrations=((3, 'Small pinhole versus large pinhole',
                    'assets/optics-notes/pinhole-small-large-user.png',
                    'Two ray diagrams with trees on the right and camera screens on the left. '
                    'A small hole gives a sharp inverted tree. A larger hole lets rays from '
                    'each tree point reach a wider screen patch, producing overlapping, fuzzy images.',
                    'Small and large pinholes · Light travels from right to left. '
                    'A wider opening produces overlapping patches on the screen.'),
                   (3, 'Investigation 7-1B · Two mirrors and a periscope',
                    'assets/optics-notes/angled-mirror-images.svg',
                    'A point object centred between two mirrors at 60 degrees has five virtual '
                    'images. The object and images are equally far from the mirror vertex.',
                    'A · Five virtual images for a centred object at 60°. Solid orange dot: '
                    'object; dashed teal circles: virtual images.'),
                   (3, 'Investigation 7-1B · Two mirrors and a periscope',
                    'assets/optics-notes/parallel-mirror-images.svg',
                    'Two parallel facing mirrors produce repeated virtual images behind both '
                    'mirrors. More distant images are shown fainter because real reflections lose light.',
                    'B · Each mirror reflects images formed by the other. The sequence continues '
                    'in the ideal model; with real mirrors, images become fainter.'),
                   (3, 'Investigation 7-1B · Two mirrors and a periscope',
                    'assets/optics-notes/periscope-light-path.svg',
                    'A light ray enters from the left, turns downward at the upper mirror, and '
                    'turns right at the lower mirror toward the eye. Both parallel mirror faces '
                    'are at 45 degrees to the tube; dashed lines are normals.',
                    'C · Two reflections guide light through a periscope. At each mirror, '
                    'the angles of incidence and reflection are 45°, measured from the normal.'),
                   (3, 'Example · Mirror height and image count',
                    'assets/optics-notes/plane-mirrors-problem.png',
                    'Two question panels: a 1.76 m tall student faces a vertical plane mirror '
                    'of unknown minimum height; a top view shows an object on the angle '
                    'bisector between two mirrors meeting at 60 degrees.',
                    'Question setup · A: find the minimum mirror height. B: count the images '
                    'of the centred object. Schematic, not to scale.'),
                   (15, 'Camera', 'assets/optics-notes/camera-rays.svg',
                    'Two rays leave the tip of an upright object. One enters the lens parallel '
                    'to the axis and bends through the far focus. The other goes straight through '
                    'the lens centre. They meet at the tip of a smaller, inverted image on the sensor.',
                    'Camera · The two rays meet on the sensor, where they form a smaller real '
                    'image of the object shown.'),
                   (15, 'Slide projector', 'assets/optics-notes/slide-projector-rays.svg',
                    'An upright slide is between the near 2F and F marks. Two rays from its tip '
                    'pass through the lens and meet at the tip of a larger, inverted image on the screen.',
                    'Slide projector · Placing the slide between f and 2f gives a real image '
                    'larger than the slide. Place the screen where the rays meet.')),
)

if __name__ == '__main__':
    build_example_figures()
    build_optical_devices_comparison()
    build_plane_image_figures()
    build_dispersion_figures()
    build_depth_figures()
    build_refraction_figures()
    build_mirror_derivation()
    build_distance_graph()
    build_focus_figures()
    build_mirror_position_figures()
    build_study_pages(CHAPTER)
    link_device_comparison()
    embed_plane_image_figures()
    embed_dispersion_figures()
    embed_depth_figures()
    embed_refraction_figures()
    link_mirror_derivation()
    embed_focus_figures()
    embed_distance_graph()
    embed_mirror_equation_solution()
    embed_mirror_height_solution()
    embed_mirror_position_figures()
    embed_example_figures()
