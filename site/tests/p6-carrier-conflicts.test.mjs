import test from 'node:test';
import assert from 'node:assert/strict';
import { carrierConflicts } from '../src/lib/views.ts';

const conflicts = (access, ticker = '') => carrierConflicts({
  constraints: [{ id: 'C49', rent: [{ company: '合成载体格', ticker, access }] }],
});

const abb = 'ABB：本地 ABBN.SW／瑞士 SIX；ADR ABBNY（美国 OTC）；币种：CHF／ADR USD；流动性：未核实；准入：本地 ABBN.SW 已确认（章程可投市场）；ADR ABBNY（OTC）待确认';
const eaton = 'Eaton：本地 ETN／美国 NYSE；币种：USD；流动性：未核实；准入：已确认（章程可投市场）';
const schneider = 'Schneider Electric：本地 SU.PA／法国巴黎；ADR SBGSY（美国 OTC）；币种：EUR／ADR USD；流动性：未核实；准入：本地 SU.PA 已确认（章程可投市场）；ADR SBGSY（OTC）待确认';
const jinpan = '金盘科技：本地 688676.SS／A股；币种：CNY；流动性：未核实；准入：已确认（章程可投市场）';

test('P6：C49 合并字段按公司和载体隔离准入', () => {
  assert.deepEqual(conflicts([abb, eaton, schneider, jinpan].join('；')), []);
  assert.deepEqual(conflicts([abb, eaton, schneider, jinpan].join('\n')), []);
  assert.deepEqual(conflicts([abb, eaton].join(' ')), []);
  assert.deepEqual(conflicts('示例甲：OTC TEST；准入：待确认；示例乙：ETN／NYSE；准入：已确认'), []);
  assert.deepEqual(conflicts(abb), []);
  assert.equal(conflicts(abb.replace('（OTC）待确认', '（OTC）已确认')).length, 1);
  assert.equal(conflicts(abb.replace('（OTC）待确认', ' 已确认')).length, 1);
  assert.deepEqual(conflicts('本地 ABBN.SW 已确认；ADR ABBNY（OTC）待确认'), []);
  assert.deepEqual(conflicts('ADR ABBNY（OTC）；流动性：已确认；准入：待确认'), []);
});

const dualListing = '本地 300308.SZ／深圳 A股，人民币；本地 3308.HK／香港，港元；流动性：未核实；准入：A股 300308.SZ 已确认（章程可投市场）；港股 3308.HK 待确认';

test('P6：C30 中际旭创 A/H 准入分别判定', () => {
  assert.deepEqual(conflicts(dualListing, '300308.SZ 3308.HK'), []);
  assert.equal(conflicts(dualListing.replace('3308.HK 待确认', '3308.HK 已确认')).length, 1);
  const combinedInventory = dualListing.replace('；本地 3308.HK', '、3308.HK');
  assert.deepEqual(conflicts(combinedInventory, '300308.SZ 3308.HK'), []);
  assert.equal(conflicts(combinedInventory.replace('3308.HK 待确认', '3308.HK 已确认')).length, 1);
});

test('P6：OTC 的带日期确认仅适用于自身，非法日期不豁免', () => {
  const dated = '准入已确认（委托人 2026-10-10）';
  assert.deepEqual(conflicts('载体：OTC；' + dated), []);
  assert.deepEqual(conflicts(abb.replace('（OTC）待确认', '（OTC）' + dated)), []);
  assert.equal(conflicts(abb.replace('（OTC）待确认', '（OTC）准入已确认（委托人 2026-02-30）')).length, 1);
  assert.equal(conflicts(abb.replace('已确认（章程可投市场）', dated).replace('（OTC）待确认', '（OTC）已确认')).length, 1);
  assert.equal(conflicts(abb.replace('（OTC）待确认', '（OTC）' + dated) + '；' + schneider.replace('（OTC）待确认', '（OTC）已确认')).length, 1);
});

test('P6：整格已确认仍报 OTC 真冲突，单格多冲突只计一次', () => {
  const raw = '本地 ABBN.SW／SIX；ADR ABBNY（OTC）；准入：已确认（章程可投市场）';
  assert.equal(conflicts(raw).length, 1);
  assert.equal(conflicts('准入：已确认', 'OTC TEST').length, 1);
  assert.equal(conflicts('准入：已确认', '0700.HK').length, 1);
  assert.equal(conflicts(abb.replace('（OTC）待确认', '（OTC）已确认') + '；' + schneider.replace('（OTC）待确认', '（OTC）已确认')).length, 1);
  assert.equal(carrierConflicts({ companies: [{ slug: 'TEST', access: { raw }, tickers: [] }] }).length, 1);
  assert.deepEqual(conflicts(''), []);
});
