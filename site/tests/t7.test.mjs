import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { ATTRIBUTES, STAGE_NAMES, NON_TICKERS, parseKnowledgeBase, parseRent } from '../src/lib/kb.ts';
import { usTickers, importanceOf, conclusionRows, upcomingRows, currentBinding, longStay, upcoming } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
const table = (headers, rows) => `| ${headers.join(' | ')} |\n|${headers.map(() => '---').join('|')}|\n${rows.map((r) => `| ${r.join(' | ')} |`).join('\n')}`;
const rent = (ticker, purity = '中') => parseRent(table(['公司', 'ticker', '占比', '纯度'], [['示例', ticker, '未填', purity]]));

test('T7：真实档案美股代码与顺序，重复代码去重', () => {
  const expected = { C35: ['AVGO', 'NVDA', 'MRVL', 'ANET', 'CLS'], C16: ['ASML'], C48: ['GEV'], C49: ['GEV'], C50: ['CLF'], C12: ['TSM', 'ASX', 'AMKR'], C61: ['CAT', 'CMI', 'GNRC'], C21: [], C60: ['TT', 'CARR', 'JCI', 'VRT'] };
  for (const [id, tickers] of Object.entries(expected)) {
    assert.deepEqual(usTickers(kb.constraints.find((c) => c.id === id).rent).map((r) => r.ticker), tickers, id);
  }
  assert.equal(usTickers(kb.constraints.find((c) => c.id === 'C50').rent)[0].purity, '低');
  assert.deepEqual(usTickers(kb.constraints.find((c) => c.id === 'C12').rent).map((r) => r.purity), ['中', '中', '低']);
});
test('T7：两字母代码须明确标注美国市场，交易所缩写始终排除', () => {
  for (const marker of ['NYSE', 'Nasdaq', 'NASDAQ', 'US']) {
    assert.deepEqual(usTickers(rent(`GE / MU / ${marker}`)).map((r) => r.ticker), ['GE', 'MU']);
    assert.deepEqual(usTickers(rent(`TSX / TW / SH / SZ / HK / KS / KQ / DE / AS / PA / MI / SW / ST / LSE / KRX / TPEX / TWSE / OTC / ADR / ADS / IR / SA / ${marker}`)), []);
  }
  for (const marker of ['', 'ADR', 'ADS', 'OTC', 'Nasdaq Stockholm']) {
    assert.deepEqual(usTickers(rent(`GE / MU ${marker}`)), [], marker);
  }
});
test('T7：美股必须取原单元格，排除后缀、交易所、单字母与来源链接代码', () => {
  for (const exchange of ['东京', 'Prime', 'KOSPI', 'KOSDAQ', 'TWSE', 'TPEx', 'Xetra', 'Euronext', 'Borsa', 'Milan', 'SIX', 'LSE', '港交所', '上交所', '深交所', '科创板']) {
    assert.deepEqual(usTickers(rent(`ABC / ${exchange}`)), [], exchange);
  }
  for (const suffix of ['DE', 'TW', 'T', 'KS', 'AS', 'MI', 'PA', 'SW', 'ST', 'L', 'SS', 'SZ', 'HK']) assert.deepEqual(usTickers(rent(`ABC / ABC.${suffix}`)), []);
  for (const marker of ['US', 'USA', '美国', '美股', 'NYSE', 'Nasdaq', 'NASDAQ', 'ADR', 'ADS', 'OTC']) {
    assert.deepEqual(usTickers(rent(`ABC.DE / ABC ${marker}`)).map((r) => r.ticker), ['ABC'], marker);
  }
  assert.deepEqual(usTickers(rent('MTRS（MTRS.ST）/ 瑞典 Nasdaq Stockholm')), []);
  assert.deepEqual(usTickers(rent(`${[...NON_TICKERS].join(' / ')} / A / ABCDEF`)), []);
  const parsed = rent('ABC / NYSE（来源：https://example.com/FAKE，2026-10-10）');
  assert.match(parsed[0].tickerText, /NYSE/);
  assert.deepEqual(usTickers([...parsed, ...parsed]).map((r) => r.ticker), ['ABC']);
  assert.equal(usTickers(rent('ABC / NYSE', '未填'))[0].purity, '—');
  assert.deepEqual(usTickers([]), []);
});
test('T7：合成快照的重要程度、缓解起点倒序、ID 顺序与长期停留', () => {
  const records = [
    ['C01', 4, null], ['C02', 3, '7—8 个季度'], ['C03', 3, '4—5 个季度'], ['C04', null, null],
    ['C05', 4, '8—9 个季度'], ['C06', 4, '8—9 个季度'], ['C07', 3, '6—7 个季度'],
  ];
  const snapshot = { 'constraints/_register.md': '## 01 环节\n' + table(['ID', '名称', '类型', '阶段', '公司', '级别'], records.map(([id]) => [id, '示例', '产能短缺', 'S2', '示例', 'A'])) };
  for (const [id, score, relief] of records) snapshot[`constraints/${id}.md`] = `# ${id}\n` + table(['字段', '值'], [
    ['阶段', 'S2 长期停留，标注 2026-10-10'], ['类型', id === 'C01' ? '技术垄断' : '产能短缺'],
    ['对象属性', id === 'C01' ? ATTRIBUTES[1] : ATTRIBUTES[0]], ['供需状态', '普遍紧张'],
    ['持久性评分', score === null ? '未填' : `${score}/5`], ['距缓解时间', relief ?? '未知'],
  ]) + '\n## 摘要\n- 【推断】一句依据。';
  const data = parseKnowledgeBase(snapshot), rows = conclusionRows(data);
  assert.deepEqual(rows.map((r) => r.entry.id), ['C05', 'C06', 'C02', 'C01', 'C07', 'C03', 'C04']);
  assert.deepEqual(rows.map((r) => r.importance.level), ['高', '高', '高', '高', '中', '中', '待定']);
  assert.ok(rows.every((r) => r.importance.reason && r.basis === '一句依据。'));
  assert.equal(rows.find((r) => r.entry.id === 'C02').reliefText, '2028Q3—2028Q4（推断）');
  assert.equal(rows.find((r) => r.entry.id === 'C03').reliefText, '2027Q4—2028Q1（推断）');
  assert.equal(rows.find((r) => r.entry.id === 'C01').type, '技术或生态垄断');
  assert.ok(rows.every((r) => r.stage === `S2 ${STAGE_NAMES.S2}`));
  assert.equal(rows.length, currentBinding(data).length);
  assert.ok(longStay(data).every((e) => rows.some((r) => r.entry.id === e.id)));
  assert.equal(importanceOf(null).level, '待定');
  assert.equal(importanceOf({ durability: 3, annotated: null, reliefQuarters: [7, 8] }).level, '中');
  assert.equal(importanceOf({ durability: null, annotated: '2026-10-10', reliefQuarters: [7, 8] }).level, '高');
  assert.equal(importanceOf({ durability: 2, annotated: null, reliefQuarters: null }).level, '待定');
});
test('T7：接下来表复用视图，未知窗口不猜日期，无美股展示前两家公司', () => {
  const rows = upcomingRows(kb);
  assert.deepEqual(rows.map((r) => r.entry.id), upcoming(kb).entries.map((e) => e.id));
  const silicon = rows.find((r) => r.entry.id === 'C21');
  const companies = silicon.entry.dossier.rent.slice(0, 2);
  assert.equal(silicon.noUs, `无美股；主要公司：${companies.map((r) => `${r.company}（${r.ticker}）`).join('、')}`);
  for (const row of rows) assert.equal(row.windowText, row.entry.dossier.next.window ? `${row.entry.dossier.next.window.join('—')}（推断）` : '未知');
  assert.deepEqual(conclusionRows(parseKnowledgeBase({})), []);
  assert.deepEqual(upcomingRows(parseKnowledgeBase({})), []);
  const minimal = parseKnowledgeBase({ 'constraints/_register.md': '## 01 环节\n' + table(['ID', '名称', '类型', '阶段', '公司', '级别'], [['C99', '示例', '', 'S2', '', 'B']]), 'constraints/C99.md': '# C99\n' + table(['字段', '值'], [['阶段', 'S2'], ['供需状态', '局部紧张']]) });
  const [row] = conclusionRows(minimal);
  assert.equal(row.basis, '未填'); assert.equal(row.reliefText, '未知'); assert.equal(row.type, '未填');
  assert.equal(row.noUs, '无美股；主要公司：未填（档案拿租者表待修复）'); assert.equal(row.importance.level, '待定');
});

test('汇报依据去掉字段前缀与证据标签，空表提示随拿租者数据修复自动消失', () => {
  const data = parseKnowledgeBase({
    'constraints/_register.md': '## 01 环节\n' + table(['ID', '名称', '类型', '阶段', '公司', '级别'], [['C99', '示例', '产能短缺', 'S2', '示例', 'B']]),
    'constraints/C99.md': '# C99\n' + table(['字段', '值'], [['阶段', 'S2'], ['供需状态', '局部紧张'], ['对象属性', '物理短缺']]) + '\n## 摘要\n- 【推断】阶段与一句依据：S2，供给受限；【事实】订单排满。',
  });
  const dossier = data.entries[0].dossier;
  assert.equal(conclusionRows(data)[0].basis, 'S2，供给受限；订单排满。');
  for (const [attribute, label] of [[ATTRIBUTES[0], '产能不够'], [ATTRIBUTES[1], '技术或生态垄断'], [ATTRIBUTES[2], '交付能力']]) {
    data.entries[0].attribute = attribute;
    assert.equal(conclusionRows(data)[0].type, label);
  }
  dossier.rent = parseRent(table(['公司', 'ticker', '占比', '纯度'], [['甲', '1111.T', '未填', '中'], ['乙', '2222.T', '未填', '中'], ['丙', '3333.T', '未填', '中']]));
  assert.equal(conclusionRows(data)[0].noUs, '无美股；主要公司：甲（1111.T）、乙（2222.T）');
  dossier.rent = rent('TEST / NYSE');
  assert.deepEqual(conclusionRows(data)[0].tickers.map((r) => r.ticker), ['TEST']);
  assert.doesNotMatch(conclusionRows(data)[0].noUs, /待修复/);
});
