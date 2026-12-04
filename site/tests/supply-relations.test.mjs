import test from 'node:test';
import assert from 'node:assert/strict';
import { parseSupplyRelations } from '../src/lib/supply-relations.ts';
import { readSnapshot, loadKnowledgeBase } from '../src/lib/load.ts';
import { parseKnowledgeBase } from '../src/lib/kb.ts';
const header = '## 关系清单\n| ID | 类型 | 关系 | 关联卡点 | 条件机制 | 支持条件 | 否定条件 | 基线与原窗 | 下一原件 |\n|---|---|---|---|---|---|---|---|---|\n';
const row = '| SD01 | 依赖 | 材料到交付 | C13, C13, C999 | 需客户资格 | 同规格交付增加 | 客户取消 |  |  |';

test('关系解析保留未知，去重关联并拒绝无效和重复记录', () => {
  assert.deepEqual(parseSupplyRelations(), []);
  assert.deepEqual(parseSupplyRelations('## 其他\n' + row), []);
  const [parsed] = parseSupplyRelations((header + row).replaceAll('\n', '\r\n'), ['C13']);
  assert.deepEqual(parsed.ids, ['C13']);
  assert.equal(parsed.baseline, '基线与原始窗口未知');
  assert.equal(parsed.next, '下一原件未限定');
  assert.deepEqual(parseSupplyRelations(header + row, ['C01']), []);
  assert.deepEqual(parseSupplyRelations(header + row + '\n' + row, ['C13']), []);
  assert.deepEqual(parseSupplyRelations(header + '| SD02 | incomplete |'), []);
  assert.deepEqual(parseSupplyRelations(header + row.replace('客户取消', ''), ['C13']), []);
  assert.equal(parseSupplyRelations(header + row + '\n## 其他\n' + row, ['C13']).length, 1);
});

test('关系补充层不改变阶段、评级、准入、审核或原扫描结果', () => {
  const snapshot = readSnapshot();
  const baseline = { ...snapshot };
  delete baseline['signals/_supply-dependencies.md'];
  const before = parseKnowledgeBase(baseline);
  const after = parseKnowledgeBase(snapshot);
  assert.deepEqual(after.entries, before.entries);
  assert.deepEqual(after.constraints, before.constraints);
  assert.deepEqual(after.indicators, before.indicators);
  assert.deepEqual(after.currentStatus, before.currentStatus);
  assert.deepEqual(after.latestScans, before.latestScans);
  assert.equal(after.constraints.filter(c => c.audit.current?.matches).length, 26);
});

test('真实关系覆盖全部九类线索，未知与归属边界显式保留', () => {
  const kb = loadKnowledgeBase();
  assert.equal(kb.supplyRelations.length, 9);
  for (const relation of kb.supplyRelations) {
    assert.ok(relation.support && relation.refutation && relation.next);
    assert.match(relation.baseline, /未知/);
    for (const id of relation.ids) assert.ok(kb.entries.some(entry => entry.id === id));
  }
  const r = id => kb.supplyRelations.find(row => row.id === id);
  assert.equal(r('SD03').ids.includes('C63'), false, '晶圆厂厂务不映射数据中心MEP');
  assert.match(r('SD04').mechanism, /部分相交/);
  assert.match(r('SD07').baseline, /Childress.*原窗.*保留/);
  assert.match(r('SD08').next, /C66.*金融观察/);
  assert.match(r('SD01').mechanism, /文章没有锁定具体材料/);
});
