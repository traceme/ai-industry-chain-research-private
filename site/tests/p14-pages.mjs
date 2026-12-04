import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { parse } from 'parse5';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { indicatorSummary } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
const attr = (node, key) => node.attrs?.find((a) => a.name === key)?.value;
const all = (node, predicate) => [...(predicate(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, predicate))];
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const page = (route) => parse(readFileSync(new URL(`../dist/${route}index.html`, import.meta.url), 'utf8'));

test('P14：进度页同时显示当前清单计数与明确标识的历史快照', () => {
  const doc = page('progress/');
  const nodes = all(doc, (node) => attr(node, 'data-indicator-summary') !== undefined);
  assert.equal(nodes.length, 1);
  const expected = indicatorSummary(kb);
  assert.equal(Number(attr(nodes[0], 'data-indicator-total')), expected.total);
  const values = all(nodes[0], (node) => attr(node, 'data-indicator-status') !== undefined);
  assert.deepEqual(values.map((node) => ({ status: attr(node, 'data-indicator-status'), count: Number(attr(node, 'data-count')) })), expected.statuses);
  assert.match(text(doc), /最近复盘快照/);
  assert.match(text(doc), /可能早于当前清单/);
  assert.match(text(doc), /不代表本周全部重新取数/);
});

test('P14：图谱、汇报观察清单、进度和标的共用相同状态与真实链接', () => {
  let baseline;
  for (const route of ['atlas/', 'brief/', 'progress/', 'targets/']) {
    const nodes = all(page(route), (node) => attr(node, 'data-current-status') !== undefined);
    assert.equal(nodes.length, 1, route);
    const current = nodes[0];
    assert.equal(attr(current, 'data-status-date'), kb.currentStatus.updated);
    const groups = all(current, (node) => attr(node, 'data-status-group') !== undefined);
    assert.deepEqual(groups.map((g) => attr(g, 'data-status-group')), kb.currentStatus.groups.map((g) => g.title));
    const content = text(current).replace(/\s+/g, ' ').trim();
    if (baseline) assert.equal(content, baseline, route);
    else baseline = content;
    for (const link of all(current, (node) => node.tagName === 'a')) {
      const href = attr(link, 'href');
      if (!href.startsWith('/')) continue;
      const [target, fragment] = href.split('#');
      assert.ok(existsSync(new URL(`../dist${target}index.html`, import.meta.url)), href);
      if (fragment) assert.ok(all(page(target.slice(1)), (node) => attr(node, 'id') === decodeURIComponent(fragment)).length, href);
    }
    assert.match(content, /84登记、60卡点档案、22家公司档案/);
    assert.match(content, /不恢复估值任务/);
    assert.match(content, /本轮复核/);
  }
});

test('P14：新证据卡和现金核验页面可访问、保留边界说明', () => {
  const cards = page('signals/_focus-cards/');
  assert.equal(all(cards, (node) => node.tagName === 'h2' && /^C\d{2}/.test(text(node))).length, 9);
  const cash = text(page('signals/_valuation-readiness/'));
  for (const phrase of ['可计算', '条件估值', '缺少事实输入', '完整现金流—估值闭环仍未完成']) assert.ok(cash.includes(phrase));
});
