// Build first. K2 snapshots predate the 17 candidate evaluations: use live KB data.
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { parse } from 'parse5';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { currentCount, levelMatrix, rotationCards, ROTATION_TRIGGERS, upcoming } from '../src/lib/views.ts';
import { uiWording } from '../src/lib/presentation.mjs';
import { rotationWording } from '../src/lib/rotation.ts';
import config from '../astro.config.mjs';

const kb = loadKnowledgeBase();
const html = readFileSync(new URL('../dist/rotation/index.html', import.meta.url), 'utf8');
const doc = parse(html);
const attr = (node, key) => node.attrs?.find((a) => a.name === key)?.value;
const all = (node, fn) => [...(fn(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((n) => all(n, fn))];
const tagged = (node, key) => all(node, (n) => attr(n, key) !== undefined);
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const cards = tagged(doc, 'data-rotation-card');
const views = rotationCards(kb);
const scope = uiWording('卡按周期位置分组，位置来自档案阶段与供需状态；未来时间窗是待检验的条件假设，尚未做样本外检验；不含买卖建议。');

test('P3 五卡：成员、计数、颜色、研究触发和下一站与视图一致', () => {
  assert.equal(cards.length, 5);
  for (const [index, card] of cards.entries()) {
    const view = views[index];
    assert.equal(attr(card, 'data-rotation-card'), view.label);
    assert.equal(text(tagged(card, 'data-member-count')[0]), String(view.count));
    assert.equal(attr(card, 'style'), `--card-color: var(--s${4 - index})`);
    const members = tagged(card, 'data-rotation-member').map((n) => attr(n, 'data-rotation-member'));
    assert.deepEqual(members.sort(), view.members.map((e) => e.id).sort());
    assert.equal(members.length, view.count);
    assert.ok(text(tagged(card, 'data-research-trigger')[0]).includes(ROTATION_TRIGGERS[view.label]));
    assert.ok(text(card).includes('下一站 【推断】'));
    assert.ok(text(card).includes(rotationWording(view.nextStop.text)));
    assert.deepEqual(tagged(card, 'data-next-entry').map((n) => attr(n, 'data-next-entry')), view.nextStop.entries.map((e) => e.id));
    for (const next of tagged(card, 'data-next-entry')) {
      const dossier = kb.constraints.find((c) => c.id === attr(next, 'data-next-entry'));
      assert.ok(text(next).includes(`constraints/${dossier.slug}.md`));
    }
    if (['共识顶', '确认中', '接下来'].includes(view.label)) {
      assert.equal(tagged(card, 'data-entry-window').length, view.count);
    }
  }
  assert.deepEqual(tagged(cards[3], 'data-rotation-member').map((n) => attr(n, 'data-rotation-member')), views[3].members.map((e) => e.id));
  const longSection = all(cards[2], (n) => attr(n, 'class') === 'rotation-long-stay')[0];
  assert.ok(text(longSection).includes('技术或生态垄断，可长期停留'));
  assert.deepEqual(tagged(longSection, 'data-rotation-member').map((n) => attr(n, 'data-rotation-member')), views[2].longStay.map((e) => e.id));
});

test('P3 当前标签总数等于共识顶加确认中，不再混同产业汇报事实', () => {
  const count = Number(text(tagged(cards[1], 'data-member-count')[0])) + Number(text(tagged(cards[2], 'data-member-count')[0]));
  const brief = parse(readFileSync(new URL('../dist/brief/index.html', import.meta.url), 'utf8'));
  assert.equal(count, currentCount(kb));
  assert.equal(all(brief, (n) => attr(n, 'data-brief-table') === 'conclusion').length, 0);
  assert.equal(tagged(brief, 'data-brief-id').length, kb.entries.length);
  assert.equal(text(tagged(doc, 'data-rotation-current')[0]), String(count));
});

test('P3 候选：账本全部行加 C 级附录、无代码、评估链接和脚注', () => {
  const source = readFileSync(new URL('../../reviews/_candidates.md', import.meta.url), 'utf8');
  const ledgerRows = source.split('\n').filter((line) => /^\|/.test(line) && !/^\|\s*(候选\s*\||[-:]+)/.test(line));
  const candidates = tagged(cards[4], 'data-candidate-entry');
  // K2 count intentionally counts registered C entries only; evaluations have a separate count.
  assert.equal(candidates.length, ledgerRows.length + upcoming(kb).appendix.length);
  assert.equal(candidates.length, views[4].count + views[4].evaluationCount);
  assert.equal(all(cards[4], (n) => n.tagName === 'code').length, 0);
  for (const [i, node] of candidates.entries()) {
    const expected = [...views[4].entries, ...views[4].evaluations][i];
    for (const field of ['name', 'level', 'layer', 'status']) assert.ok(text(node).includes(expected[field]));
    const links = all(node, (n) => n.tagName === 'a');
    assert.equal(links.length, 1);
    assert.equal(attr(links[0], 'href'), expected.href);
  }
  const footnote = all(doc, (n) => n.tagName === 'a' && text(n) === '仅为已登记候选的计数，另见候选评估')[0];
  assert.equal(attr(footnote, 'href'), '/reviews/');
  assert.ok(existsSync(new URL('../dist/reviews/index.html', import.meta.url)));
  for (const node of candidates) {
    const href = attr(all(node, (n) => n.tagName === 'a')[0], 'href');
    assert.ok(existsSync(new URL(`../dist${href}index.html`, import.meta.url)), href);
  }
});

test('P3 层级矩阵：六行位置句、三组条目、回溯起点与迁移原文', () => {
  const rows = tagged(doc, 'data-matrix-level');
  assert.equal(rows.length, 6);
  for (const [i, row] of rows.entries()) {
    const expected = levelMatrix(kb)[i];
    assert.equal(attr(row, 'data-matrix-level'), expected.level);
    assert.equal(text(tagged(row, 'data-level-position')[0]), expected.position);
    assert.ok(text(row).includes(`紧张起点（按公开事件倒推）：${expected.tightSince ?? '不详'}`));
    assert.ok(text(row).includes(`若本层缓解 → 【推断】${rotationWording(expected.next)}`));
    for (const [j, col] of tagged(row, 'data-matrix-column').entries()) {
      const entries = [expected.current, expected.upcoming, expected.relief][j];
      assert.deepEqual(tagged(col, 'data-matrix-entry').map((n) => attr(n, 'data-matrix-entry')), entries.map((e) => e.id));
      if (j === 0) assert.deepEqual(all(col, (n) => n.tagName === 'code').map((n) => text(n).trim()), entries.flatMap((e) => e.tickers.map((t) => t.ticker)));
      else for (const entry of entries) assert.ok(text(col).includes(rotationWording(entry.windowText)));
    }
  }
});

test('P3 缓解时间轴：档案行数和 2026Q4—2032Q4 季度轴', () => {
  assert.deepEqual(tagged(doc, 'data-constraint').map((n) => attr(n, 'data-constraint')).sort(), kb.constraints.filter((c) => c.reliefQuarters).map((c) => c.id).sort());
  const head = all(doc, (n) => attr(n, 'class') === 'timeline-row timeline-head')[0];
  const grid = all(head, (n) => attr(n, 'class') === 'quarter-grid')[0];
  const quarters = all(grid, (n) => n.tagName === 'span').map(text);
  assert.equal(quarters.length, 25);
  assert.equal(quarters[0], '2026Q4');
  assert.equal(quarters.at(-1), '2032Q4');
});

test('P3 文案禁词与迁移路由', () => {
  assert.equal(text(tagged(doc, 'data-rotation-scope')[0]), scope);
  const method = tagged(doc, 'data-rotation-method')[0];
  assert.match(text(method), /阶段分组不代表已检验的迁移顺序/);
  for (const link of all(method, (n) => n.tagName === 'a')) {
    assert.ok(existsSync(new URL(`../dist${attr(link, 'href')}index.html`, import.meta.url)));
  }
  const scanned = html;
  for (const word of ['买入', '卖出', '加仓', '减仓', '目标价', '入场', '确信度', '胜率', '赔率', '概率', '涨幅', '收益率', '数倍股', '持仓', '仓位', '已完成', '进行中', '正在兴起', '机构入场', '消化涨幅', '最佳时机', '拿租者', '观察窗', '回溯推断']) assert.ok(!scanned.includes(word), word);
  assert.ok(text(doc).includes('外部常见的『存储 → 光模块 → CPO』三阶段说法在本页对应各卡成员的周期位置，本页不作资金位置判断'));
  assert.deepEqual(config.redirects['/migration/'], { destination: '/rotation/', status: 301 });
  assert.equal(existsSync(new URL('../src/pages/migration.astro', import.meta.url)), false);
  assert.equal(existsSync(new URL('../dist/migration/index.html', import.meta.url)), false);
});
