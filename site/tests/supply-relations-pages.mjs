import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'parse5';
import { all, attr } from '../scripts/check-dist.mjs';
import { loadKnowledgeBase } from '../src/lib/load.ts';
const kb = loadKnowledgeBase();
const page = route => parse(readFileSync(new URL(`../dist/${route}index.html`, import.meta.url), 'utf8'));
const relations = doc => all(doc, n => attr(n, 'data-relation') !== undefined);

test('所有卡点页只展示明确关联关系；无关系页不出现空面板', () => {
  for (const entry of kb.entries) {
    const doc = page(`c/${entry.id}/`);
    const expected = kb.supplyRelations.filter(r => r.ids.includes(entry.id));
    assert.deepEqual(relations(doc).map(n => attr(n, 'data-relation')), expected.map(r => r.id), entry.id);
    assert.equal(all(doc, n => attr(n, 'data-supply-relations') !== undefined).length, expected.length ? 1 : 0);
  }
});

test('首页、框架、轮动与账本可达，关系有可键盘展开的证据和有效卡点链接', () => {
  assert.ok(all(page(''), n => attr(n, 'data-supply-entry') !== undefined).length);
  const doc = page('rotation/');
  assert.equal(relations(doc).length, kb.supplyRelations.length);
  for (const node of relations(doc)) {
    assert.equal(node.tagName, 'details');
    assert.equal(all(node, n => n.tagName === 'summary').length, 1);
    assert.equal(all(node, n => n.tagName === 'dt').length, 4);
    const relation = kb.supplyRelations.find(r => r.id === attr(node, 'data-relation'));
    assert.deepEqual(all(node, n => n.tagName === 'a').map(n => attr(n, 'href')), relation.ids.map(id => `/c/${id}/`));
  }
  const framework = page('framework/');
  assert.ok(all(framework, n => attr(n, 'href') === '/rotation/#supply-relations').length);
  for (const route of ['signals/_supply-dependencies/', 'reviews/2026-10-26-caspa-insights-integration/']) {
    assert.ok(all(page(route), n => n.tagName === 'h1').length);
  }
});
