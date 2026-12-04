// Build first: node tests/t12-pages.mjs. Counts follow the current knowledge base, not a frozen forecast.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { runInNewContext } from 'node:vm';
import { parse } from 'parse5';
import { uiWording } from '../src/lib/presentation.mjs';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { changesFeed, predictionLedger, carrierConflicts } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
// An isolated output directory avoids concurrent P1–P3 builds erasing dist mid-test.
const dist = process.env.P4_DIST ?? fileURLToPath(new URL('../dist/', import.meta.url));
const page = (route) => parse(readFileSync(join(dist, route, 'index.html'), 'utf8'));
const attr = (node, name) => node.attrs?.find((a) => a.name === name)?.value;
const all = (node, predicate) => [...(predicate(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, predicate))];
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const tags = (node, name) => all(node, (n) => n.tagName === name);
const has = (node, key) => attr(node, key) !== undefined;

test('P4 dist：变化流默认至多 10 条，其余可展开且没有丢记录', () => {
  const feed = all(page('panel'), (n) => has(n, 'data-changes-feed'))[0];
  assert.ok(feed);
  assert.match(text(feed), /本周变化/);
  assert.match(text(feed), /28 天窗口/);
  const rows = all(feed, (n) => has(n, 'data-feed-item'));
  const rest = tags(feed, 'details')[0];
  const expected = changesFeed(kb);
  assert.equal(rows.length, expected.length);
  const hiddenRows = rest ? all(rest, (n) => has(n, 'data-feed-item')).length : 0;
  assert.equal(rows.length - hiddenRows, Math.min(10, expected.length));
  if (rest) {
    assert.equal(attr(rest, 'open'), undefined);
    assert.match(text(tags(rest, 'summary')[0]), new RegExp(`展开其余 ${expected.length - 10} 条`));
  }
  for (const row of rows) {
    assert.ok(tags(row, 'time').length);
    assert.ok(tags(row, 'a').length);
    assert.match(text(row), /来源/);
    assert.match(text(row), /主张性质/);
    assert.match(text(row), /阶段变动候选|立即复核|指标|变更|首次补录|本周未取/);
  }
  assert.ok(all(feed, (n) => has(n, 'data-ev')).length);
});

test('P4 dist：五类预测与实际同列、空节点提示、原文条件及质量冲突数', () => {
  const doc = page('progress');
  const section = all(doc, (n) => attr(n, 'aria-labelledby') === 'prediction-heading')[0];
  assert.ok(section);
  assert.match(text(section), /预测与实际/);
  const ledger = predictionLedger(kb);
  const groups = all(section, (n) => has(n, 'data-prediction-group'));
  assert.equal(groups.length, 5);
  assert.deepEqual(groups.map((g) => Number(attr(g, 'data-count'))), ledger.map((g) => g.entries.length));
  // Real data currently has no due nodes; do not invent a hit or a deviation to fill the panel.
  if (!ledger[0].entries.length) assert.match(text(groups[0]), /暂无到期节点/);
  assert.equal(tags(section, 'details').length, 0, 'All five groups must be exposed equally.');
  for (const item of ledger[4].entries) assert.ok(text(groups[4]).includes(item.text.replace(/【(事实|推断|共识|计算|假设)】/g, '$1')));
  assert.match(text(groups[3]), /论点被否定/);
  const quality = all(doc, (n) => has(n, 'data-carrier-conflicts'))[0];
  assert.match(text(quality), /载体格与章程冲突数/);
  assert.match(text(quality), /目标 0/);
  assert.equal(Number(attr(quality, 'data-carrier-conflicts')), carrierConflicts(kb).length);
});

test('P4 dist：两页风险块五句与设计展示措辞一致；术语来自知识库', () => {
  const design = readFileSync(new URL('../../docs/2026-10-10-semiconstocks-benchmark.md', import.meta.url), 'utf8');
  const notes = design.match(/\| 风险提示块 \|[^\n]*五句固定边界（([^）]+)）/)[1].split('；');
  for (const route of ['panel', 'brief']) {
    const block = all(page(route), (n) => has(n, 'data-risk-notes'))[0];
    assert.ok(block);
    assert.deepEqual(tags(block, 'li').map(text), notes.map(uiWording));
  }
  for (const route of ['panel', 'progress']) {
    const glossary = all(page(route), (n) => attr(n, 'class') === 'glossary')[0];
    assert.ok(glossary);
    assert.equal(attr(glossary, 'open'), undefined);
    assert.deepEqual(tags(glossary, 'dt').map(text), kb.glossary.map((g) => uiWording(g.term)));
    if (!kb.glossary.length) assert.match(text(glossary), /术语表未填/);
  }
});

test('P4 dist：新标记只在有效上次访问之后显示，受限存储不阻断；静态过期提示可更新', () => {
  const script = tags(page('panel'), 'script').map(text).find((s) => s.includes('kb-panel-read-at'));
  assert.ok(script);
  function visit(previous, blocked = false, scanDate = '2026-09-20') {
    const dot = { hidden: true }, notice = { hidden: true, textContent: '' };
    const item = { dataset: { changeDate: '2026-10-10' }, querySelector: () => dot };
    let saved;
    class Clock extends Date {
      constructor(...args) { super(...(args.length ? args : ['2026-10-10T12:00:00Z'])); }
    }
    const feed = { dataset: { scanDate }, querySelector: () => notice, querySelectorAll: () => [item] };
    runInNewContext(script, { Date: Clock, document: { querySelector: () => feed }, localStorage: {
      getItem() { if (blocked) throw new Error('Storage disabled'); return previous; },
      setItem(key, value) { saved = [key, value]; },
    } });
    return { dot, notice, saved };
  }
  assert.equal(visit('2026-10-09T12:00:00Z').dot.hidden, false);
  assert.equal(visit('2026-10-10T01:00:00Z').dot.hidden, true);
  assert.equal(visit(null).dot.hidden, true);
  assert.equal(visit('invalid').dot.hidden, true);
  assert.equal(visit(null, true).dot.hidden, true);
  assert.equal(visit(null).saved[0], 'kb-panel-read-at');
  assert.match(visit(null).notice.textContent, /本周扫描未更新（20 天）/);
  assert.equal(visit(null, false, '2026-09-30').notice.hidden, true);
  assert.equal(visit(null, false, '').notice.hidden, true);
});

test('P4 dist：页面无交易指令词、价格表现徽章或确信用词', () => {
  // The source scan says an unverified DDR5 price increase. Its display uses 价格上升幅度;
  // qualification/source stay intact, and source Markdown is never rewritten.
  for (const route of ['panel', 'progress', 'brief']) {
    const main = tags(page(route), 'main')[0];
    const visibleText = (node) => ['script', 'style'].includes(node.tagName) ? '' : node.value ?? (node.childNodes ?? []).map(visibleText).join('');
    const violations = visibleText(main).match(/.{0,35}(买入|卖出|涨幅|确信度|翻转).{0,35}/g) ?? [];
    assert.deepEqual(violations, [], route);
  }
});
