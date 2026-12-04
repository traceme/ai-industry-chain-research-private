// Built HTML acceptance tests: run by npm run build, after Pagefind/check-dist.
// No HTTP listener or browser service is needed.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'parse5';
import { runInNewContext } from 'node:vm';
import { uiWording } from '../src/lib/presentation.mjs';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { CHAIN_GROUPS, PANEL_CATEGORIES, quarterIndex } from '../src/lib/kb.ts';
import { TIMELINE_AXIS, panelCards, currentBinding, upcoming, expectedRelief, longStay, timelineRows, asOfQuarter, quarterLabel, briefKpis } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
const page = (route = '') => parse(readFileSync(new URL(`../dist/${route}index.html`, import.meta.url), 'utf8'));
const attr = (node, name) => node.attrs?.find((a) => a.name === name)?.value;
const all = (node, predicate) => [...(predicate(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, predicate))];
const tag = (node, name) => all(node, (n) => n.tagName === name);
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const cls = (node, name) => all(node, (n) => (attr(n, 'class') ?? '').split(/\s+/).includes(name));
const link = (node, href) => tag(node, 'a').some((a) => attr(a, 'href') === href);

test('P15 dist：汇报标题、覆盖统计与导航吻合真实知识库', () => {
  const doc = page('brief/');
  assert.equal(text(tag(doc, 'h1')[0]), kb.brief.title);
  assert.equal(all(doc, n => attr(n, 'data-industry-brief') !== undefined).length, 1);
  assert.match(text(cls(doc, 'brief-heading')[0]), /本次不作估值判断/);
  const kpis = all(doc, n => attr(n, 'data-brief-kpi'));
  assert.deepEqual(kpis.map(n => [attr(n, 'data-brief-kpi'), text(tag(n, 'strong')[0])]), briefKpis(kb).map(k => [k.id, String(k.value)]));
  assert.ok(link(cls(doc, 'footer')[0], '/evidence/'));
  assert.ok(link(page('evidence/'), '/brief/'));
  assert.deepEqual(tag(cls(doc, 'desktop-nav')[0], 'a').filter(a => attr(a, 'aria-current') === 'page').map(text), ['证据下钻']);
});

test('P15 dist：十节正文逐字保留、目录锚点完整且唯一', () => {
  const doc = page('brief/');
  const sections = all(doc, n => attr(n, 'data-brief-section'));
  assert.deepEqual(sections.map(n => attr(n, 'data-brief-section')), kb.brief.sections.map(s => s.title));
  const ids = all(doc, n => attr(n, 'id')).map(n => attr(n, 'id'));
  assert.equal(ids.length, new Set(ids).size);
  for (const [i, section] of sections.entries()) {
    assert.equal(text(cls(section, 'prose')[0]), uiWording(text(parse(kb.brief.sections[i].html))));
    assert.ok(link(cls(doc, 'brief-toc')[0], `#${kb.brief.sections[i].id}`));
    assert.ok(ids.includes(kb.brief.sections[i].id));
  }
  assert.equal(all(doc, n => attr(n, 'data-brief-table') === 'conclusion').length, 0);
});

test('P15 dist：全景全部17层，数量与地图链接来自对应原文', () => {
  const doc = page('brief/');
  const layers = all(doc, n => attr(n, 'data-layer-id'));
  assert.equal(layers.length, kb.segments.length);
  for (const layer of layers) {
    const id = attr(layer, 'data-layer-id');
    assert.equal(Number(attr(layer, 'data-register-count')), kb.entries.filter(e => e.segmentId === id).length);
    const map = kb.segments.find(s => s.id === id).map;
    if (map) assert.ok(link(layer, `/map/${map.slug}/`));
  }
  assert.match(text(cls(doc, 'industry-atlas')[0]), /登记与阶段标签不代表已证实短缺/);
});

test('P15 dist：84项附录逐一可追溯，未建档不伪造档案或已核事实', () => {
  const doc = page('brief/');
  const table = all(doc, n => attr(n, 'data-brief-table') === 'inventory')[0];
  const rows = tag(tag(table, 'tbody')[0], 'tr');
  assert.deepEqual(rows.map(n => attr(n, 'data-brief-id')), kb.entries.map(e => e.id));
  for (const [i, row] of rows.entries()) {
    const entry = kb.entries[i];
    assert.equal(tag(row, 'td').length, 4);
    assert.ok(link(row, entry.dossier ? `/c/${entry.id}/` : '/ledger/'));
    assert.match(text(row), entry.dossier ? /证据以原文日期与范围为准/ : /登记假设，未核验/);
    assert.deepEqual(tag(row, 'td').map(n => attr(n, 'data-label')), ['层', '机制标签', '供需标签', '证据范围']);
  }
  assert.equal(rows.filter(row => text(row).includes('登记假设，未核验')).length, kb.entries.filter(e => !e.dossier).length);
});

test('P15 dist：来源有日期/性质/限度，时间线与条件迁移保留反证', () => {
  const doc = page('brief/');
  const section = title => all(doc, n => attr(n, 'data-brief-section') === title)[0];
  const sources = tag(section('主要来源与口径'), 'a').filter(n => /^S\d{2}/.test(text(n)));
  assert.equal(sources.length, 11);
  assert.ok(sources.every(n => attr(n, 'href').startsWith('https://')));
  assert.match(text(section('主要来源与口径')), /2025-09-18/);
  assert.match(text(section('主要来源与口径')), /不当当前版本规格或独立实测/);
  const clocks = tag(section('轮动节奏：四条时间线'), 'table');
  assert.equal(tag(tag(clocks[0], 'tbody')[0], 'tr').length, 4);
  assert.match(text(section('轮动节奏：四条时间线')), /不能组合成统一轮动日历/);
  const paths = tag(tag(section('五条条件迁移路径'), 'tbody')[0], 'tr');
  assert.equal(paths.length, 5);
  assert.ok(paths.every(row => tag(row, 'td').length === 4));
});

test('P15 dist：所有正文表格有字段标签与表头语义，页面保留打印布局', () => {
  const doc = page('brief/');
  for (const prose of cls(doc, 'brief-prose')) for (const table of tag(prose, 'table')) {
    const headers = tag(tag(table, 'thead')[0], 'th').map(text);
    for (const row of tag(tag(table, 'tbody')[0], 'tr')) assert.deepEqual(tag(row, 'td').map(n => attr(n, 'data-label')), headers);
    assert.ok(tag(tag(table, 'thead')[0], 'th').every(n => attr(n, 'scope') === 'col'));
  }
  const css = tag(doc, 'link').filter(n => attr(n, 'rel') === 'stylesheet').map(n => readFileSync(new URL(`../dist${attr(n, 'href')}`, import.meta.url), 'utf8')).join('') + tag(doc, 'style').map(text).join('');
  assert.match(css, /table-layout:fixed/);
  assert.match(css, /@media print/);
  assert.match(css, /table-header-group/);
});

test('P15 dist：打印按钮实际调用，打印展开附录并恢复原状态', () => {
  const doc = page('brief/');
  assert.equal(text(all(doc, n => attr(n, 'id') === 'brief-print')[0]), '打印 / 存为 PDF');
  const script = tag(doc, 'script').map(text).find(s => s.includes("getElementById('brief-print')"));
  const details = [{open:false}, {open:true}], events = {}; let click, printed = 0;
  runInNewContext(script, {
    document: {getElementById: () => ({addEventListener: (_, fn) => click = fn}), querySelectorAll: () => details},
    window: {print: () => printed++, addEventListener: (type, fn) => events[type] = fn},
  });
  click(); assert.equal(printed, 1);
  events.beforeprint(); assert.ok(details.every(n => n.open));
  events.afterprint(); assert.deepEqual(details.map(n => n.open), [false, true]);
});

test('P15 dist：手机目录折叠，切换桌面宽度时重新展开', () => {
  const doc = page('brief/');
  const script = tag(doc, 'script').map(text).find(s => s.includes('tocNavigation'));
  const toc = {open:true}; let change;
  runInNewContext(script, {
    document: {querySelector: () => toc},
    window: {matchMedia: () => ({matches:true, addEventListener: (_, fn) => change = fn})},
  });
  assert.equal(toc.open, false);
  change({matches:false}); assert.equal(toc.open, true);
  change({matches:true}); assert.equal(toc.open, false);
});

test('T5 dist：演化页和档案截至线使用对应季度网格列', () => {
  const rows = timelineRows(kb);
  const first = quarterIndex(TIMELINE_AXIS[0]), last = quarterIndex(TIMELINE_AXIS[1]);
  const routes = ['timeline/', ...rows.map((row) => `c/${row.entry.id}/`)];
  for (const route of routes) {
    const tracks = cls(page(route), 'evolution-track');
    assert.ok(tracks.length, route);
    for (const track of tracks) {
      const id = attr(track, 'aria-label').split(' ')[0];
      const row = rows.find((r) => r.entry.id === id);
      assert.ok(row, `${route}: ${id}`);
      const markers = cls(track, 'evolution-asof');
      const visible = row.asOf !== null && row.asOf >= first && row.asOf <= last;
      assert.equal(markers.length, visible ? 1 : 0, `${route}: ${id}`);
      if (visible) assert.equal(attr(markers[0], 'style'), `grid-column: ${row.asOf - first + 1} / span 1`, `${route}: ${id}`);
    }
  }
});

test('T5 dist：演化 KPI、三栏标题、44 季度与全部登记演化行、双端导航', () => {
  const doc = page('timeline/');
  const kpi = (key) => text(tag(all(doc, (n) => attr(n, 'data-kpi') === key)[0], 'strong')[0]);
  assert.equal(kpi('current'), String(currentBinding(kb).length));
  assert.equal(kpi('upcoming'), String(upcoming(kb).entries.length));
  assert.equal(kpi('relief'), String(expectedRelief(kb).length));
  assert.equal(kpi('history'), `${kb.constraints.filter((c) => c.history.length).length} / ${kb.constraints.length}`);
  assert.equal(kpi('asof'), asOfQuarter(kb) === null ? '未知' : quarterLabel(asOfQuarter(kb)));
  for (const heading of ['当前卡点', '接下来的卡点', '预计进入供给响应', '阶段演化图']) assert.ok(tag(doc, 'h2').some((h) => text(h) === heading));
  const rows = all(doc, (n) => attr(n, 'data-evolution-row'));
  assert.equal(rows.length, kb.register.length);
  assert.deepEqual(rows.map((r) => attr(r, 'data-evolution-row')), timelineRows(kb).map((r) => r.entry.id));
  assert.deepEqual(rows.map((r) => attr(r, 'data-kind')), timelineRows(kb).map((r) => r.kind));
  assert.equal(tag(cls(doc, 'evolution-years')[0], 'span').length, 11);
  assert.equal(tag(cls(doc, 'evolution-quarters')[0], 'span').length, 44);
  assert.equal(cls(doc, 'evolution-track').length, rows.length);
  assert.deepEqual(tag(cls(doc, 'desktop-nav')[0], 'a').map(text), ['全局判断', '机会比较', '变化追踪', '证据下钻']);
  assert.deepEqual(tag(cls(doc, 'tabbar')[0], 'a').map(text), ['全局判断', '机会比较', '变化追踪', '证据下钻', '搜索']);
  assert.match(text(doc), /斜纹为预计时间窗，属于待检验假设/);
});
test('T5 dist：三栏卡片吻合规则，长期停留单列，登记附录不混入卡片', () => {
  const doc = page('timeline/');
  const column = (key) => all(doc, (n) => attr(n, 'data-evolution-column') === key)[0];
  const ids = (node) => cls(node, 'evolution-card').map((n) => attr(n, 'data-card-id'));
  assert.deepEqual(ids(column('current')).sort(), currentBinding(kb).map((e) => e.id).sort());
  assert.deepEqual(ids(cls(column('current'), 'evolution-long-stay')[0]), longStay(kb).map((e) => e.id));
  assert.deepEqual(ids(column('upcoming')), upcoming(kb).entries.map((e) => e.id));
  assert.deepEqual(ids(column('relief')), expectedRelief(kb).map((e) => e.id));
  const appendix = cls(doc, 'evolution-appendix')[0];
  assert.equal(attr(appendix, 'open'), undefined); assert.match(text(appendix), /登记假设，未核验/);
  assert.deepEqual(tag(appendix, 'a').map((n) => attr(n, 'href')), upcoming(kb).appendix.map((e) => `/c/${e.id}/`));
  for (const card of cls(doc, 'evolution-card')) {
    assert.match(text(card), /供需：/); assert.match(text(card), /预计时间窗：.*推断/);
  }
});
// P1: 首页演化条已由下一站替代；首页完整验收见 t9-pages.mjs。
test('T5 dist：全部档案小图与四字段，缺历程提示跟随数据', () => {
  let missing = 0;
  for (const entry of kb.entries) {
    const doc = page(`c/${entry.id}/`), panel = cls(doc, 'evolution-panel')[0];
    assert.ok(panel, entry.id); assert.equal(cls(panel, 'evolution-mini').length, 1);
    assert.deepEqual(tag(panel, 'dt').map(text), ['预计下一阶段', '预计时间窗', '触发条件', '主张性质']);
    if (text(panel).includes('历程未填')) missing++;
    if (entry.dossier) assert.equal(text(panel).includes('历程未填'), entry.dossier.history.length === 0, entry.id);
    if (entry.dossier?.nodes.length) {
      const sidebar = cls(doc, 'dossier-sidebar')[0];
      const panels = cls(sidebar, 'sidebar-panel');
      assert.ok(panels.indexOf(panel) < panels.findIndex((p) => attr(p, 'aria-label') === '缓解节点时间线'));
    }
  }
  const expected = kb.constraints.filter((c) => !c.history.length).length;
  assert.equal(missing, expected);
  if (expected) assert.ok(missing >= 1); else assert.equal(missing, 0);
});
test('T5 dist：实际演化筛选脚本组合层级/级别/阶段/两开关，空态与重置', () => {
  const doc = page('timeline/');
  // Exercise future history data even when no live dossier has been filled yet.
  const rows = [
    { dataset: { layer: '算力芯片', grade: 'A', stage: 'S2', kind: 'history' } },
    { dataset: { layer: '算力芯片', grade: 'B', stage: 'S2', kind: 'current-only' } },
    { dataset: { layer: '电力、散热、土建', grade: 'A', stage: 'S1', kind: 'history' } },
    { dataset: { layer: '背景与延伸', grade: 'C', stage: 'S0', kind: 'register-only' } },
  ];
  const groups = [...new Set(rows.map((r) => r.dataset.layer))].map((layer) => ({ dataset: { evolutionGroup: layer } }));
  const events = {}, count = {}, empty = {};
  let values = new Map();
  const form = { addEventListener: (type, fn) => { events[type] = fn; } };
  const document = {
    getElementById: (id) => ({ 'evolution-filters': form, 'evolution-count': count, 'evolution-no-results': empty })[id],
    querySelectorAll: (selector) => selector === '[data-evolution-row]' ? rows : groups,
  };
  const script = tag(doc, 'script').map(text).find((s) => s.includes("getElementById('evolution-filters')"));
  assert.ok(script);
  runInNewContext(script, { document, FormData: function () { return values; }, setTimeout: (fn) => fn() });
  assert.equal(count.textContent, '显示 4 / 4 条');
  values = new Map([['layer', '算力芯片'], ['grade', 'A'], ['stage', 'S2'], ['only-a', 'on'], ['history', 'on']]);
  events.change(); assert.deepEqual(rows.map((r) => r.hidden), [false, true, true, true]);
  assert.deepEqual(groups.map((g) => g.hidden), [false, true, true]);
  values.set('grade', 'B'); events.change(); assert.equal(empty.hidden, false);
  values = new Map([['history', 'on']]); events.change(); assert.equal(rows.filter((r) => !r.hidden).length, 2);
  values = new Map(); events.reset(); assert.ok(rows.every((r) => !r.hidden)); assert.ok(groups.every((g) => !g.hidden));
  assert.equal(empty.hidden, true); assert.equal(count.textContent, '显示 4 / 4 条');
});

// P1: 顶层改为七级，仍保留 17 个结构层及全部档案入口。
test('P1 dist：七格、17 层与全部档案直链，旧首页演化条移除', () => {
  const home = page('atlas/');
  assert.equal(all(home, (n) => attr(n, 'data-map-level') !== undefined).length, 7);
  assert.equal(all(home, (n) => attr(n, 'data-segment') !== undefined).length, 17);
  assert.equal(cls(home, 'evolution-strip').length, 0);
  assert.ok(link(cls(home, 'map-next-station')[0], '/rotation/'));
  for (const entry of kb.entries) assert.ok(link(home, `/c/${entry.id}/`), entry.id);
  assert.match(text(home), /S3 触发退出复核（研究触发，不是交易指令）/);
});

test('T4 dist：台账新列、筛选器、状态与准入标记对应数据', () => {
  const ledger = page('ledger/');
  for (const key of ['attribute', 'supply', 'advantage']) assert.ok(tag(ledger, 'select').some((s) => attr(s, 'name') === key));
  const table = all(ledger, (n) => attr(n, 'id') === 'ledger')[0];
  assert.deepEqual(tag(tag(table, 'thead')[0], 'button').slice(4, 8).map((b) => attr(b, 'data-sort')), ['attribute', 'supply', 'advantage', 'access']);
  const rows = tag(tag(table, 'tbody')[0], 'tr');
  assert.equal(rows.length, kb.entries.length);
  for (const [i, row] of rows.entries()) {
    const entry = kb.entries[i];
    for (const key of ['attribute', 'supply', 'advantage']) assert.equal(attr(row, `data-${key}`), entry[key]);
    assert.equal(tag(row, 'td').length + tag(row, 'th').length, 15);
    assert.equal(cls(row, 'access-pending').length, entry.dossier?.rent.some((r) => r.accessPending) ? 1 : 0);
  }
});

test('T4 dist：所有档案三徽章；节点仅在有记录时展示，顺序与状态准确', () => {
  for (const entry of kb.entries) {
    const doc = page(`c/${entry.id}/`);
    assert.deepEqual(all(doc, (n) => attr(n, 'data-status')).map((n) => attr(n, 'data-status')), ['supply', 'advantage', 'pricing']);
    const timeline = cls(doc, 'node-timeline');
    const nodes = entry.dossier?.nodes ?? [];
    assert.equal(timeline.length, nodes.length ? 1 : 0);
    if (nodes.length) {
      const items = tag(timeline[0], 'li');
      assert.deepEqual(items.map((n) => text(tag(n, 'h3')[0])), nodes.map((n) => n.node));
      assert.deepEqual(items.map((n) => attr(n, 'data-node-status')), nodes.map((n) => ['已发生', '排期'].includes(n.status) ? n.status : '未知'));
    }
  }
  assert.match(text(cls(page('c/C43/'), 'dossier-heading')[0]), /技术升级/);
});

test('T4 dist：实际台账脚本组合新筛选、搜索、重置与排序', () => {
  const doc = page('ledger/');
  const markup = all(doc, (n) => attr(n, 'id') === 'ledger')[0];
  const rows = tag(tag(markup, 'tbody')[0], 'tr').map((n) => ({
    dataset: Object.fromEntries(n.attrs.filter((a) => a.name.startsWith('data-')).map((a) => [a.name.slice(5), a.value])), hidden: false,
  }));
  let values = new Map();
  const events = {};
  const form = { addEventListener: (type, fn) => { events[type] = fn; } };
  const body = { rows, append: (...sorted) => { body.rows = sorted; } };
  const count = {}, empty = {};
  const buttons = tag(tag(markup, 'thead')[0], 'button').map((b) => ({
    dataset: { sort: attr(b, 'data-sort') }, addEventListener(type, fn) { this[type] = fn; }, closest: () => ({ setAttribute() {} }),
  }));
  const document = {
    getElementById: (id) => ({ filters: form, 'result-count': count, 'empty-state': empty })[id],
    querySelector: () => body,
    querySelectorAll: (selector) => selector === '[data-sort]' ? buttons : [],
  };
  const script = tag(doc, 'script').map(text).find((s) => s.includes("getElementById('filters')"));
  assert.ok(script);
  runInNewContext(script, { document, Intl, FormData: function () { return values; }, setTimeout: (fn) => fn() });
  const target = rows.find((r) => r.dataset.attribute !== '未填');
  values = new Map(['attribute', 'supply', 'advantage'].map((key) => [key, target.dataset[key]]));
  events.change();
  assert.ok(rows.filter((r) => !r.hidden).length > 0);
  assert.ok(rows.filter((r) => !r.hidden).every((r) => [...values].every(([key, value]) => r.dataset[key] === value)));
  values.set('query', '不会存在的卡点名称'); events.input();
  assert.ok(rows.every((r) => r.hidden)); assert.equal(empty.hidden, false);
  values = new Map(); events.reset();
  assert.ok(rows.every((r) => !r.hidden)); assert.equal(count.textContent, `显示 ${rows.length} / ${rows.length} 条`);
  buttons.find((b) => b.dataset.sort === 'attribute').click();
  const filled = body.rows.filter((r) => r.dataset.attribute !== '未填');
  const collator = new Intl.Collator('zh-CN', { numeric: true });
  assert.ok(filled.every((r, i) => !i || collator.compare(filled[i - 1].dataset.attribute, r.dataset.attribute) <= 0));
});

test('T4 dist：面板十卡、状态分布、未知、阶段候选与原文链接', () => {
  const panel = page('panel/');
  const cards = all(panel, (n) => attr(n, 'data-category'));
  assert.deepEqual(cards.map((n) => attr(n, 'data-category')), PANEL_CATEGORIES);
  for (const [i, expected] of panelCards(kb).entries()) {
    assert.equal(Number(text(tag(cards[i], 'strong')[0])), expected.count);
    assert.deepEqual(tag(cards[i], 'dd').map((n) => Number(text(n))), expected.statuses.map((s) => s.count));
    assert.equal(text(cls(cards[i], 'panel-change')[0]), uiWording(expected.text));
  }
  assert.match(text(panel), /阶段变动候选/); assert.match(text(panel), /立即复核/);
  for (const scan of kb.latestScans) assert.ok(link(panel, `/signals/${scan.slug}/`));
  for (const ledger of kb.ledgers) assert.ok(link(panel, `/signals/${ledger.slug}/`));
});

test('T4 dist：研究质量、被否定假说、独立账本入口与信号流', () => {
  const progress = page('progress/');
  for (const [heading, rows] of [['quality-heading', kb.quality], ['rejected-heading', kb.rejected]]) {
    const section = all(progress, (n) => attr(n, 'aria-labelledby') === heading)[0];
    assert.ok(section);
    if (!rows.length) assert.match(text(section), /尚无/);
  }
  const rejected = all(progress, (n) => attr(n, 'aria-labelledby') === 'rejected-heading')[0];
  assert.deepEqual(tag(rejected, 'li').map((n) => text(n).trim()), kb.rejected.map((s) => uiWording(s).trim()));
  assert.ok(tag(rejected, 'li').length >= 1);
  assert.ok(link(rejected, `/reviews/${kb.rejectedReview.slug}/`));
  for (const ledger of kb.ledgers) {
    assert.ok(link(progress, `/signals/${ledger.slug}/`));
    assert.match(text(page(`signals/${ledger.slug}/`)), /清单与账本/);
  }
  const streams = cls(progress, 'document-streams')[0];
  assert.ok(!tag(streams, 'a').some((a) => attr(a, 'href').startsWith('/signals/_')));
});

test('T4 dist：四个研究入口、资料入口、移动五项与 viewport 在五类变更页齐全', () => {
  for (const route of ['', 'targets/', 'rotation/', 'ledger/', 'c/C43/', 'panel/', 'progress/']) {
    const doc = page(route);
    assert.ok(tag(doc, 'meta').some((m) => attr(m, 'name') === 'viewport'));
    for (const href of ['/', '/compare/', '/changes/', '/evidence/']) assert.ok(link(cls(doc, 'desktop-nav')[0], href));
    for (const href of ['/framework/', '/evidence/', '/progress/']) assert.ok(link(cls(doc, 'footer')[0], href));
    assert.deepEqual(tag(cls(doc, 'tabbar')[0], 'a').map((a) => text(a)), ['全局判断', '机会比较', '变化追踪', '证据下钻', '搜索']);
  }
});

test('Phase 4 dist：C65 评级、阶段原文和三维徽章与当前档案一致', () => {
  const entry = kb.entries.find((e) => e.id === 'C65');
  const ledger = page('ledger/');
  const row = all(ledger, (n) => attr(n, 'data-id') === entry.id)[0];
  const doc = page('c/C65/');
  assert.equal(attr(row, 'data-grade'), entry.grade);
  assert.equal(text(cls(row, 'grade')[0]), 'A');
  assert.equal(text(cls(cls(doc, 'dossier-heading')[0], 'grade')[0]), entry.grade);
  assert.equal(attr(row, 'data-stage'), entry.dossier.stage);
  assert.equal(attr(row, 'data-hypothesis'), entry.hypothesis);
  assert.match(text(row), /S1 到 S2/);
  assert.match(text(doc), /S1 到 S2/);
  const badges = all(doc, (n) => attr(n, 'data-status'));
  assert.deepEqual(badges.map((n) => text(n)), [`供需：${entry.dossier.supply}`, `优势：${entry.dossier.advantage}`, '定价与证据：已记录（见正文）']);
  for (const key of ['supply', 'advantage', 'pricing']) assert.notEqual(entry.dossier[key], '未填');
  assert.match(text(ledger), /C65/);
});

test('Phase 4 dist：新账本存在，折叠保留全部正文、表格、唯一目录锚点', () => {
  for (const slug of ['_funding-quality', '_regional-power']) {
    assert.ok(kb.ledgers.some((doc) => doc.slug === slug));
  }
  for (const ledger of kb.ledgers) {
    const doc = page(`signals/${ledger.slug}/`);
    const article = tag(doc, 'article')[0];
    const sections = cls(article, 'ledger-section');
    assert.equal(sections.length, ledger.sections.length);
    assert.equal(sections.filter((s) => attr(s, 'open') !== undefined).length, 1);
    for (const [i, section] of sections.entries()) {
      const summary = tag(section, 'summary')[0];
      assert.equal(text(summary).trim(), ledger.sections[i].title);
      assert.equal(all(doc, (n) => attr(n, 'id') === ledger.sections[i].id).length, 1);
      assert.ok(link(doc, `#${ledger.sections[i].id}`));
    }
    const original = parse(ledger.html);
    assert.equal(text(article).replace(/\s+/g, ''), text(original).replace(/\s+/g, ''));
    assert.equal(tag(article, 'tr').length, tag(original, 'tr').length);
    assert.ok(tag(doc, 'script').map(text).some((script) => script.includes('revealSection')));
  }
  assert.match(text(page('signals/_funding-quality/')), /全库即时复核触发候选/);
});

test('Phase 4 dist：账本目录与深链接自动展开目标节，非法锚点不报错', () => {
  const script = tag(page('signals/_funding-quality/'), 'script').map(text).find((s) => s.includes('revealSection'));
  const section = { open: false };
  let scrolled = 0;
  const target = { closest: () => section, scrollIntoView: () => scrolled++ };
  const events = {};
  const location = { hash: '#全库即时复核触发候选' };
  const document = { getElementById: (id) => id === '全库即时复核触发候选' ? target : null };
  runInNewContext(script, { document, location, window: { addEventListener: (type, fn) => { events[type] = fn; } }, requestAnimationFrame: (fn) => fn() });
  assert.equal(section.open, true); assert.equal(scrolled, 1);
  section.open = false;
  location.hash = `#${encodeURIComponent('全库即时复核触发候选')}`;
  events.hashchange();
  assert.equal(section.open, true); assert.equal(scrolled, 2);
  section.open = false;
  events.click({ target: { closest: () => ({ hash: location.hash }) } });
  assert.equal(section.open, true); assert.equal(scrolled, 3);
  for (const hash of ['', '#不存在', '#%E0%A4%A']) {
    location.hash = hash;
    assert.doesNotThrow(() => events.hashchange());
  }
  assert.equal(scrolled, 3);
});
