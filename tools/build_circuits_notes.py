#!/usr/bin/env python3
"""Build offline Circuits Notes from the editable Unit 7 manuscript."""
from html import escape
import re
from tempfile import TemporaryDirectory
from pathlib import Path

from bs4 import BeautifulSoup

from bc_study_pages import ROOT, render_outline

SOURCE = 'https://hamber.mrlamphysics.com/wp-content/uploads/Circuits-Notes.pdf'
SOURCE_PAGES = [(1, 3, 4), (1, 2), (3,), (3, 4, 14, 15), (4, 6), (5, 7, 8), (9, 10, 11), (12, 13)]
INK = '#182e3c'
TEAL = '#086b72'


def wire(path):
    return f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'


def label(x, y, value, size=21):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" '
            f'font-size="{size}" fill="{INK}">{escape(value)}</text>')


def node(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}"/>'


def resistor(x, y):
    return wire(f'M{x} {y} l7 -9 10 18 10 -18 10 18 10 -18 10 18 7 -9')


def cell(x, y):
    """Positive plate on the left. Leads should end at x and x+12."""
    return wire(f'M{x} {y-17}v34 M{x+12} {y-10}v20') + label(x-15, y-15, '+', 16)


def meter(x, y, symbol):
    return (f'<circle cx="{x}" cy="{y}" r="19" fill="white" stroke="{INK}" stroke-width="3"/>'
            + label(x, y+7, symbol))


def arrow(x, y, rotation=0, colour=TEAL):
    return (f'<path d="M-18 0H18 M10 -6L18 0L10 6" transform="translate({x} {y}) rotate({rotation})" '
            f'fill="none" stroke="{colour}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


def vertical_resistor(x, y):
    return f'<g transform="translate({x} {y}) rotate(90)">{resistor(0, 0)}</g>'


def diagram(identifier, height, alt, caption, parts):
    return (
        f'<figure class="diagram circuit-figure" id="{identifier}">'
        '<div class="circuit-figure-scroll" tabindex="0" role="region" aria-label="Circuit diagram, scroll to see the full figure">'
        f'<svg viewBox="0 0 640 {height}" role="img" aria-labelledby="{identifier}-title" '
        f'font-family="system-ui, sans-serif"><title id="{identifier}-title">{escape(alt)}</title>'
        f'<rect width="640" height="{height}" fill="white"/>{parts}</svg></div>'
        f'<figcaption><span class="circuit-scroll-hint">Scroll sideways to see the full diagram. </span>{escape(caption)}</figcaption></figure>'
    )


def circuit_diagrams():
    current = (
        wire('M110 70H309 M321 70H530V212H352 M288 212H110V70')
        + cell(309, 70) + resistor(288, 212)
        + arrow(200, 105, 180) + label(350, 112, 'Conventional current', 19)
        + arrow(200, 152, colour='#185bb5') + label(350, 159, 'Electron drift in the wire', 19)
    )
    symbols = (
        wire('M42 35H56 M68 35H82 M94 35H115 M214 35H266 M374 35H426 M400 35V55')
        + cell(56, 35) + wire('M82 18V52 M94 25V45') + node(400, 35) + resistor(528, 35)
        + wire('M54 130H61M99 130H106 M211 130H226L251 115M255 130H269')
        + meter(80, 130, '') + wire('M63 130H71L75 124L85 136L89 130H97')
        + meter(400, 130, 'V') + meter(560, 130, 'A')
        + wire('M365 130H381M419 130H435 M525 130H541M579 130H595')
        + ''.join(label(x, 81, value) for x, value in
                  [(80, 'Battery'), (240, 'Wire'), (400, 'Junction'), (560, 'Resistor')])
        + ''.join(label(x, 178, value) for x, value in
                  [(80, 'Bulb'), (240, 'Open switch'), (400, 'Voltmeter'), (560, 'Ammeter')])
    )
    meters = (
        wire('M105 65H208 M272 65H369 M407 65H535V234H317 M305 234H105V65 '
             'M173 65V155H221 M259 155H307V65')
        + cell(305, 234) + resistor(208, 65) + meter(388, 65, 'A')
        + meter(240, 155, 'V') + node(173, 65) + node(307, 65)
        + label(240, 34, 'Load') + label(388, 112, 'In series') + label(240, 198, 'Across the load')
    )
    parallel = (
        wire('M100 60H309 M321 60H540V212H352 M288 212H100V60 M100 136H288 M352 136H540')
        + cell(309, 60) + label(315, 27, '10 V') + resistor(288, 136) + resistor(288, 212)
        + label(320, 116, '3 Ω') + label(320, 192, '5 Ω') + node(100, 136) + node(540, 136)
    )
    series = (
        wire('M120 84V65H309 M321 65H520V84 M120 148V183H288 M352 183H520V148')
        + cell(309, 65) + label(315, 29, '12 V')
        + vertical_resistor(120, 84) + vertical_resistor(520, 84) + resistor(288, 183)
        + label(73, 125, 'R₃ = ?') + label(565, 125, '12 Ω') + label(320, 215, '18 Ω')
        + arrow(211, 65, 180) + label(200, 41, '0.30 A', 18)
    )
    topology = (
        label(153, 28, 'Series') + label(469, 28, 'Parallel')
        + wire('M35 92V68H146 M158 68H272V92 M35 156V201H119 M183 201H272V156')
        + cell(146, 68) + vertical_resistor(35, 92) + vertical_resistor(272, 92) + resistor(119, 201)
        + label(68, 132, 'R₃', 18) + label(243, 132, 'R₁', 18) + label(152, 181, 'R₂', 18)
        + wire('M354 218V68H462 M474 68H591V218 M354 122H440 M504 122H591 '
               'M354 169H440 M504 169H591 M354 218H440 M504 218H591')
        + resistor(440, 122) + resistor(440, 169) + resistor(440, 218)
        + cell(462, 68) + label(472, 108, 'R₁', 16) + label(472, 155, 'R₂', 16) + label(472, 204, 'R₃', 16)
        + node(354, 122) + node(591, 122) + node(354, 169) + node(591, 169)
    )
    mixed = (
        wire('M85 107V65H186 M198 65H420V104 M85 171V214H420V181 '
             'M286 104H545 M286 181H545 M286 104V110 M286 174V181 '
             'M545 104V110 M545 174V181')
        + cell(186, 65) + label(195, 32, '20 V')
        + vertical_resistor(85, 107) + vertical_resistor(286, 110) + vertical_resistor(545, 110)
        + node(420, 104) + node(420, 181)
        + label(127, 148, '8 Ω') + label(330, 149, '6 Ω') + label(594, 149, '18 Ω')
    )
    reduced = (
        wire('M120 82V62H309 M321 62H520V82 M120 146V180H520V146')
        + cell(309, 62) + label(315, 30, '20 V')
        + vertical_resistor(120, 82) + vertical_resistor(520, 82)
        + label(159, 123, '8 Ω') + label(437, 123, '4.5 Ω equivalent', 18)
        + arrow(320, 180) + label(320, 158, '1.6 A around the loop', 18)
    )
    loops = (
        mixed + arrow(204, 214) + label(204, 199, 'I₈', 18)
        + arrow(260, 142, 270) + label(240, 149, 'I₆', 18)
        + arrow(520, 142, 270) + label(495, 149, 'I₁₈', 18)
        + label(420, 255, 'I₈ = I₆ + I₁₈ at the lower junction', 19)
    )
    battery = (
        wire('M105 77H216 M280 77H360 M372 77H535V201H447 '
             'M383 201H253 M189 201H105V77')
        + resistor(216, 77) + cell(360, 77) + resistor(189, 201) + resistor(383, 201)
        + f'<rect x="170" y="39" width="260" height="88" rx="8" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="6 5"/>'
        + label(245, 114, 'r = 0.50 Ω', 18) + label(373, 114, 'ε = 6.0 V', 18)
        + label(220, 174, '2.0 Ω') + label(415, 174, '6.0 Ω') + label(300, 24, 'Battery model', 19)
    )
    return {
        'CURRENT': diagram('current-direction', 234,
                           'Simple closed circuit with arrows pointing left for conventional current and right for electron drift along the same top wire.',
                           'Compare the arrows on the wire to the left of the battery’s positive terminal.', current),
        'SYMBOLS': diagram('circuit-symbols', 194,
                           'Symbols for a battery, wire, junction, resistor, bulb, open switch, voltmeter, and ammeter.',
                           'Common symbols redrawn from the handout. The same connection can be drawn in several ways.', symbols),
        'METERS': diagram('circuit-meters', 261,
                          'Ammeter in the main loop and voltmeter across only the resistor.',
                          'The ammeter reads the current in the main loop. The voltmeter measures the drop across the load between its two marked junctions.', meters),
        'PARALLEL': diagram('parallel-example', 238,
                            'A 10 V cell connected to two parallel branches of 3 ohms and 5 ohms.',
                            'Both resistors connect to the same two wires, so each has the full source voltage.', parallel),
        'SERIES': diagram('series-example', 236,
                          'A 12 volt source, 12 and 18 ohm resistors, and unknown R3 form one loop with 0.30 amperes.',
                          'The one path carries 0.30 A through all three resistors.', series),
        'TOPOLOGY': diagram('series-parallel-comparison', 242,
                            'Three resistors in a single series loop and three resistors connected across the same pair of nodes in parallel.',
                            'Series gives one path. Parallel gives a separate branch for each resistor.', topology),
        'MIXED': diagram('mixed-example', 242,
                         'A 20 V cell in series with an 8 ohm resistor and a parallel pair of 6 ohms and 18 ohms.',
                         'The current through the 8 Ω resistor splits at one junction and recombines at the other.', mixed),
        'REDUCED': diagram('mixed-equivalent', 203,
                           '20 volt battery in series with 8 ohms and an equivalent resistance of 4.5 ohms.',
                           'Replace the 6 Ω and 18 Ω branches with one 4.5 Ω resistor while finding the total current.', reduced),
        'LOOPS': diagram('kirchhoff-paths', 275,
                         'The 8 ohm current travels right along the bottom wire and splits upward through the 6 and 18 ohm resistors.',
                         'For either loop, go through the source from negative to positive, through the 8 Ω resistor, and back up through your chosen branch.', loops),
        'BATTERY': diagram('battery-example', 227,
                           'A 6.0 V source and 0.50 ohm internal resistor in the battery, with external loads of 2.0 and 6.0 ohms in series.',
                           'The dashed box identifies the battery model. The terminal voltage is measured between the two external connections to that box.', battery),
    }


def instrument_diagrams():
    coil = (
        label(101, 120, 'N pole') + label(538, 120, 'S pole')
        + wire('M55 77H145V146H55Z M490 77H585V146H490Z M213 73Q320 -6 427 73')
        + wire('M287 127V93H353V127Z M278 116H362 M278 104H362')
        + '<path d="M320 110L281 49" stroke="#086b72" stroke-width="4" stroke-linecap="round"/>'
        + node(320, 110) + label(320, 28, 'Pointer scale', 18)
        + label(320, 166, 'Moving coil', 19)
        + arrow(206, 111) + arrow(435, 111)
    )
    shunt = (
        wire('M45 102H197V56H301 M339 56H443V149H352 M288 149H197V102 M443 102H595')
        + meter(320, 56, 'G') + resistor(288, 149) + node(197, 102) + node(443, 102)
        + arrow(113, 102) + label(113, 75, 'Total current', 19)
        + arrow(247, 149) + label(320, 181, 'Low-resistance shunt', 19)
        + label(320, 25, 'Galvanometer · small current', 19)
    )
    multiplier = (
        wire('M60 57H176V151H251 M289 151H366 M430 151H500V57H588 '
             'M176 57H306 M370 57H500')
        + resistor(306, 57) + meter(270, 151, 'G') + resistor(366, 151)
        + node(176, 57) + node(500, 57)
        + label(338, 30, 'Circuit load', 19)
        + arrow(120, 57) + arrow(217, 151)
        + label(270, 197, 'Galvanometer', 19) + label(405, 197, 'High resistance', 19)
    )
    return {
        'GALVANOMETER': diagram('moving-coil', 186,
                               'A coil moves between north and south magnetic poles and turns a pointer over a scale.',
                               'The pointer moves with the coil. The magnetic field runs from the north pole to the south pole in the gap.', coil),
        'SHUNT': diagram('ammeter-shunt', 204,
                         'A galvanometer in parallel with a low resistance shunt. Most current uses the shunt.',
                         'The two branches together form one ammeter. The complete meter goes in series with the branch being measured.', shunt),
        'MULTIPLIER': diagram('voltmeter-resistor', 219,
                              'A galvanometer and a high resistance in series, together connected across a load.',
                              'Only a small current enters the combined voltmeter branch.', multiplier),
    }


def build(slug, pages_by_topic, figures, *, optional=False):
    template = (ROOT / 'tools/vectors-page.html').read_text()
    template = (template.replace('Vectors-Notes.pdf', 'Circuits-Notes.pdf')
                .replace('The complete Vectors Notes, transcribed into readable Physics 11 notes with equations, diagrams, practice questions.',
                         'Physics 11 circuits notes with worked examples, diagrams, and the original handout.')
                .replace('Math tools · Class notes', 'Optional · Analog meters' if optional else 'Unit 7 · Electricity')
                .replace('<span>10 source pages</span><span>7 topics</span>', f'<span>{len(pages_by_topic)} topics</span>')
                .replace('Try “velocity”', 'Try “parallel”')
                .replace('<button class="print-button"', '<a class="source-link" href="content.html#electricity">All Electricity notes</a><button class="print-button"', 1)
                .replace('</style>', '''
.circuit-figure-scroll{overflow-x:auto}
.circuit-figure-scroll:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.circuit-figure svg{display:block;width:100%;height:auto;min-width:460px;max-width:640px;margin:auto}
.circuit-scroll-hint{display:none}
@media(max-width:600px){.circuit-scroll-hint{display:inline}}
@media print{.circuit-figure-scroll{overflow:visible}.circuit-figure svg{min-width:0}.circuit-scroll-hint{display:none}}
</style>''', 1))
    if optional:
        template = (template.replace('<span>Answers hidden until opened</span>', '')
                    .replace('Try “parallel”', 'Try “shunt”')
                    .replace('href="content.html#electricity">All Electricity notes',
                             'href="circuits-notes.html#topic-4">Return to Circuits Notes'))
    else:
        template = template.replace(
            '<button class="print-button"',
            '<a class="source-link" href="halliday-circuits-questions.html">Circuits textbook problems</a>'
            '<a class="source-link" href="physics-practice.html">Practice Studio</a>'
            '<button class="print-button"', 1)
    hero = (f'<svg class="hero-art" viewBox="0 0 260 210" aria-hidden="true">'
            f'{wire("M42 71H105 M169 71H223V153H137 M125 153H42V71")}'
            f'{resistor(105, 71)}{cell(125, 153)}{label(137, 42, "R")}</svg>')
    template = re.sub(r'<svg class="hero-art".*?</svg>', lambda _: hero, template, count=1, flags=re.S)
    with TemporaryDirectory(prefix='circuits-notes-') as directory:
        page = render_outline(f'{slug}.md', template, Path(directory))

    soup = BeautifulSoup(page, 'html.parser')
    contents = soup.select_one('.sidebar nav')
    contents.clear()
    for number, (section, pages) in enumerate(zip(soup.select('main > section'), pages_by_topic, strict=True), 1):
        section['class'] = 'section-card'
        section['id'] = f'topic-{number}'
        section['aria-labelledby'] = f'heading-{number}'
        section.h2['id'] = f'heading-{number}'
        link = soup.new_tag('a', href=f'#topic-{number}')
        link.string = section.h2.get_text(strip=True)
        contents.append(link)

        for p in section.find_all('p', recursive=False):
            marker = p.get_text(strip=True)
            if marker.startswith('CIRCUIT_FIGURE_'):
                figure = figures.pop(marker.removeprefix('CIRCUIT_FIGURE_'))
                p.replace_with(BeautifulSoup(figure, 'html.parser').figure)
            elif marker == 'CIRCUIT_LINK_ANALOG_METERS':
                p.clear()
                p.append('Further reading: ')
                link = soup.new_tag('a', href='circuits-analog-meters.html')
                link.string = 'How analog circuit meters work'
                p.append(link)
                p.append('.')
            elif marker == 'Worked answer':
                details = soup.new_tag('details', attrs={'class': 'answer-disclosure'})
                summary = soup.new_tag('summary')
                for state in ('show', 'hide'):
                    label_tag = soup.new_tag('span', attrs={'class': f'{state}-answer-label'})
                    label_tag.string = f'{state.capitalize()} answer'
                    summary.append(label_tag)
                details.append(summary)
                answer = soup.new_tag('div', attrs={'class': 'answer-body'})
                heading = soup.new_tag('h4')
                heading.string = 'Worked answer'
                answer.append(heading)
                for sibling in list(p.next_siblings):
                    if sibling.name == 'h3':
                        break
                    answer.append(sibling.extract())
                details.append(answer)
                p.replace_with(details)

        section['data-search'] = ' '.join(section.get_text(' ', strip=True).lower().split())
        refs = soup.new_tag('div', attrs={'class': 'page-ref'})
        refs.append('Handout · ')
        for i, source_page in enumerate(pages):
            if i:
                refs.append(', ')
            ref = soup.new_tag('a', href=f'{SOURCE}#page={source_page}')
            ref.string = f'p. {source_page}'
            refs.append(ref)
        section.insert(0, refs)

    navigation = (
        '<a href="circuits-notes.html#topic-4">Return to circuit instruments</a>'
        if optional else
        '<a href="halliday-circuits-questions.html">Circuits textbook problems</a> · '
        '<a href="tutorials/unit-07-electricity.html">Unit 7 · Electricity</a> · '
        '<a href="content.html#electricity">All Electricity notes</a>'
    )
    attribution = '' if optional else 'The worked answers on this page are AI-authored study aids. '
    footer = BeautifulSoup(
        f'<footer>Adapted from <a href="{SOURCE}">Circuits Notes by M. Lam</a>. '
        f'{attribution}{navigation}</footer>', 'html.parser')
    soup.body.append(footer.footer)
    answers = len(soup.select('.answer-disclosure'))
    assert not figures and answers == (0 if optional else 7)
    result = str(soup)
    assert '{{' not in result and 'CIRCUIT_FIGURE_' not in result and 'CIRCUIT_LINK_' not in result
    (ROOT / f'{slug}.html').write_text(result)
    print(f'Built {slug}.html with {len(pages_by_topic)} topics, {answers} worked answers '
          f'and {len(soup.select(".circuit-figure"))} diagrams.')


if __name__ == '__main__':
    build('circuits-analog-meters', [(14,), (14, 15), (15,)], instrument_diagrams(), optional=True)
    build('circuits-notes', SOURCE_PAGES, circuit_diagrams())
