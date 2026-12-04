import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'parse5';
import { all, attr, text } from '../scripts/check-dist.mjs';
import { loadGuide } from '../src/lib/load-guide.ts';
const page = route => parse(readFileSync(new URL(`../dist/${route}index.html`, import.meta.url), 'utf8'));
const guide = loadGuide();
test('four primary destinations, one home thesis per case, one authoritative current valuation board', () => {
  for (const route of ['', 'compare/', 'compare/us/', 'evidence/', 'framework/', 'changes/', 'reviews/']) {
    const doc = page(route);
    const nav = all(doc, n => attr(n, 'aria-label') === '四个研究入口');
    assert.equal(nav.length, 1);
    assert.deepEqual(all(nav[0], n => n.tagName === 'a').map(n => attr(n, 'href')), ['/', '/compare/', '/changes/', '/evidence/']);
    assert.equal(all(doc, n => n.tagName === 'h1').length, 1);
  }
  assert.equal(all(page(''), n => attr(n, 'data-judgment') !== undefined).length, 3);
  assert.equal(all(page(''), n => attr(n, 'data-latest-values') !== undefined).length, 0);
  assert.equal(all(page('compare/'), n => attr(n, 'data-latest-values') !== undefined).length, 1);
  assert.equal(all(page('compare/us/'), n => attr(n, 'data-latest-values') !== undefined).length, 0);
  assert.doesNotMatch(text(page('')), /余量约18%|余量约5%|余量约6%/);
});
test('family discovery, current company prices and historical snapshot stay separate', () => {
  const comparison = page('compare/');
  assert.equal(all(comparison, n => attr(n, 'data-family') !== undefined).length, 5);
  const rows = all(comparison, n => attr(n, 'data-value') !== undefined);
  assert.deepEqual(rows.map(n => attr(n, 'data-value')), guide.companies.map(c => c.ticker));
  const us = page('compare/us/');
  for (const c of guide.values) {
    assert.ok(text(rows.find(n => attr(n, 'data-value') === c.ticker)).includes(c.price.toFixed(2)));
    const card = all(us, n => attr(n, 'id') === `company-${c.ticker}`)[0];
    assert.match(text(card), /2026-11-23/);
    assert.equal(attr(card, 'data-decision'), '价格等待');
  }
  const cards = all(us, n => attr(n, 'data-us-company') !== undefined);
  assert.equal(cards.length, 152);
  assert.equal(cards.filter(n => !attr(n, 'data-families')).length, 135);
  const history = all(us, n => attr(n, 'id') === 'old-scenarios')[0];
  assert.equal(history.tagName, 'details'); assert.equal(attr(history, 'open'), undefined);
  assert.equal(all(history, n => attr(n, 'data-revenue-cell') !== undefined).length, 11);
});
test('method questions and full legacy rules coexist; evidence and archives have clear destinations', () => {
  const method = page('framework/');
  for (const step of guide.steps) assert.equal(all(method, n => attr(n, 'id') === `question-${step.id}`).length, 1);
  assert.equal(all(method, n => attr(n, 'id') === 'full-framework').length, 1);
  assert.ok(all(page('evidence/'), n => attr(n, 'href') === '/brief/images/').length);
  assert.ok(all(page('reviews/'), n => attr(n, 'data-review') !== undefined).length > 20);
  assert.ok(all(page('changes/'), n => attr(n, 'data-change') === 'tollbooth').length);
});
