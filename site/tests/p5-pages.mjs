import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { parse } from 'parse5';
import { targetUiCheck } from '../scripts/target-ui-check.mjs';
import { all, attr, text } from '../scripts/check-dist.mjs';

const dist = fileURLToPath(new URL('../dist/', import.meta.url));
const page = (route) => parse(readFileSync(`${dist}${route}index.html`, 'utf8'));
const targets = page('targets/');
const run = targetUiCheck(targets, dist);
test('P5 dist：实际脚本读取环节参数、旧矩阵视图与隐藏载体锚点', () => {
  const filtered = run('?segment=05');
  assert.equal(filtered.segment, '05');
  assert.ok(filtered.count > 0 && filtered.count < run().count);
  assert.equal(filtered.keys.length, filtered.count);
  assert.equal(run('?view=market').view, 'view-market');
  assert.equal(run('?segment=invalid').segment, '');
  for (const ticker of ['2330.TW', 'ASML']) {
    const anchor = all(targets, (n) => attr(n, 'id') === ticker)[0];
    let card = anchor;
    while (card && attr(card, 'data-target-card') === undefined) card = card.parentNode;
    const result = run('?segment=05&view=market', `#${ticker}`);
    assert.equal(result.scrolled, attr(card, 'data-key'));
    assert.ok(result.keys.includes(result.scrolled));
    assert.equal(result.view, 'view-cards');
  }
  assert.doesNotThrow(() => run('', '#%E0%A4%A'));
});
test('P5 dist：风险块位置与三页术语行来自真实正文布局', () => {
  for (const route of ['atlas/', 'targets/', 'rotation/']) {
    const doc = page(route), glossary = all(doc, (n) => attr(n, 'class') === 'glossary');
    assert.equal(glossary.length, 1);
    assert.ok(all(glossary[0], (n) => n.tagName === 'dt').length >= 25);
  }
  const children = (node) => (node.childNodes ?? []).filter((n) => n.tagName && !['script', 'style'].includes(n.tagName));
  const home = all(page('atlas/'), (n) => attr(n, 'class') === 'bottleneck-map')[0];
  assert.notEqual(attr(children(home).at(-1), 'data-risk-notes'), undefined);
  const brief = all(page('brief/'), (n) => (attr(n, 'class') ?? '').split(' ').includes('brief-report'))[0];
  assert.notEqual(attr(children(brief).at(-1), 'data-risk-notes'), undefined);
  const main = all(targets, (n) => n.tagName === 'main')[0];
  assert.notEqual(attr(children(main)[1], 'data-risk-notes'), undefined);
  assert.equal(text(all(page('atlas/'), (n) => n.tagName === 'h1')[0]), '瓶颈图谱');
});
