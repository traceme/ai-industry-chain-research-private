import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseKnowledgeBase, parseConstraint, parseCompany, parseAccess } from '../src/lib/kb.ts';
import {
  MAP_LEVELS, MIGRATION_LAYERS, mapLevels, mapRows, leadTickers, highlightRow, levelPosition, layerTightSince,
  targets, admissionOf, rotationCards, levelMatrix, enteredQuarter, changesFeed, staleness, predictionLedger,
  segmentCounts, currentCount, currentBinding, conclusionRows, upcoming, ledgerCount,
} from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
const cards = targets(kb);
const empty = () => parseKnowledgeBase({});
const rent = (ticker, purity = '高', access = '', company = ticker) => ({
  company, ticker, tickerText: ticker, purity, purityText: purity, share: '', note: '', access, markets: [], market: '未填',
});
const entry = (id, stage = 'S2', supply = '局部紧张', rents = [], extra = {}) => ({
  id, name: id, stage, supply, segmentId: '01', grade: 'A', holders: '', supplySegments: [],
  dossier: { ...parseConstraint('', id + '.md'), id, stage, supply, rent: rents, durability: 4, annotated: '2026-10-10', ...extra },
});
function freeze(value) {
  if (value && typeof value === 'object' && !Object.isFrozen(value)) {
    Object.values(value).forEach(freeze);
    Object.freeze(value);
  }
  return value;
}

test('T8：五卡互斥且加待证实等于登记；评估条目不是新登记编号', () => {
  const rotation = rotationCards(kb);
  const ids = rotation.flatMap((c) => c.members.map((e) => e.id));
  assert.equal(ids.length, new Set(ids).size);
  // R5 新增 C84：S3 / 普遍紧张仅是登记假设，尚无档案，不应当作已核验的轮动卡。
  // 待证实包含这类登记假设；未编号评估仍不计入登记分母。
  const waiting = kb.entries.filter((e) => !ids.includes(e.id));
  assert.ok(waiting.every((e) => !e.dossier || e.supply === '未证实'));
  assert.equal(rotation.reduce((n, c) => n + c.count, 0) + waiting.length, kb.register.length);
  assert.equal(rotation[4].evaluations.length, kb.candidates.length);
  assert.ok(rotation[4].entries.every((e) => !('tickers' in e)));
  assert.ok(rotation[4].evaluations.every((e) => !('tickers' in e)));
  for (const card of rotation) {
    assert.equal(card.count, card.members.length);
    assert.equal(card.nextStop.claim, '推断');
    assert.ok(card.trigger);
  }
});

test('T8：默认美股含 ADR 至少 90 卡、主卡点与去重载体完整、ETF 不建卡', () => {
  const us = cards.filter((c) => !c.registerOnly && c.markets.includes('美国'));
  assert.ok(us.length >= 90, String(us.length));
  for (const c of cards) {
    assert.ok(c.constraints[0]?.id);
    assert.equal(c.tickers.filter((t) => t.primary).length, 1);
    assert.equal(new Set(c.constraints.map((v) => v.id)).size, c.constraints.length);
  }
  // ASML shares its symbol across two markets; uniqueness is across company cards.
  const allCodes = cards.flatMap((c) => [...new Set(c.tickers.map((t) => t.ticker))]);
  assert.equal(allCodes.length, new Set(allCodes).size);
  assert.ok(!allCodes.includes('A'));
  assert.ok(!allCodes.includes('USD'));
  const tsm = cards.filter((c) => c.tickers.some((t) => ['TSM', '2330.TW'].includes(t.ticker)));
  assert.equal(tsm.length, 1);
  assert.equal(tsm[0].key, 'TSM');
  assert.equal(tsm[0].tickers.find((t) => t.ticker === '2330.TW').admission, '暂不交易');
  assert.equal(tsm[0].tickers[0].vehicle, 'ADR／ADS');
  const data = { ...empty(), entries: [entry('C01', 'S2', '局部紧张', [rent('FUND US', '高', '', 'Example ETF')])] };
  assert.deepEqual(targets(data), []);
});

test('T8：台湾本地恒暂不交易，OTC 与港股无有效带日期确认恒待确认', () => {
  for (const c of cards) for (const t of c.tickers) {
    if (/\.TW(O)?$/.test(t.ticker)) assert.equal(t.admission, '暂不交易', t.ticker);
    if (t.vehicle === 'OTC' && !/准入已确认[（(]委托人 \d{4}-\d{2}-\d{2}[）)]/.test(t.access.raw)) assert.equal(t.admission, '待确认', t.ticker);
  }
  for (const raw of ['', '准入：已确认', '准入已确认（委托人 2026-02-30）']) {
    assert.equal(admissionOf(raw, '2330.TW'), '暂不交易');
    assert.equal(admissionOf(raw, 'OTC'), '待确认');
    assert.equal(admissionOf(raw, '0700.HK'), '待确认');
  }
  const raw = '准入已确认（委托人 2026-10-10）';
  assert.equal(admissionOf(raw, 'OTC'), '已确认');
  assert.equal(admissionOf(raw, '2330.TW'), '暂不交易');
  assert.equal(admissionOf('', '美国'), '未填');
  assert.equal(admissionOf(parseAccess(''), '台湾'), '暂不交易');
  assert.equal(admissionOf('', 'XYZ.AX', kb.markets), '范围外');
});

test('T8：三处当前共用 currentBinding；代表不取登记及台湾本地', () => {
  const rotation = rotationCards(kb);
  assert.equal(currentCount(kb), currentBinding(kb).length);
  assert.equal(currentCount(kb), conclusionRows(kb).length);
  assert.equal(currentCount(kb), rotation[1].count + rotation[2].count);
  for (const l of MAP_LEVELS) {
    const ids = new Set(mapRows(kb, l.id).flatMap((g) => g.rows.map((r) => r.id)));
    const entries = kb.entries.filter((e) => ids.has(e.id));
    for (const lead of leadTickers(entries, kb).tickers) {
      assert.doesNotMatch(lead.ticker, /\.TW/);
      assert.ok(entries.some((e) => e.dossier?.rent.some((r) => r.ticker.includes(lead.ticker))));
    }
  }
  const registered = { ...entry('C99'), dossier: null, holders: '示例（ZZZZ, US）' };
  assert.equal(leadTickers([registered], { ...empty(), entries: [registered] }).none, true);
});

test('T8：映射复用、C63 唯一归人才、17 环节和账本由输入派生', () => {
  assert.deepEqual(MIGRATION_LAYERS.map((l) => l.title), MAP_LEVELS.slice(1).map((l) => l.label));
  const rows = [...MAP_LEVELS.map((l) => l.id), 'background'].flatMap((id) => mapRows(kb, id).flatMap((g) => g.rows));
  assert.equal(rows.length, kb.entries.length);
  assert.equal(new Set(rows.map((r) => r.id)).size, kb.entries.length);
  assert.deepEqual(mapRows(kb, 6).flatMap((g) => g.rows.map((r) => r.id)), ['C63']);
  assert.ok(mapRows(kb, 4).every((g) => g.rows.every((r) => r.id !== 'C63')));
  assert.equal(segmentCounts(kb).length, kb.segments.length);
  assert.equal(segmentCounts(kb).reduce((n, s) => n + s.register, 0), kb.entries.length);
  assert.equal(ledgerCount(kb), kb.ledgers.filter((d) => d.slug !== '_scan-list').length);
  assert.equal(ledgerCount({ ledgers: [{ slug: '_new' }, { slug: '_scan-list' }, { slug: 'dated' }] }), 1);
  assert.equal(levelMatrix(kb).length, 6);
  for (const r of rows) {
    assert.ok(r.holders.length <= 3);
    assert.equal(r.claim, '推断');
    assert.equal(r.why, kb.why[r.id] || kb.entries.find((e) => e.id === r.id).dossier?.summary[0] || '未填');
  }
});

test('T8：代表纯度、重要性、挂卡数、字母排序和无美股回退', () => {
  const entries = [
    entry('C01', 'S3', '局部紧张', [rent('ZZZ US'), rent('AAA US', '中')]),
    entry('C02', 'S2', '局部紧张', [rent('BBB US')]),
    entry('C03', 'S2', '未证实', [rent('BBB US')]),
    entry('C04', 'S1', '未证实', [rent('NEXT US')]),
  ];
  let data = { ...empty(), entries, updated: '2026-10-10' };
  assert.deepEqual(leadTickers(entries, data).tickers.map((t) => t.ticker), ['BBB', 'ZZZ']);
  entries[0].dossier.durability = 3;
  assert.deepEqual(leadTickers(entries, data).tickers.map((t) => t.ticker), ['BBB', 'ZZZ']);
  const foreign = entry('C05', 'S2', '局部紧张', [rent('2330.TW')]);
  data = { ...data, entries: [foreign, entries[3]] };
  assert.equal(leadTickers(data.entries, data).tickers[0].ticker, 'NEXT');
  assert.equal(leadTickers([foreign], { ...data, entries: [foreign] }).fallback.ticker, '2330.TW');
});

test('T8：高亮、位置、紧张起点与末段起点不借标注日', () => {
  const c = entry('C01', 'S3');
  assert.equal(highlightRow(c), true);
  assert.equal(highlightRow({ ...c, grade: 'B' }), false);
  assert.equal(highlightRow({ ...c, grade: 'B', supply: '普遍紧张' }), true);
  assert.equal(levelPosition([c]), '1 个当前紧张卡点中 1 个处于 S3 共识顶');
  assert.equal(levelPosition([entry('C02', 'S1', '未证实')]), '无当前紧张；接下来 1 个');
  c.dossier.history = [{ stage: 'S2', start: '2024Q2' }, { stage: 'S3', start: '2025Q1' }];
  assert.equal(layerTightSince([c]), '2024Q2');
  assert.equal(enteredQuarter(c.dossier), '2025Q1');
  assert.equal(layerTightSince([]), null);
  assert.equal(enteredQuarter(null), '不详');
});

test('T8：共享代码传递合并、主卡点纯度排序、原始论点及主行准入优先', () => {
  const e1 = entry('C01', 'S2', '局部紧张', [rent('AAA US / BBB US', '低', '准入：待确认', '短名')]);
  const e2 = entry('C02', 'S3', '普遍紧张', [rent('BBB US / CCC US', '高', '准入：已确认', '较长公司名称')]);
  e1.dossier.changelog = [{ date: '2026-09-25', text: '变更' }];
  e2.dossier.rent[0].note = '第一句。第二句。';
  e2.dossier.rent[0].share = '（来源：https://example.com/a，2026-10-01，独立）';
  e2.dossier.rent[0].access += '；（来源：https://example.com/a，2026-10-01，转述）';
  const data = { ...empty(), entries: [e1, e2], latestScan: { date: '2026-10-09' }, rejected: ['C02 假说被否定'] };
  const [card] = targets(data);
  assert.equal(targets(data).length, 1);
  assert.equal(card.name, '较长公司名称');
  assert.deepEqual(card.constraints.map((c) => c.id), ['C02', 'C01']);
  assert.equal(card.tickers.find((t) => t.ticker === 'BBB').admission, '已确认');
  assert.equal(card.thesis, '第一句。');
  assert.equal(card.sourceCount, 1);
  assert.equal(card.independentCount, 1);
  assert.equal(card.changedRecently, true);
  assert.equal(card.rejected, true);
  const company = { ...parseCompany('# 正式名称 (AAA, Nasdaq)', 'AAA.md'), constraintIds: ['C02'],
    purity: '低', thesis: '公司论点。第二句。', valuationDate: '2026-10-08', changes: [{ date: '2026-09-01', text: '建档' }] };
  const [profile] = targets({ ...data, companies: [company], watchlist: [{ id: 'C02', thesis: '原文方向词' }] });
  assert.equal(profile.name, '正式名称');
  assert.equal(profile.purity, '低');
  assert.equal(profile.constraints[0].purity, '高');
  assert.equal(profile.thesis, '公司论点。');
  assert.deepEqual(profile.valuation, { date: '2026-10-08', wording: '原文方向词' });
  assert.equal(profile.updated, '2026-09-01');
  assert.equal(profile.depth, '公司档案');
});

test('T8：轮动互斥优先级、未知窗口只计数、长期停留不重复', () => {
  const e1 = entry('C01', 'S2', '局部紧张', [], { type: '技术垄断', next: { stage: '维持', window: null } });
  const e2 = entry('C02', 'S4', '缓解', [], { next: { stage: 'S2', window: ['2027Q1', '2027Q2'] } });
  const e3 = entry('C03', 'S3', '普遍紧张', [], { next: { stage: 'S4', window: null } });
  const c = rotationCards({ ...empty(), entries: [e1, e2, e3], updated: '2026-10-10' });
  assert.deepEqual(c.map((c) => c.count), [1, 1, 1, 0, 0]);
  assert.equal(c[2].longStay.length, 1);
  assert.equal(c[1].nextStop.unknown, 1);
  assert.equal(c[1].nextStop.entries.length, 0);
});

test('T8：扫描日期 10 天边界、变化流 28 天边界及保留展开数据', () => {
  const data = { ...empty(), latestScan: { date: '2026-10-09' }, scanItems: [
    { date: '2026-09-11', cid: 'C01', tags: ['首次补录'], kind: '指标' },
    { date: '2026-09-10', cid: 'C02', tags: [], kind: '指标' },
    { date: '2026-10-10', cid: 'C03', tags: ['本周未取'], kind: '变更' },
  ] };
  assert.equal(staleness(data, '2026-10-19').stale, false);
  assert.equal(staleness(data, '2026-10-20').stale, true);
  assert.deepEqual(changesFeed(data).map((i) => i.category), ['本周未取', '首次补录']);
  assert.equal(changesFeed(data, 0).length, 1);
  assert.equal(staleness(empty(), '2026-10-10').days, null);
  // P4: the page shows ten initially; the view retains all records for expansion.
  assert.equal(changesFeed({ ...data, scanItems: Array.from({ length: 20 }, (_, i) => ({ ...data.scanItems[0], cid: String(i) })) }).length, 20);
});

test('T8：预测账本五类、日期与季度到期、有效阶段转移及季度偏差', () => {
  const c = entry('C01').dossier;
  c.nodes = [
    { node: '到期', status: '排期', date: '预计 2026Q2 → 实际 2026Q3' },
    { node: '当季未完', status: '排期', date: '2026Q4' },
    { node: '非法', status: '排期', date: '2026-02-30' },
  ];
  c.history = [{ stage: 'S1', start: '2025Q1' }, { stage: 'S2', start: '2026Q1', event: '确认' }];
  c.next = { stage: 'S4', window: ['2026Q2', '2026Q3'], trigger: '价格下降' };
  const result = predictionLedger({ ...empty(), updated: '2026-10-10', constraints: [c],
    rejected: ['C01 反例'], watchlist: [{ id: 'C01', name: '示例', exit: '原文复核条件' }] });
  assert.deepEqual(result.map((g) => g.entries.length), [1, 1, 1, 1, 1]);
  assert.equal(result[0].entries[0].deviation, 1);
  assert.equal(result[4].entries[0].text, '原文复核条件');
});

test('T8：合成空库、缺字段容错且冻结输入不被修改', () => {
  const datasets = [empty(), {}, { ...empty(), entries: [{ id: 'C01', segmentId: '01', dossier: {} }],
    constraints: [{}], companies: [{}], candidates: [{}] }];
  for (const data of datasets) {
    freeze(data);
    for (const fn of [mapLevels, targets, rotationCards, levelMatrix, changesFeed, predictionLedger, segmentCounts, currentCount, ledgerCount, conclusionRows]) {
      assert.doesNotThrow(() => fn(data), fn.name);
    }
    assert.doesNotThrow(() => mapRows(data, 1));
    assert.doesNotThrow(() => staleness(data, '2026-10-10'));
  }
  const frozen = freeze({ ...empty(), entries: [entry('C01', 'S2', '局部紧张', [rent('TEST US')])] });
  assert.doesNotThrow(() => targets(frozen));
});
test('P5：候选供需段不触发高亮，确认段与缺字段分别判断', () => {
  const candidate = { ...entry('C31', 'S3', '普遍紧张'), grade: 'B', supplySegments: [
    { label: '衬底', state: '普遍紧张', note: '（候选）（2026-10-10）' },
    { label: 'EML', state: '局部紧张', note: '未填' },
  ] };
  assert.equal(highlightRow(candidate), false);
  assert.equal(highlightRow({ ...candidate, supplySegments: [{ label: 'EML', state: '普遍紧张', note: '已核实' }] }), true);
  assert.equal(highlightRow({ ...candidate, supplySegments: [], supply: '普遍紧张' }), true);
  assert.equal(highlightRow({ ...candidate, supplySegments: [], supply: '普遍紧张（候选）' }), false);
  assert.equal(highlightRow({ ...candidate, supplySegments: [], supply: undefined }), false);
});
