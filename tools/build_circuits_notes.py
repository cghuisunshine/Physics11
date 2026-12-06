#!/usr/bin/env python3
"""Build offline Circuits Notes from the editable Unit 7 manuscript."""
from html import escape
import re
from tempfile import TemporaryDirectory
from pathlib import Path

from bs4 import BeautifulSoup

from bc_study_pages import ROOT, render_outline

SOURCE = 'https://hamber.mrlamphysics.com/wp-content/uploads/Circuits-Notes.pdf'
SOURCE_PAGES = [(1,), (1, 2), (3,), (3, 4, 14, 15), (4, 6), (5, 7, 8), (9, 10, 11), (12, 13)]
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
    symbols = (
        wire('M54 35H72M84 35H106 M214 35H266 M374 35H426 M400 35V55')
        + cell(72, 35) + node(400, 35) + resistor(528, 35)
        + wire('M54 130H61M99 130H106 M211 130H226L251 115M255 130H269')
        + meter(80, 130, '') + wire('M63 130H71L75 124L85 136L89 130H97')
        + meter(400, 130, 'V') + meter(560, 130, 'A')
        + wire('M365 130H381M419 130H435 M525 130H541M579 130H595')
        + ''.join(label(x, 81, value) for x, value in
                  [(80, 'Cell'), (240, 'Wire'), (400, 'Junction'), (560, 'Resistor')])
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
    mixed = (
        wire('M85 107V65H186 M198 65H420V104 M85 171V214H420V181 '
             'M286 104H545 M286 181H545 M286 104V110 M286 174V181 '
             'M545 104V110 M545 174V181')
        + cell(186, 65) + label(195, 32, '20 V')
        + f'<g transform="translate(85 107) rotate(90)">{resistor(0, 0)}</g>'
        + f'<g transform="translate(286 110) rotate(90)">{resistor(0, 0)}</g>'
        + f'<g transform="translate(545 110) rotate(90)">{resistor(0, 0)}</g>'
        + node(420, 104) + node(420, 181)
        + label(127, 148, '8 Ω') + label(330, 149, '6 Ω') + label(594, 149, '18 Ω')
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
        'SYMBOLS': diagram('circuit-symbols', 194,
                           'Symbols for a cell, wire, junction, resistor, bulb, open switch, voltmeter, and ammeter.',
                           'Common symbols redrawn from the handout. The same connection can be drawn in several ways.', symbols),
        'METERS': diagram('circuit-meters', 261,
                          'Ammeter in the main loop and voltmeter across only the resistor.',
                          'The ammeter reads the current in the main loop. The voltmeter measures the drop across the load between its two marked junctions.', meters),
        'PARALLEL': diagram('parallel-example', 238,
                            'A 10 V cell connected to two parallel branches of 3 ohms and 5 ohms.',
                            'Both resistors connect to the same two wires, so each has the full source voltage.', parallel),
        'MIXED': diagram('mixed-example', 242,
                         'A 20 V cell in series with an 8 ohm resistor and a parallel pair of 6 ohms and 18 ohms.',
                         'The current through the 8 Ω resistor splits at one junction and recombines at the other.', mixed),
        'BATTERY': diagram('battery-example', 227,
                           'A 6.0 V source and 0.50 ohm internal resistor in the battery, with external loads of 2.0 and 6.0 ohms in series.',
                           'The dashed box identifies the battery model. The terminal voltage is measured between the two external connections to that box.', battery),
    }


def build():
    template = (ROOT / 'tools/vectors-page.html').read_text()
    template = (template.replace('Vectors-Notes.pdf', 'Circuits-Notes.pdf')
                .replace('The complete Vectors Notes, transcribed into readable Physics 11 notes with equations, diagrams, practice questions.',
                         'Physics 11 circuits notes with worked examples, diagrams, and the original handout.')
                .replace('Math tools · Class notes', 'Unit 7 · Electricity')
                .replace('<span>10 source pages</span><span>7 topics</span>', '<span>8 topics</span>')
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
    hero = (f'<svg class="hero-art" viewBox="0 0 260 210" aria-hidden="true">'
            f'{wire("M42 71H105 M169 71H223V153H137 M125 153H42V71")}'
            f'{resistor(105, 71)}{cell(125, 153)}{label(137, 42, "R")}</svg>')
    template = re.sub(r'<svg class="hero-art".*?</svg>', lambda _: hero, template, count=1, flags=re.S)
    with TemporaryDirectory(prefix='circuits-notes-') as directory:
        page = render_outline('circuits-notes.md', template, Path(directory))

    soup = BeautifulSoup(page, 'html.parser')
    contents = soup.select_one('.sidebar nav')
    contents.clear()
    figures = circuit_diagrams()
    for number, (section, pages) in enumerate(zip(soup.select('main > section'), SOURCE_PAGES, strict=True), 1):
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

    footer = BeautifulSoup(
        f'<footer>Adapted from <a href="{SOURCE}">Circuits Notes by M. Lam</a>. '
        'The worked answers on this page are AI-authored study aids. '
        'The original PDF remains available for the full handout, including the internal construction of analog meters. '
        '<a href="tutorials/unit-07-electricity.html">Unit 7 · Electricity</a> · '
        '<a href="content.html#electricity">All Electricity notes</a></footer>', 'html.parser')
    soup.body.append(footer.footer)
    assert not figures and len(soup.select('.answer-disclosure')) == 7
    result = str(soup)
    assert '{{' not in result and 'CIRCUIT_FIGURE_' not in result
    (ROOT / 'circuits-notes.html').write_text(result)
    print('Built circuits-notes.html: 8 topics, 7 worked answers and 5 diagrams.')


if __name__ == '__main__':
    build()
