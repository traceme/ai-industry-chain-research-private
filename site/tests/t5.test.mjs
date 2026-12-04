import test from 'node:test';
import assert from 'node:assert/strict';
import { parseConstraint, parseStageHistory, parseNextStage, quarterIndex, quarterLabelOf } from '../src/lib/kb.ts';
import { quarterOf, quarterLabel } from '../src/lib/views.ts';

const history = (rows, level = '###') => `${level} 阶段历程\n| 阶段 | 起点 | 终点 | 锚定事件 | 主张性质 | 来源 |\n|---|---|---|---|---|---|\n${rows.map((r) => `| ${r} | 锚定事件 | 实绩 | [公告](https://example.com)，2024-05-02 |`).join('\n')}`;
const next = (stage, window) => `### 下一阶段观察窗\n| 项目 | 值 |\n|---|---|\n| 预计下一阶段 | ${stage} |\n| 观察窗 | ${window} |\n| 触发条件 | 合格量产 |\n| 反向路径 | 回到 S1 |\n| 依据 | 节点排期 |\n| 主张性质 | 推断 |`;

test('T5：季度工具与既有编号一致，非法季度返回 null', () => {
  assert.equal(quarterIndex('2024Q2'), 2024 * 4 + 1);
  assert.equal(quarterLabelOf(quarterIndex('2024Q2')), '2024Q2');
  assert.equal(quarterIndex('2026Q4'), quarterOf('2026-10-10'));
  assert.equal(quarterLabelOf(quarterIndex('2026Q4') + 1), quarterLabel(quarterOf('2027-01-01')));
  for (const value of ['2024Q0', '2024Q5', '2024Q10', 'Q1', '不详', '至今']) assert.equal(quarterIndex(value), null);
});
test('T5：合法历程、首行不详、末行至今与来源链接，支持任意标题层级', () => {
  for (const level of ['##', '###', '####']) {
    const rows = parseStageHistory(history(['S1 显现 | 不详 | 2024Q1', 'S2 确认 | 2024Q2 | 至今'], level));
    assert.equal(rows.length, 2);
    assert.deepEqual(rows.map(({ stage, start, end }) => [stage, start, end]), [['S1', '不详', '2024Q1'], ['S2', '2024Q2', '至今']]);
    assert.match(rows[0].source, /https:\/\/example.com/); assert.match(rows[0].source, /2024-05-02/);
  }
});
test('T5：缺节为空且不误取其他表或代码块，parseConstraint 接入', () => {
  const c = parseConstraint('# 空档案', 'C99-empty.md');
  assert.deepEqual(c.history, []); assert.equal(c.next.stage, null); assert.equal(c.next.window, null);
  assert.deepEqual(parseStageHistory('```md\n' + history(['S2 | 2024Q2 | 至今']) + '\n```'), []);
  const filled = parseConstraint('# 示例\n' + history(['S2 | 2024Q2 | 至今']) + '\n' + next('S4', '2027Q1—2027Q3'), 'C99.md');
  assert.equal(filled.history.length, 1); assert.equal(filled.next.stage, 'S4');
  const withFields = parseConstraint('# 示例\n| 字段 | 值 |\n|---|---|\n| 阶段 | S2，标注 2026-10-09 |\n' + history(['S2 | 2024Q2 | 至今']), 'C99.md');
  assert.equal(withFields.stage, 'S2'); assert.equal(withFields.annotated, '2026-10-09');
});
test('T5：非法季度、特殊端点位置、倒序与非法阶段只丢弃本行并警告文件名', (t) => {
  const warn = t.mock.method(console, 'warn', () => {});
  const rows = parseStageHistory(history(['S1 | 2023Q1 | 2024Q1', 'S2 | 2024Q5 | 2025Q1', 'S2 | 不详 | 2025Q1', 'S2 | 2025Q2 | 至今', 'S8 | 2025Q2 | 2025Q4', 'S2 | 2026Q2 | 2025Q4', 'S3 | 2026Q1 | 至今']), 'C99-invalid.md');
  assert.equal(rows.length, 2); assert.equal(warn.mock.calls.length, 5);
  assert.ok(warn.mock.calls.every((c) => c.arguments[0].includes('C99-invalid.md')));
});
test('T5：观察窗区间、单季度、未知、不适用与维持优先于 S 码', () => {
  for (const separator of ['—', '–', '-', '到', '至']) assert.deepEqual(parseNextStage(next('S4', `2027Q1${separator}2027Q3`)).window, ['2027Q1', '2027Q3']);
  assert.deepEqual(parseNextStage(next('S1 到 S2', '2027Q2')).window, ['2027Q2', '2027Q2']);
  assert.equal(parseNextStage(next('S1 到 S2', '2027Q2')).stage, 'S1');
  assert.deepEqual(parseNextStage(next('S4', '【推断】2027Q1—2027Q3（依节点排期）')).window, ['2027Q1', '2027Q3']);
  assert.equal(parseNextStage(next('S4', '未知（2027Q1 排期尚未核实）')).window, null);
  for (const value of ['未知（无排期）', '不适用（技术垄断）']) {
    const result = parseNextStage(next('维持 S2（长期停留）', value));
    assert.equal(result.stage, '维持'); assert.equal(result.window, null); assert.equal(result.windowText, value);
    assert.equal(result.trigger, '合格量产'); assert.equal(result.reverse, '回到 S1'); assert.equal(result.basis, '节点排期'); assert.equal(result.claim, '推断');
  }
  assert.equal(parseNextStage(next('待定', '未知')).stage, '待定');
});
test('T5：观察窗部分非法仍保留原文与触发条件，不降级成单季度', (t) => {
  const warn = t.mock.method(console, 'warn', () => {});
  for (const value of ['2027Q1—2027Q5', '2027Q2—2027Q1', '2027Q10']) {
    const result = parseNextStage(next('S4', value), 'C99-bad-next.md');
    assert.equal(result.window, null); assert.equal(result.windowText, value); assert.equal(result.stage, 'S4'); assert.equal(result.trigger, '合格量产');
  }
  assert.equal(parseNextStage(next('S9', '未知'), 'C99-bad-next.md').stage, null);
  assert.equal(warn.mock.calls.length, 4);
  assert.ok(warn.mock.calls.every((c) => c.arguments[0].includes('C99-bad-next.md')));
});
