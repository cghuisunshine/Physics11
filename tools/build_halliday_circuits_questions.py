#!/usr/bin/env python3
"""Build the offline Circuits Notes problem selection from the index page assets."""
import base64
from collections import defaultdict
from html import escape
import io
import json
from pathlib import Path

from PIL import Image

from halliday_circuits_questions import QUESTIONS, TOPICS

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'halliday-circuits-questions.html'
PAGE_ASSETS = ROOT / 'assets/textbook-problems'


def question_image(page, box, alt):
    with Image.open(PAGE_ASSETS / f'page-{page:04}.webp') as source:
        scale = (source.width / 667, source.height / 797)
        crop = source.crop(tuple(round(value * scale[i % 2]) for i, value in enumerate(box)))
        output = io.BytesIO()
        crop.save(output, 'WEBP', lossless=True)
    data = base64.b64encode(output.getvalue()).decode('ascii')
    width = round(crop.width / 2)
    return (f'<img src="data:image/webp;base64,{data}" width="{width}" '
            f'style="width:{width}px;max-width:100%;height:auto" alt="{escape(alt, quote=True)}">')


def build():
    inventory = json.loads((ROOT / 'content/textbook-problems.json').read_text())
    source = {c['number']: c for c in inventory['chapters']}
    chapters = []
    chapter_links = []
    for chapter, questions in QUESTIONS.items():
        indexed = {q['number']: q for q in source[chapter]['problems']}
        grouped = defaultdict(list)
        for question in questions:
            grouped[question[1]].append(question)
        chapter_links.append(f'<a href="#ch-{chapter}">Chapter {chapter} · {escape(source[chapter]["title"])}</a>')
        sections, groups = [], []
        for topic, records in grouped.items():
            gid = f'ch-{chapter}-{topic}'
            title = TOPICS[topic]
            group = {'id': gid, 'topic': topic, 'kind': 'Textbook problem',
                     'title': title, 'questions': []}
            cards = []
            for number, _, statement, boxes, solution in records:
                page = indexed[number]['page']
                qid = f'q-{chapter}-{number}'
                question_label = f'Halliday {chapter}.{number}'
                answer = f'<p>{solution}</p>'
                group['questions'].append({'id': qid, 'label': question_label, 'answer_html': answer})
                figures = ''.join(question_image(page, box, statement if index == 0 else
                                  f'Continuation of the original problem image for {question_label}.')
                                  for index, box in enumerate(boxes))
                cards.append(
                    f'<article id="{qid}"><h3>{question_label}</h3>'
                    f'<p class="source">Printed p. {page-36} · <a href="index.html#problem-page-{page}">Textbook problem bank</a> · '
                    f'<a href="Physics%20text%20%28TOC%29.pdf#page={page}">Open textbook page</a> · '
                    f'<a href="physics-practice.html?q=halliday-ch{chapter}-{qid}">Practise this problem</a></p>'
                    f'<div class="question-image">{figures}</div>'
                    f'<details><summary>Read the question as text</summary><p>{escape(statement)}</p></details>'
                    f'<details><summary>Show worked solution</summary>'
                    f'<div class="answer"><h3>Answer</h3>{answer}</div></details></article>'
                )
            sections.append(f'<section id="{gid}"><h2>{escape(title)}</h2>' + '\n'.join(cards) + '</section>')
            groups.append(group)
        (ROOT / 'content' / f'halliday-circuits-ch{chapter}.json').write_text(
            json.dumps({'question_count': len(questions), 'groups': groups}, ensure_ascii=False, indent=2) + '\n')
        chapters.append(f'<section aria-label="Halliday chapter {chapter}"><h2 id="ch-{chapter}">Chapter {chapter} · '
                        f'{escape(source[chapter]["title"])}</h2>' + '\n'.join(sections) + '</section>')

    topic_options = ''.join(f'<option value="{key}">{escape(title)}</option>' for key, title in TOPICS.items())
    chapter_sections = '\n'.join(chapters)
    OUTPUT.write_text(f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Circuits Notes · Textbook problems</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#faf9f5;color:#182e3c;font:17px/1.55 system-ui,sans-serif}}
main{{max-width:880px;margin:auto;padding:28px 20px}}
a{{color:#086b72;text-underline-offset:3px}}
nav{{display:flex;flex-wrap:wrap;gap:8px 22px;margin-bottom:24px}}
section section>h2{{font-size:1.15rem;color:#086b72}}
article{{background:white;border:1px solid #dce4e7;border-radius:12px;margin:12px 0;padding:20px}}
article h3{{margin:0}}.source{{font-size:.85rem;color:#526875}}
.question-image{{display:grid;gap:8px}}.question-image img{{display:block}}
summary{{cursor:pointer;color:#086b72}}details{{margin-top:12px}}.answer{{background:#eef6f4;padding:14px;margin-top:8px}}
@media print{{body{{background:white}}article{{break-inside:avoid}}}}
</style></head>
<body><main>
<nav aria-label="Page links"><a href="circuits-notes.html">← Circuits Notes</a><a href="physics-practice.html">Physics 11 Practice Studio</a>{' '.join(chapter_links)}</nav>
<h1>Circuits Notes · Textbook problems</h1>
<p>Selected from Halliday &amp; Resnick, <cite>Fundamentals of Physics</cite>, 10th edition, Extended, by Jearl Walker. The problem images come from the textbook. The AI-authored worked solutions were prepared for this collection.</p>
<select id="topic" hidden aria-hidden="true" tabindex="-1">{topic_options}</select>
{chapter_sections}
</main></body></html>
''')
    print(f'Built {OUTPUT.name} with {sum(map(len, QUESTIONS.values()))} selected textbook problems.')


if __name__ == '__main__':
    build()
