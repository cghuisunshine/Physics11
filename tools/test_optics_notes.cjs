/* Optics visual coverage, offline assets, hidden answers, and reading modes. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {JSDOM, VirtualConsole} = require(process.env.PHYSICS_JSDOM_PATH || 'jsdom');
const root = path.resolve(__dirname, '..');
const errors = [], vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(e));
const dom = new JSDOM(fs.readFileSync(path.join(root, 'optics-notes.html'), 'utf8'), {
  url: 'https://physics.test/optics-notes.html', runScripts: 'dangerously', virtualConsole: vc,
  beforeParse(w) { w.print = () => {}; w.scrollBy = () => {}; w.HTMLElement.prototype.scrollIntoView = () => {}; }
});
try {
  const d = dom.window.document;
  assert.equal(d.querySelectorAll('.section-card').length, 15);
  assert.equal(d.querySelectorAll('.answer-disclosure').length, 16);
  let questions = 0;
  for (const h of d.querySelectorAll('.section-card h3')) {
    if (!/^(Example|Investigation|Sample)\b/.test(h.textContent)) continue;
    questions++;
    const block = [];
    for (let n = h.nextElementSibling; n && n.tagName !== 'H3'; n = n.nextElementSibling) block.push(n);
    const text = block.map(n => n.textContent).join(' ');
    const figures = block.flatMap(n => n.tagName === 'FIGURE' ? [n] : [...n.querySelectorAll('figure')]);
    assert.ok(figures.length || /(?:angle graph|two red bars|ray diagram immediately) above/.test(text), h.textContent + ' needs a visual or an explicit reference');
    if (!h.textContent.startsWith('Investigation 7-1B')) {
      assert.ok(block.some(n => n.classList.contains('answer-disclosure')), h.textContent + ' keeps its worked answer');
    }
  }
  assert.equal(questions, 17);
  const added = [...d.querySelectorAll('.example-visual')];
  assert.equal(added.length, 10);
  for (const figure of added) {
    assert.equal(figure.tabIndex, 0, 'Wide diagrams support keyboard scrolling');
    assert.match(figure.textContent, /AI-authored model/);
    assert.equal(figure.closest('details').open, false, 'Solution visuals start hidden');
    const img = figure.querySelector('img');
    assert.ok(img.alt.length > 60);
    assert.match(img.src, /^data:image\/svg\+xml;base64,/);
    const xml = Buffer.from(img.src.split(',')[1], 'base64').toString();
    const svg = new JSDOM(xml, {contentType: 'image/svg+xml'});
    assert.ok(svg.window.document.querySelector('title'));
    assert.ok(svg.window.document.querySelector('desc'));
    assert.equal(svg.window.document.querySelectorAll('image,script').length, 0);
    svg.window.close();
  }
  assert.ok([...d.images].every(img => img.src.startsWith('data:image/')), 'All lesson figures work offline');
  assert.ok(!/\b[A-Z_]+_FIGURE(?:S)?\b/.test(d.body.textContent), 'No unresolved placement markers');
  const answer = added.find(f => f.classList.contains('lens-screen-example')).closest('details');
  answer.open = true;
  for (const mode of ['simple', 'slides', 'study']) {
    d.querySelector('.mode-control [data-mode="' + mode + '"]').click();
    assert.equal(d.body.dataset.mode, mode);
    assert.ok(answer.open, 'Switching modes preserves the chosen answer disclosure');
    assert.equal(d.querySelectorAll('.example-visual').length, 10);
  }
  for (const anchor of d.querySelectorAll('a[href^="#"]')) {
    assert.ok(d.getElementById(anchor.getAttribute('href').slice(1)), 'Valid in-page navigation');
  }
  assert.deepEqual(errors, []);
  console.log('Passed: all 17 optics example/investigation sections have visuals or explicit diagram references; 10 accessible offline SVGs, 16 hidden solutions, links, and all reading modes.');
} finally { dom.window.close(); }
