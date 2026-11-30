#!/usr/bin/env python3
"""Draw the setup and ray explanation for Investigation 7-1A."""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets/optics-notes'


def start(title, description, height):
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}"
 viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>
<defs>
<marker id="orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#b24c20"/></marker>
<marker id="teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#086b72"/></marker>
<marker id="purple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#885491"/></marker>
<style>
text{{font-family:Arial,Helvetica,sans-serif;font-size:21px;fill:#203440}}
.title{{font-size:27px;font-weight:700;fill:#075d64}}.small{{font-size:18px}}
.bold{{font-weight:700}}.dimension{{stroke:#647a84;stroke-width:1.6;fill:none}}
.incoming{{stroke:#b24c20;stroke-width:3;fill:none}}
.reflected{{stroke:#086b72;stroke-width:3;fill:none}}
.secondary{{stroke:#885491;stroke-width:2.5;fill:none}}
.extension{{stroke:#086b72;stroke-width:2;stroke-dasharray:8 6;fill:none}}
</style></defs>
<rect width="1000" height="{height}" rx="12" fill="white"/>
<rect x="14" y="14" width="972" height="{height-28}" rx="12" fill="none" stroke="#cadbdd" stroke-width="2"/>
<text x="36" y="54" class="title">{escape(title)}</text>''']


def text(x, y, label, cls='', anchor='start'):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{escape(label)}</text>'


def dimension(x1, x2, y, label):
    return (f'<path d="M{x1} {y-7}V{y+7}M{x1} {y}H{x2}M{x2} {y-7}V{y+7}" class="dimension"/>'
            + text((x1+x2)/2, y-14, label, 'bold', 'middle'))


def marker(x, y, lit=False):
    # Top view: the dot is the point whose reflected position is located.
    shape = (f'<circle cx="{x}" cy="{y}" r="13" fill="white" stroke="#203440" stroke-width="2"/>'
             f'<circle cx="{x}" cy="{y}" r="5" fill="{"#b24c20" if lit else "#203440"}"/>')
    if lit:
        for dx, dy in ((0,-24),(24,0),(0,24),(-24,0)):
            shape += f'<path d="M{x+dx*.75} {y+dy*.75}L{x+dx} {y+dy}" stroke="#b24c20" stroke-width="2"/>'
    return shape


def save(name, parts):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text('\n'.join(parts + ['</svg>']) + '\n')


def build_plane_image_figures():
    parts = start('Investigation 7-1A · Where should the marker go?',
                  'Top-view question setup: a lit object is 20.0 cm in front of a clear '
                  'sheet. Move an identical unlit marker behind it until the marker '
                  'and reflected image stay aligned as you move your head.', 460)
    parts += [text(36, 88, 'Top view · Place both objects at the same height.', 'small'),
              '<rect x="508" y="164" width="430" height="145" rx="10" fill="#f1f6f6"/>',
              '<path d="M500 162V332" stroke="#40858c" stroke-width="7"/>',
              text(500, 364, 'Clear sheet', 'bold', 'middle'),
              text(230, 211, 'Lit object', 'bold', 'middle'), marker(230, 255, True),
              marker(770, 255), text(770, 211, 'Unlit marker', 'bold', 'middle'),
              dimension(230, 500, 151, '20.0 cm'), dimension(500, 770, 151, '?'),
              '<path d="M650 295H890" class="dimension"/>',
              '<path d="M660 287L650 295 660 303M880 287L890 295 880 303" class="dimension"/>',
              text(770, 332, 'Move the marker', 'small', 'middle'),
              text(36, 402, 'Look from the lit-object side; view the marker through the sheet.', 'small'),
              text(36, 432, 'Predict its distance, then explain the faint second image. Setup is schematic.', 'small')]
    save('plane-image-question.svg', parts)

    parts = start('Answer · Match the marker to the virtual image',
                  'Top-view thin-sheet model. The lit point O is 20.0 cm in front '
                  'of the reflecting plane. Two reflected rays diverge toward two '
                  'viewing positions. Their dashed backward extensions meet at I, '
                  '20.0 cm behind the sheet. Put the unlit marker at I.', 650)
    parts += [text(36, 88, 'Top view · Thin-sheet model; distances measured perpendicular to the sheet.', 'small'),
              '<rect x="508" y="168" width="430" height="385" rx="10" fill="#f1f6f6"/>',
              '<path d="M500 168V557" stroke="#40858c" stroke-width="7"/>',
              dimension(220, 500, 149, '20.0 cm'), dimension(500, 780, 149, '20.0 cm'),
              '<path d="M220 220H780" stroke="#aabcc0" stroke-dasharray="3 5"/>',
              text(220, 191, 'O · Lit object', 'bold', 'middle'),
              text(780, 191, 'I · Marker + image', 'bold', 'middle')]
    # Rays obey equal reflection angles at the vertical plane x=500.
    # Backward extensions meet at I, the reflection of O across that plane.
    for hit_y, end_x, label in ((315, 170, 'Viewing position A'), (405, 335, 'Viewing position B')):
        end_y = hit_y + (hit_y-220) * (500-end_x)/280
        parts += [f'<path d="M220 220L500 {hit_y}" class="incoming"/>',
                  f'<path d="M360 {220+(hit_y-220)/2}L416 {220+.7*(hit_y-220)}" class="incoming" marker-end="url(#orange)"/>',
                  f'<path d="M500 {hit_y}L{end_x} {end_y}" class="reflected" marker-end="url(#teal)"/>',
                  f'<path d="M500 {hit_y}L780 220" class="extension"/>',
                  text(end_x-12, end_y+29, label, 'small', 'middle')]
    parts += [marker(220, 220, True), marker(780, 220),
              '<circle cx="780" cy="220" r="23" class="extension"/>',
              text(634, 355, 'Dashed: backward extensions', 'small'),
              text(634, 385, 'of the reflected rays', 'small'),
              text(634, 448, 'The image is virtual.', 'bold'),
              text(634, 478, 'The marker is a real object.', 'small'),
              text(634, 508, 'They appear at the same place.', 'small'),
              text(500, 586, 'Clear sheet', 'bold', 'middle'),
              text(36, 621, 'Move your head: the marker and image should show no relative sideways shift.', 'small')]
    save('plane-image-answer.svg', parts)

    parts = start('Why a second image? · Two reflecting surfaces',
                  'Enlarged cross-section of a clear sheet. Some incident light '
                  'reflects at the front surface. Another part enters the sheet, '
                  'reflects at the back surface, and exits toward the observer '
                  'along a slightly displaced path. This can give a faint second image.', 490)
    parts += [text(36, 88, 'Enlarged cross-section · Thickness exaggerated; paths are schematic.', 'small'),
              '<rect x="500" y="135" width="70" height="280" fill="#e1f0f2"/>',
              '<path d="M500 135V415M570 135V415" stroke="#40858c" stroke-width="3"/>',
              text(480, 122, 'Front', 'small', 'end'), text(590, 122, 'Back', 'small'),
              '<path d="M160 125L500 235" class="incoming" marker-end="url(#orange)"/>',
              text(100, 181, 'Incident light', 'small'),
              '<path d="M500 235L160 345" class="reflected" marker-end="url(#teal)"/>',
              '<path d="M500 235L570 250 500 265 160 375" class="secondary" marker-end="url(#purple)"/>',
              text(650, 210, 'Front-surface reflection', 'bold'),
              '<path d="M640 216L495 236" class="dimension"/>',
              text(650, 285, 'Back-surface reflection', 'bold'),
              '<path d="M640 292L575 252" class="dimension"/>',
              text(650, 332, 'A different path can make', 'small'),
              text(650, 360, 'a faint second image.', 'small'),
              text(650, 401, 'Other transmitted light omitted.', 'small'),
              text(36, 451, 'Both returning rays reach the lit-object side. Neither is a second physical object.', 'small')]
    save('plane-image-double-reflection.svg', parts)
    print('Built Investigation 7-1A setup and answer SVGs.')


if __name__ == '__main__':
    build_plane_image_figures()
