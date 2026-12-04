import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { parse } from 'parse5';
import { loadKnowledgeBase, loadBottleneckBrief } from '../src/lib/load.ts';
import { presentationDeck } from '../src/lib/slide-deck.ts';
import { uiWording } from '../src/lib/presentation.mjs';
const attr = (n, key) => n.attrs?.find(a => a.name === key)?.value;
const all = (n, fn) => [...(fn(n) ? [n] : []), ...(n.childNodes ?? []).flatMap(c => all(c, fn))];
const text = n => n.value ?? (n.childNodes ?? []).map(text).join('');
const marked = (n, key) => all(n, x => attr(x, key) !== undefined);
const tag = (n, name) => all(n, x => x.tagName === name);
const cls = (n, name) => all(n, x => (attr(x, 'class') || '').split(' ').includes(name));
import { bottleneckBrief } from '../src/lib/bottleneck-brief.ts';
const research = bottleneckBrief(loadBottleneckBrief());
const html = readFileSync(new URL('../dist/brief/slides/index.html', import.meta.url), 'utf8');
const doc = parse(html), kb = loadKnowledgeBase(), deck = presentationDeck(kb);

test('P16页面：2027研究在前，原全景及全部卡点完整，无需脚本也可顺序阅读', () => {
  const slides = marked(doc, 'data-deck-slide');
  assert.deepEqual(slides.map(s => attr(s, 'data-slide-id')), [...research.map(s => s.id), ...deck.ids]);
  assert.equal(marked(slides.find(s => attr(s, 'data-slide-id') === 'overview'), 'data-deck-layer').length, 17);
  assert.equal(slides.filter(s => attr(s, 'data-card-filed') === 'false').length, 24);
  assert.ok(slides.every(s => attr(s, 'hidden') === undefined));
  const ids = all(doc, n => attr(n, 'id')).map(n => attr(n, 'id'));
  assert.equal(ids.length, new Set(ids).size);
  for (const id of deck.ids) assert.ok(ids.includes(id));
});

test('P16页面：每个卡点机制、公司与阶段精确来自现有Markdown', () => {
  const slides = marked(doc, 'data-deck-slide').filter(s => attr(s, 'data-card-filed') !== undefined);
  for (const [i, slide] of slides.entries()) {
    const card = deck.cards[i];
    assert.equal(text(tag(slide, 'h2')[0]), uiWording(card.name));
    assert.ok(text(slide).includes(uiWording(card.mechanism)), card.id);
    assert.equal(text(marked(slide, 'data-stage-headline')[0]), uiWording(card.stageHeadline));
    const companies = marked(slide, 'data-deck-company');
    assert.deepEqual(companies.map(n => text(tag(n, 'strong')[0])), card.companies.map(c => uiWording(c.name)));
    assert.deepEqual(companies.map(n => text(cls(n, 'carrier-code')[0])), card.companies.map(c => uiWording(c.code)));
    assert.equal(all(slide, n => attr(n, 'aria-current') === 'step').length, card.stage === '待定' ? 0 : 1);
    assert.ok(text(slide).includes(uiWording(card.trigger)));
    assert.ok(text(slide).includes(uiWording(card.reverse)));
    if (!card.filed) assert.match(text(slide), /登记假设，未核验/);
  }
});

test('P16页面：目录可搜索全部公司，原文/入口/脚本均存在', () => {
  assert.equal(marked(doc, 'data-outline-card').length, 84);
  const hrefs = tag(doc, 'a').map(a => attr(a, 'href'));
  for (const card of deck.cards) assert.ok(hrefs.includes(card.source));
  for (const href of hrefs.filter(h => h?.startsWith('/') && !h.includes('?'))) {
    assert.ok(existsSync(new URL(`../dist${href}index.html`, import.meta.url)), href);
  }
  for (const id of ['deck-prev','deck-next','deck-fullscreen','deck-print','deck-outline-open','deck-notes-open']) {
    assert.equal(all(doc, n => attr(n, 'id') === id)[0].tagName, 'button');
  }
  for (const script of tag(doc, 'script').filter(n => attr(n, 'src'))) {
    assert.ok(existsSync(new URL(`../dist${attr(script, 'src')}`, import.meta.url)));
  }
  const brief = readFileSync(new URL('../dist/brief/index.html', import.meta.url), 'utf8');
  assert.ok(brief.includes('href="/brief/slides/"'));
});

test('2027专题页正文、来源及目录来自Markdown，原卡点目录数不变', () => {
  const slides=marked(doc,'data-research-slide');
  assert.equal(slides.length,research.length);
  for (const [i,slide] of slides.entries()) {
    assert.equal(text(tag(slide,'h2')[0]),uiWording(research[i].title));
    const expected=text(parse(research[i].html));
    assert.equal(text(cls(slide,'research-slide-body')[0]),uiWording(expected));
    assert.ok(tag(slide,'a').some(a=>attr(a,'href')==='/reviews/2026-11-02-bottleneck-verdict/'));
  }
  const contents=cls(doc,'research-outline')[0];
  assert.deepEqual(tag(contents,'a').map(a=>attr(a,'data-goto')),research.map(s=>s.id));
});
