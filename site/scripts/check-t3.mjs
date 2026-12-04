// Run after npm run build. DOM checks do not replace mobile browser geometry checks.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'parse5';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { targets, targetCard, recentChanges } from '../src/lib/views.ts';

import { uiWording } from '../src/lib/presentation.mjs';
const kb = loadKnowledgeBase();
const read = (path) => readFileSync(new URL(`../${path}`, import.meta.url), 'utf8');
const attr = (node, name) => node.attrs?.find((a) => a.name === name)?.value;
const hasClass = (node, name) => (attr(node, 'class') ?? '').split(/\s+/).includes(name);
const all = (node, predicate) => [ ...(predicate(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, predicate)) ];
const tag = (node, name) => all(node, (n) => n.tagName === name);
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const page = (route) => parse(read(`dist/${route}index.html`));

const targetPage = page('targets/');
const matrix = all(targetPage, (n) => hasClass(n, 'market-matrix'))[0];
const cards = targets(kb).map((t) => targetCard(t, kb));
const markets = [...new Set(cards.flatMap((c) => c.markets))].sort();
const marketRows = all(matrix, (n) => attr(n, 'data-market-row') !== undefined);
assert.deepEqual(marketRows.map((row) => attr(row, 'data-market-row')), markets);
for (const row of marketRows) {
  const market = attr(row, 'data-market-row');
  const expected = cards.filter((card) => card.markets.includes(market)).flatMap((card) => card.constraints.map((c) => [c.id, card.key].join(':'))).sort();
  const actual = tag(row, 'td').flatMap((cell) => all(cell, (n) => attr(n, 'data-matrix-company') !== undefined).map((n) => [attr(cell, 'data-column'), attr(n, 'data-key')].join(':'))).sort();
  assert.deepEqual(actual, expected);
}

const progress = page('progress/');
const tables = all(progress, (n) => hasClass(n, 'jobs-table'));
const jobRows = (table) => tag(tag(table, 'tbody')[0], 'tr');
assert.equal(jobRows(tables[0]).length, Math.min(15, kb.jobs.length));
const older = all(progress, (n) => hasClass(n, 'older-jobs'));
assert.equal(older.length, kb.jobs.length > 15 ? 1 : 0);
if (older.length) {
  assert.equal(attr(older[0], 'open'), undefined);
  assert.equal(jobRows(tag(older[0], 'table')[0]).length, kb.jobs.length - 15);
}
assert.deepEqual(tables.flatMap(jobRows).map((row) => text(tag(row, 'th')[0])), kb.jobs.map((job) => job.name || '未填'));
const changes = tag(all(progress, (n) => hasClass(n, 'change-list'))[0], 'li');
assert.equal(changes.length, recentChanges(kb).length);
for (const [index, item] of changes.entries()) {
  const change = recentChanges(kb)[index];
  assert.equal(text(tag(item, 'time')[0]), change.date);
  assert.equal(text(tag(item, 'p')[0]), uiWording(change.text || '未填'));
  assert.ok(Array.from(change.text).length <= 100);
  assert.equal(attr(tag(item, 'a')[0], 'href'), change.href);
  assert.ok(all(page(`c/${change.id}/`), (n) => attr(n, 'id') === '变更日志').length);
}
const rows = all(page('atlas/'), (n) => attr(n, 'data-map-row') !== undefined);
assert.equal(rows.length, kb.entries.length);
for (const row of rows) {
  const link = tag(row, 'a')[0];
  assert.equal(attr(link, 'href'), '/c/' + attr(row, 'data-map-row') + '/');
  assert.equal(attr(link, 'onclick'), undefined);
}
const css = read('src/styles/global.css');
assert.match(css, /\.table-scroll\s*\{[^}]*overflow-x:\s*auto/);
assert.match(css, /\.ledger\s*\{[^}]*min-width:\s*1550px/);
assert.match(css, /\.ledger tr > :first-child\s*\{[^}]*position:\s*sticky;\s*left:\s*0/);
console.log('T3 DOM 检查通过：标的市场矩阵、任务折叠、日志与图谱档案直链；移动实际几何需浏览器复核。');
