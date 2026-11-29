#!/usr/bin/env python3
"""Build the standalone optical-device comparison and its offline ray diagrams."""
import base64
from html import escape
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from bc_study_pages import ROOT, render_outline
from optics_focus_figures import build_focus_figures

ASSETS = ROOT / 'assets/optics-notes'


def build_lens_figure(converging):
    slug = 'convex' if converging else 'concave'
    title = f'{slug.capitalize()} lens: parallel rays {"converge" if converging else "diverge"}'
    desc = ('Light travels left to right. Orange arrows are incoming parallel rays. '
            'Teal arrows show transmitted light. '
            + ('Rays meet at the real far focus F.' if converging else
               'Dashed backward extensions meet at the virtual near focus F; actual light does not pass through it.'))
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="490" viewBox="0 0 960 490" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
<defs>
<marker id="in" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#b24c20"/></marker>
<marker id="out" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#086b72"/></marker>
<style>text{{font:20px Arial,Helvetica,sans-serif;fill:#203440}}.title{{font-size:27px;font-weight:700;fill:#075d64}}.small{{font-size:18px}}.in{{fill:none;stroke:#b24c20;stroke-width:3}}.out{{fill:none;stroke:#086b72;stroke-width:3}}.extension{{fill:none;stroke:#086b72;stroke-width:2;stroke-dasharray:8 6}}</style>
</defs><rect width="960" height="490" rx="12" fill="white"/>
<rect x="14" y="14" width="932" height="462" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>
<text x="32" y="53" class="title">{escape(title)}</text>
<text x="32" y="87" class="small">Ordinary glass in air · Ideal thin-lens, near-axis model</text>
<path d="M48 240H920" stroke="#aabcc0" stroke-width="1.5"/>
<text x="52" y="271" class="small">Principal axis</text>''']
    if converging:
        shape = 'M440 120Q370 240 440 360Q510 240 440 120Z'
    else:
        shape = 'M402 120H478Q430 240 478 360H402Q450 240 402 120Z'
    parts.append(f'<path d="{shape}" fill="#e1f0f2" stroke="#40858c" stroke-width="3"/>')
    for offset in (-48, 48):
        y = 240 + offset
        slope = -offset/220 if converging else offset/220
        end_y = y + slope*(890-440)
        parts += [f'<path d="M65 {y}H440" class="in"/>',
                  f'<path d="M170 {y}H280" class="in" marker-end="url(#in)"/>',
                  f'<path d="M440 {y}L890 {end_y:.3f}" class="out"/>',
                  f'<path d="M720 {y+slope*280:.3f}L810 {y+slope*370:.3f}" class="out" marker-end="url(#out)"/>']
        if not converging:
            parts.append(f'<path d="M220 240L440 {y}" class="extension"/>')
    for x in (220, 660):
        parts += [f'<circle cx="{x}" cy="240" r="5" fill="#203440"/>',
                  f'<text x="{x}" y="272" text-anchor="middle">F</text>']
    parts += ['<text x="440" y="391" text-anchor="middle">Lens centre plane</text>',
              '<text x="32" y="429" class="small">Solid arrows: actual light direction.</text>',
              f'<text x="32" y="459" class="small">{"Real focus: light passes through the far F." if converging else "Dashed: backward extensions locate the near virtual focus."}</text>', '</svg>']
    (ASSETS / f'comparison-{slug}-lens.svg').write_text('\n'.join(parts)+'\n')


def build_optical_devices_comparison():
    build_focus_figures()
    for converging in (True, False):
        build_lens_figure(converging)
    template = (ROOT / 'tools/optical-devices-comparison-template.html').read_text()
    with TemporaryDirectory(prefix='optical-devices-') as directory:
        page = render_outline('optical-devices-comparison.md', template, Path(directory))
    assert page.count('<section>') == 7
    for number in range(1, 8):
        page, count = re.subn(
            r'<section>\s*<h2>',
            f'<section id="sec-{number}" aria-labelledby="section-heading-{number}">\n'
            f'      <h2 id="section-heading-{number}">', page, count=1)
        assert count == 1
    for marker, filename, alt, caption in (
        ('CONCAVE_MIRROR_COMPARISON_FIGURE', 'concave-focus.svg',
         'Parallel rays travel right toward a concave mirror and reflect back left, '
         'crossing at the real focus F in front. F is halfway between vertex V '
         'and centre C in the near-axis model.',
         'Concave mirror · Reflection brings parallel rays to a real focus in front.'),
        ('CONVEX_MIRROR_COMPARISON_FIGURE', 'convex-focus.svg',
         'Parallel rays travel right toward a convex mirror and reflect outward '
         'to the left. Dashed backward extensions meet at virtual focus F behind '
         'the mirror; actual light stays in front.',
         'Convex mirror · Reflected rays spread out; only their backward extensions meet behind.'),
        ('CONVEX_LENS_COMPARISON_FIGURE', 'comparison-convex-lens.svg',
         'Parallel rays enter a convex glass lens from the left and refract toward '
         'the axis. They cross at the far real focus F on the right. Solid arrows '
         'show actual light travelling through the lens.',
         'Convex lens · Refraction brings parallel rays to a real focus on the outgoing side.'),
        ('CONCAVE_LENS_COMPARISON_FIGURE', 'comparison-concave-lens.svg',
         'Parallel rays enter a concave glass lens from the left and spread apart '
         'on the right. Dashed backward extensions meet at the near virtual focus '
         'F on the left; actual light does not pass through that point.',
         'Concave lens · Transmitted rays spread out; their backward extensions meet on the incident side.'),
    ):
        data = base64.b64encode((ASSETS / filename).read_bytes()).decode()
        figure = (f'<figure><img src="data:image/svg+xml;base64,{data}" width="960" height="490" '
                  f'alt="{escape(alt, quote=True)}" loading="lazy">'
                  f'<figcaption>{escape(caption)}</figcaption></figure>')
        token = f'<p>{marker}</p>'
        assert page.count(token) == 1
        page = page.replace(token, figure)
    table = json.loads((ROOT / 'content/optical-devices-comparison.json').read_text())
    header = ''.join(f'<th scope="col">{escape(cell)}</th>' for cell in table['columns'])
    rows = []
    for row in table['rows']:
        assert len(row) == len(table['columns'])
        rows.append('<tr><th scope="row">'+escape(row[0])+'</th>'
                    + ''.join(f'<td>{escape(cell)}</td>' for cell in row[1:])+'</tr>')
    markup = ('<div class="table-scroll" role="region" aria-label="Optical device comparison table" tabindex="0">'
              f'<table><caption>{escape(table["caption"])}</caption><thead><tr>{header}</tr></thead>'
              '<tbody>'+''.join(rows)+'</tbody></table></div>')
    page = page.replace('<p>DEVICE_COMPARISON_TABLE</p>', markup)
    sources = (
        ('OpenStax · Reflection and curved mirrors', 'https://openstax.org/books/physics/pages/16-1-reflection'),
        ('OpenStax · Lenses and image formation', 'https://openstax.org/books/physics/pages/16-3-lenses'),
        ('Museo Galileo · Galilean telescope', 'https://catalogue.museogalileo.it/object/ModelTelescope.html'),
        ('Edmund Optics · Laser beam expanders', 'https://www.edmundoptics.com/knowledge-center/application-notes/lasers/beam-expanders'),
        ('Door-viewer optical design · US2638810A', 'https://patents.google.com/patent/US2638810'),
    )
    page = page.replace('<p>SYSTEM_APPLICATION_SOURCES</p>', '<p class="references">Application references: '
                        + '; '.join(f'<a href="{url}">{escape(label)}</a>' for label, url in sources[2:])+'.</p>')
    page = page.replace('<p>COMPARISON_REFERENCE_LINKS</p>', '<ul class="references">'
                        + ''.join(f'<li><a href="{url}">{escape(label)}</a></li>' for label, url in sources)+'</ul>')
    page = re.sub(r'(凹面镜|凸面镜|凸透镜|凹透镜|会聚|发散)', r'<span lang="zh-Hans">\1</span>', page)
    assert '{{' not in page and '_COMPARISON_FIGURE' not in page
    assert 'DEVICE_COMPARISON_TABLE' not in page and '_REFERENCE_LINKS' not in page
    (ROOT / 'optical-devices-comparison.html').write_text(page)
    print('Built optional four-device comparison: 7 sections, 4 offline diagrams, and signed equations.')


if __name__ == '__main__':
    build_optical_devices_comparison()
