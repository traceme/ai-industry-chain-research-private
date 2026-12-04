import test from 'node:test';
import assert from 'node:assert/strict';
import { carrierConflicts, staleness, predictionLedger } from '../src/lib/views.ts';

test('P4：按原始载体格计冲突，准入覆写不能掩盖冲突；缺格仍审计台湾本地', () => {
  const rent = (ticker, access = '') => ({ ticker, access });
  const constraints = [{ id: 'C01', rent: [
    rent('0700.HK', '载体：港股；准入：已确认'),
    rent('TEST', '载体：OTC；准入：已确认'),
    rent('2330.TW'),
    rent('6488.TWO', '准入：待确认'),
    rent('0700.HK', '准入已确认（委托人 2026-10-09）'),
    rent('TEST', '载体：OTC；准入已确认（委托人 2026-02-30）'),
    rent('2330.TW', '准入：暂不交易'),
    rent('TSM', '载体：台湾 ADR；准入：已确认'),
    rent('0700.HK', '流动性：已确认；准入：待确认'),
    rent('TEST', '载体：OTC；准入：待确认'),
  ] }];
  const companies = [{ slug: 'OTC', name: '示例', tickers: [], access: { admission: '待确认', raw: '载体：OTC；准入：已确认' } }];
  assert.equal(carrierConflicts({ constraints, companies }).length, 6);
  assert.equal(carrierConflicts({ constraints: [{ rent: [rent('2330.TW 0700.HK', '准入：已确认')] }] }).length, 1);
  assert.deepEqual(carrierConflicts({}), []);
  assert.deepEqual(carrierConflicts({ constraints: [{}], companies: [{}] }), []);
});

test('P4：过期提示含合成跨年日期、10 天边界、未知及未来日期', () => {
  const kb = { latestScan: { date: '2026-12-25' } };
  assert.deepEqual(staleness(kb, '2027-01-04'), { date: '2026-12-25', days: 10, stale: false });
  assert.deepEqual(staleness(kb, '2027-01-05'), { date: '2026-12-25', days: 11, stale: true });
  assert.equal(staleness(kb, '2026-12-24').days, 0);
  assert.equal(staleness(kb, '2026-02-30').days, null);
  assert.deepEqual(staleness({}, '2026-10-10'), { date: null, days: null, stale: false });
});

test('P4：节点季度偏差对提前、延后、缺实际同等保留，条件逐字保留', () => {
  const result = predictionLedger({ updated: '2026-10-10', constraints: [{ id: 'C01', nodes: [
    { node: '提前', status: '排期', date: '预计 2026Q2 → 实际 2026-03-31' },
    { node: '延后', status: '排期', date: '预计 2026Q2 → 实际 2026-07-01' },
    { node: '缺实际', status: '排期', date: '2026-10-09' },
    { node: '当日', status: '排期', date: '2026-10-10' },
  ] }], watchlist: [{ id: 'C01', exit: '【推断】价格连续两季下降，重审论点。' }] });
  assert.deepEqual(result[0].entries.map((v) => v.deviation), [-1, 1, null]);
  assert.equal(result[4].entries[0].text, '【推断】价格连续两季下降，重审论点。');
  assert.deepEqual(predictionLedger({}).map((g) => g.entries.length), [0, 0, 0, 0, 0]);
});
