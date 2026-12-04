#!/usr/bin/env python3
"""Build standalone optional equation proofs without expanding the main notes."""
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from bs4 import BeautifulSoup

from bc_study_pages import ROOT, render_outline
from relativity_figures import FIGURES, build_figures, embed_figures
from relativity_example_figures import EXAMPLE_FIGURES, build_example_figures

SLUG = 'relativity-equation-proofs'
SECTION_IDS = ('start', 'ordinary-velocity', 'light-clock', 'lorentz', 'simultaneity',
               'length', 'muons', 'round-trips', 'velocity-addition', 'momentum',
               'energy', 'units')


def resolve_links(page):
    """The shared outline renderer handles emphasis but not Markdown links."""
    soup = BeautifulSoup(page, 'html.parser')
    pattern = re.compile(r'\[([^\]]+)\]\(([^\s)]+)\)')
    for node in list(soup.find_all(string=pattern)):
        if any(parent.name in ('pre', 'code', 'style', 'script', 'a') for parent in node.parents):
            continue
        raw, position = str(node), 0
        for match in pattern.finditer(raw):
            if match.start() > position:
                node.insert_before(raw[position:match.start()])
            link = soup.new_tag('a', href=match[2])
            link.string = match[1]
            node.insert_before(link)
            position = match.end()
        node.insert_before(raw[position:])
        node.extract()
    return str(soup)


def build_proofs():
    template = (ROOT / f'tools/{SLUG}-template.html').read_text()
    with TemporaryDirectory(prefix='relativity-proofs-') as directory:
        page = render_outline(f'{SLUG}.md', template, Path(directory))
    soup = BeautifulSoup(page, 'html.parser')
    sections = soup.select('main > section')
    assert len(sections) == len(SECTION_IDS)
    for section, identity in zip(sections, SECTION_IDS, strict=True):
        section['id'] = identity
        section['aria-labelledby'] = f'heading-{identity}'
        section.h2['id'] = f'heading-{identity}'
    illustrations = {entry[1]: entry for entry in FIGURES + EXAMPLE_FIGURES}
    chosen = []
    for marker, name in (('PROOF_LIGHT_CLOCK', 'light-clock'),
                         ('PROOF_LENGTH', 'example-metre-stick'),
                         ('PROOF_VELOCITY', 'example-probe')):
        _, _, alt, caption = illustrations[name]
        chosen.append((marker, name, alt, caption))
    page = embed_figures(resolve_links(str(soup)), chosen)
    assert '{{' not in page and 'RELATIVITY_FIGURE_' not in page
    (ROOT / f'{SLUG}.html').write_text(page)
    print(f'Built {SLUG}.html: 12 optional proof sections and 3 embedded diagrams.')


if __name__ == '__main__':
    build_figures()
    build_example_figures()
    build_proofs()
