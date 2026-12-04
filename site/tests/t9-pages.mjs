// P1 built-page acceptance; run after npm run build. All counts follow the KB.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { parse } from 'parse5';
import { loadKnowledgeBase, readSnapshot } from '../src/lib/load.ts';
import { plain, parseScanItems, quarterIndex } from '../src/lib/kb.ts';
import { mapLevels, mapRows, currentBinding, upcoming, changesFeed, highlightRow, staleness } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
// Optional isolated output avoids competing builds deleting the shared dist.
const html = readFileSync(process.env.P1_DIST ? resolve(process.env.P1_DIST, 'atlas/index.html') : new URL('../dist/atlas/index.html', import.meta.url), 'utf8');
const doc = parse(html);
const attr = (node, name) => node.attrs?.find((a) => a.name === name)?.value;
const all = (node, predicate) => [...(predicate(node) ? [node] : []), ...(node.childNodes ?? []).flatMap((child) => all(child, predicate))];
const tag = (node, name) => all(node, (n) => n.tagName === name);
const text = (node) => node.value ?? (node.childNodes ?? []).map(text).join('');
const data = (node, name) => all(node, (n) => attr(n, `data-${name}`) !== undefined);
const cls = (node, name) => all(node, (n) => (attr(n, 'class') ?? '').split(/\s+/).includes(name));
const link = (node, href) => tag(node, 'a').some((a) => attr(a, 'href') === href);
const levels = mapLevels(kb);
const rows = data(doc, 'map-row');
const expectedRows = [...levels.flatMap((l) => mapRows(kb, l.id)), ...mapRows(kb, 'background')].flatMap((g) => g.rows);
function closedAncestor(node) {
  for (let parent = node.parentNode; parent; parent = parent.parentNode) {
    if (parent.tagName === 'details' && attr(parent, 'open') === undefined) return true;
  }
  return false;
}

test('P1：七格计数与代表代码完全来自构建数据', () => {
  const tiles = data(doc, 'map-level');
  assert.equal(tiles.length, 7);
  for (const [i, tile] of tiles.entries()) {
    const level = levels[i];
    assert.equal(attr(tile, 'data-map-level'), String(level.id));
    assert.ok(link(tile, `#map-level-${level.id}`));
    const expected = i === 0 ? { demand: level.demandCount, ledgers: level.ledgerCount } : level.counts;
    assert.deepEqual(Object.fromEntries(data(tile, 'count').map((n) => [attr(n, 'data-count'), Number(text(n))])), expected);
    assert.deepEqual(tag(cls(tile, 'map-leads')[0], 'code').map(text), level.leads.tickers.length ? level.leads.tickers.map((t) => t.ticker) : level.leads.fallback ? [level.leads.fallback.ticker] : []);
    assert.ok(level.leads.tickers.length <= 2);
    assert.equal(text(data(tile, 'next-text')[0]), level.next);
    assert.match(text(tile), /若本层缓解 →/);
  }
  assert.match(text(tiles[0]), /观察层，不建档/);
});

test('P1：17 层、全部唯一卡点，默认展开 = 当前紧张 + 接下来', () => {
  assert.equal(data(doc, 'segment').length, 17);
  assert.equal(new Set(data(doc, 'segment').map((n) => attr(n, 'data-segment'))).size, 17);
  assert.deepEqual(rows.map((r) => attr(r, 'data-map-row')).sort(), kb.entries.map((e) => e.id).sort());
  const visible = rows.filter((r) => !closedAncestor(r));
  const expected = [...currentBinding(kb), ...upcoming(kb).entries];
  assert.equal(visible.length, currentBinding(kb).length + upcoming(kb).entries.length);
  assert.deepEqual(visible.map((r) => attr(r, 'data-map-row')).sort(), expected.map((e) => e.id).sort());
  assert.equal(attr(data(doc, 'background-fold')[0], 'open'), undefined);
  // 数据优先：C77 在背景层但属于 upcoming；移到背景折叠块前展示，
  // 不丢掉第 34 条默认行。其余背景仍折叠，C63 只出现在人才级。
  for (const row of rows) assert.equal(attr(row, 'data-default-open'), String(!closedAncestor(row)));
  assert.equal(cls(doc, 'evolution-strip').length, 0);
});

test('P1：行字段、阶段、子行、代码纯度、登记标注及高亮吻合数据', () => {
  for (const node of rows) {
    const id = attr(node, 'data-map-row');
    const row = expectedRows.find((r) => r.id === id);
    const entry = kb.entries.find((e) => e.id === id);
    assert.ok(link(node, `/c/${id}/`));
    assert.equal(attr(node, 'data-grade'), entry.grade);
    assert.equal(attr(node, 'data-us'), String(row.holders.some((h) => h.market === '美国')));
    assert.equal(cls(node, 'map-row-highlight').length, Number(highlightRow(entry)));
    assert.equal(text(data(node, 'why')[0]), row.why);
    assert.equal(attr(data(node, 'why')[0], 'data-claim'), '推断');
    assert.match(text(cls(node, 'map-stage')[0]), new RegExp(row.annotated));
    assert.equal(tag(cls(node, 'map-supply')[0], 'li').length, row.supplySegments.length > 1 ? row.supplySegments.length : 0);
    const holders = data(node, 'holder-market');
    assert.equal(holders.length, row.holders.length);
    assert.ok(holders.length <= 3);
    for (const [i, h] of holders.entries()) {
      const source = row.holders[i];
      assert.ok(link(h, `/targets/#${source.ticker}`));
      assert.equal(cls(h, 'map-taiwan').length, Number(source.market === '台湾'));
      assert.equal(text(tag(h, 'abbr')[0]), ({ 高: 'H', 中: 'M', 低: 'L' })[source.purity] ?? '—');
      if (source.registerOnly) assert.match(text(h), /登记，未核验/);
    }
    if (row.registerOnly) assert.match(text(node), /登记，未核验/);
    assert.ok(text(cls(node, 'map-relief')[0]).includes(row.relief));
  }
  for (const segment of data(doc, 'segment')) {
    const id = attr(segment, 'data-segment');
    assert.ok(link(segment, `/targets/?segment=${id}`));
    const map = kb.maps.find((m) => m.slug.startsWith(`${id}-`));
    if (map) assert.ok(link(segment, `/map/${map.slug}/`));
  }
});

test('P1：横幅、变化流、KPI 三个日期及过期提示', () => {
  const banner = cls(doc, 'map-changes')[0];
  assert.ok(banner); assert.ok(link(banner, '/panel/'));
  assert.equal(attr(banner, 'data-scan-date'), kb.latestScan?.date ?? '未知');
  const scanCounts = [parseScanItems(`## 阶段变动候选\n${kb.stageCandidates}`, kb.latestScan?.date ?? kb.updated).filter((i) => i.kind === '候选').length, parseScanItems(`## 立即复核\n${kb.immediateReview}`, kb.latestScan?.date ?? kb.updated).filter((i) => i.kind === '立即复核').length];
  assert.deepEqual(data(banner, 'scan-count').map((n) => Number(text(n))), scanCounts);
  assert.equal(tag(cls(banner, 'map-change-feed')[0], 'li').length, changesFeed(kb).slice(0, 3).length);
  const latest = (dates) => dates.filter((d) => d && /^\d{4}-\d{2}-\d{2}$/.test(d)).sort().at(-1) ?? '未知';
  assert.deepEqual(data(doc, 'update').map(text), [kb.latestScan?.date ?? '未知', latest(kb.constraints.map((c) => c.updated)), latest(kb.reviews.map((r) => r.date))]);
  assert.deepEqual(data(doc, 'map-kpi').map((n) => Number(text(tag(n, 'strong')[0]))), [kb.register.length, kb.constraints.length, currentBinding(kb).length, upcoming(kb).entries.length]);
  const freshness = staleness(kb, new Date().toLocaleDateString('en-CA', { timeZone: 'Asia/Shanghai' }));
  assert.equal(cls(banner, 'map-stale').length, Number(freshness.stale));
  if (!freshness.date) assert.match(text(banner), /扫描状态：未知/);
  if (freshness.stale) assert.ok(text(banner).includes(`本周扫描未更新（${freshness.days} 天）`));
});

test('P1：十条一句话逐字命中 Markdown，全部判断直接取视图数据', () => {
  const source = Object.entries(readSnapshot()).filter(([path]) => /^(map|constraints)\//.test(path)).map(([, body]) => body);
  const claims = data(doc, 'why').filter((n) => text(n) !== '未填');
  assert.ok(claims.length >= 10);
  // 均匀抽样覆盖各级；比较原始 Markdown，不改写判断，也不只测同一小节。
  const sample = Array.from({ length: 10 }, (_, i) => claims[Math.floor(i * claims.length / 10)]);
  for (const claim of sample) assert.ok(source.some((body) => body.includes(text(claim))), attr(claim, 'data-why'));
  for (const claim of claims) assert.equal(text(claim), expectedRows.find((r) => r.id === attr(claim, 'data-why')).why);
  // K1 把迁移说明中的 Markdown 链接解析为文本，以渲染后的原文为准。
  for (const next of data(doc, 'next-text')) assert.ok(source.some((body) => plain(body).includes(text(next))));
});

test('P1：下一站按起点排序前三，边界保留 BRIEF 原句且无禁词', () => {
  const upcomingEntries = [...upcoming(kb).entries].sort((a, b) => (quarterIndex(a.dossier?.next?.window?.[0] ?? '') ?? Infinity) - (quarterIndex(b.dossier?.next?.window?.[0] ?? '') ?? Infinity) || a.id.localeCompare(b.id)).slice(0, 3);
  assert.deepEqual(data(doc, 'next-id').map((n) => attr(n, 'data-next-id')), upcomingEntries.map((e) => e.id));
  assert.deepEqual(data(doc, 'next-window').map(text), upcomingEntries.map((e) => e.dossier.next.windowText || '未知'));
  assert.ok(link(cls(doc, 'map-next-station')[0], '/rotation/'));
  const boundary = data(doc, 'map-boundary')[0];
  assert.equal(text(boundary).replace(/\s+/g, ''), text(parse(kb.brief.sections.find((s) => s.title === '跟踪计划与证据边界').html)).replace(/\s+/g, ''));
  assert.match(text(boundary), /不使用非公开信息；不输出买卖指令/);
  assert.match(text(doc), /代表代码由规则产生，不是推荐/);
  assert.doesNotMatch(html, /拿租者|观察窗|回溯推断|买入|卖出|确信度|入场/);
  assert.equal(tag(data(doc, 'map-filters')[0], 'input').length, 3);
});
