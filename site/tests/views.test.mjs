import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';
import { loadKnowledgeBase, readSnapshot } from '../src/lib/load.ts';
import { parseKnowledgeBase, parseConstraint, parseChangelog } from '../src/lib/kb.ts';
import { migrationLayers, reliefWindow, quarterOf, quarterLabel, progressStats, recentChanges, reviewPassed, jobState } from '../src/lib/views.ts';
import { expectedPages, checkDist } from '../scripts/check-dist.mjs';
import { TIMELINE_AXIS, asOfQuarter, timelineRows, currentBinding, longStay, upcoming, expectedRelief, evolutionRange } from '../src/lib/views.ts';
const kb = loadKnowledgeBase();

// All T5 inputs are synthetic files; concurrent research edits cannot alter these cases.
function temporalSnapshot(t, records, updated = '2026-10-10') {
  const scratch = fileURLToPath(new URL('../.astro/', import.meta.url));
  mkdirSync(scratch, { recursive: true });
  const root = mkdtempSync(join(scratch, 't5-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  mkdirSync(join(root, 'constraints'));
  const table = (headers, rows) => `| ${headers.join(' | ')} |\n|${headers.map(() => '---').join('|')}|\n${rows.map((r) => `| ${r.join(' | ')} |`).join('\n')}`;
  const register = [...new Set(records.map((r) => r.segment ?? '01'))].map((segment) => `## ${segment} 环节\n${table(['ID', '名称', '类型', '阶段', '公司', '级别', '属性', '供需'], records.filter((r) => (r.segment ?? '01') === segment).map((r) => [r.id, r.id, '产能短缺', r.hypothesis ?? 'S1', '示例', r.grade ?? 'A', '物理短缺', '普遍紧张']))}`).join('\n');
  writeFileSync(join(root, 'constraints/_register.md'), `更新：${updated}\n${register}`);
  for (const r of records.filter((r) => !r.unfiled)) {
    const fields = table(['字段', '值'], [['阶段', r.stage ?? 'S2，标注 2026-10-09'], ['类型', r.type ?? '产能短缺'], ['供需状态', r.supply ?? '局部紧张'], ['距缓解时间', '2—5 个季度']]);
    const history = r.history ? `### 阶段历程\n${table(['阶段', '起点', '终点', '锚定事件', '主张性质', '来源'], r.history.map((h) => [...h, '售罄声明', '实绩', 'https://example.com，2024-05-02']))}\n` : '';
    const next = r.next ? `### 下一阶段观察窗\n${table(['项目', '值'], [['预计下一阶段', r.next[0]], ['观察窗', r.next[1]]])}\n` : '';
    const nodes = `### 缓解节点表\n${table(['节点', '状态', '日期', '主张性质', '来源'], [['量产', '排期', '2027-02-01', '指引', 'https://example.com，2026-10-01'], ['认证', '排期', '2027Q3', '计划', '来源'], ['未知', '未知', '未填', '', ''], ['非法', '排期', '2027-02-30', '', '']])}`;
    writeFileSync(join(root, `constraints/${r.id}-test.md`), `# ${r.id}\n${fields}\n${history}${next}${nodes}`);
  }
  return loadKnowledgeBase(root);
}

test('T5：asOfQuarter 仅取知识库最近日期，缺失或非法不猜当前季度', (t) => {
  assert.deepEqual(TIMELINE_AXIS, ['2022Q1', '2032Q4']);
  assert.equal(asOfQuarter(temporalSnapshot(t, [])), quarterOf('2026-10-10'));
  assert.equal(asOfQuarter(temporalSnapshot(t, [], '2027-01-01')), quarterOf('2027-01-01'));
  for (const updated of ['未填', '2027-02-30', '']) assert.equal(asOfQuarter({ updated }), null);
});
test('T5：timelineRows 三种 kind、历史未知起点、当前段、观察窗、缓解与日期节点', (t) => {
  const data = temporalSnapshot(t, [
    { id: 'C01', history: [['S1', '不详', '2024Q1'], ['S2', '2024Q2', '至今']], next: ['S4', '2027Q1—2027Q3'] },
    { id: 'C02' }, { id: 'C03', grade: 'C', unfiled: true },
  ]);
  const [history, current, registered] = timelineRows(data);
  assert.deepEqual([history.kind, current.kind, registered.kind], ['history', 'current-only', 'register-only']);
  assert.equal(history.segments[0].column, 1); assert.equal(history.segments[0].uncertain, true);
  assert.equal(history.current.start, quarterOf('2024-04-01')); assert.equal(history.current.end, asOfQuarter(data));
  assert.equal(history.projection.span, 3); assert.match(history.current.title, /售罄声明.*2024-05-02/);
  assert.equal(history.relief.label, '2027Q2—2028Q1'); assert.equal(history.relief.column, 22);
  assert.equal(history.nodes.length, 2); assert.equal(history.nodes[0].column, 21);
  assert.equal(current.current.span, 1); assert.equal(current.projection, null);
  assert.equal(registered.current.span, 1); assert.equal(registered.relief, null);
});
test('T5：缺标注日期不伪造当前段，超轴裁切且所有登记项恰好归组一次', (t) => {
  const data = temporalSnapshot(t, [{ id: 'C01', stage: 'S2' }, { id: 'C02', segment: '12' }, { id: 'C03', segment: '13' }, { id: 'C04', segment: '11' }, { id: 'C63', segment: '07' }]);
  const rows = timelineRows(data);
  assert.equal(rows.find((r) => r.entry.id === 'C01').current, null);
  assert.equal(rows.find((r) => r.entry.id === 'C63').layer, '人才');
  assert.deepEqual(rows.filter((r) => r.layer === '背景与延伸').map((r) => r.entry.id), ['C04', 'C02', 'C03']);
  assert.equal(new Set(rows.map((r) => r.entry.id)).size, data.entries.length);
  assert.equal(evolutionRange(2020 * 4, 2034 * 4).span, 44);
  assert.equal(evolutionRange(2033 * 4, 2034 * 4).visible, false);
  assert.equal(evolutionRange(2026 * 4, 2025 * 4).visible, false);
});
test('T5：当前只取档案 S2/S3 且紧张；技术垄断长期停留分列而不重复计数', (t) => {
  const data = temporalSnapshot(t, [
    { id: 'C01' }, { id: 'C02', stage: 'S3', supply: '普遍紧张' },
    { id: 'C03', type: '技术垄断', stage: 'S2 长期停留' },
    { id: 'C04', type: '技术垄断', next: ['维持 S2', '不适用'] },
    { id: 'C05', stage: 'S1' }, { id: 'C06', supply: '未填' },
    { id: 'C07', grade: 'C', hypothesis: 'S2', unfiled: true }, { id: 'C08', supply: '扩产爬坡' },
    { id: 'C09', next: ['维持 S2', '不适用'] },
  ]);
  assert.deepEqual(currentBinding(data).map((e) => e.id), ['C01', 'C02', 'C03', 'C04', 'C09']);
  assert.deepEqual(longStay(data).map((e) => e.id), ['C03', 'C04']);
  const long = new Set(longStay(data).map((e) => e.id));
  assert.equal(currentBinding(data).filter((e) => !long.has(e.id)).length + long.size, currentBinding(data).length);
});
test('T5：接下来含 S0/S1 与未来六季度边界，C 级登记 S0/S1 只入附录', (t) => {
  const data = temporalSnapshot(t, [
    { id: 'C01', stage: 'S0' }, { id: 'C02', stage: 'S1 到 S2' },
    { id: 'C03', next: ['S1', '2027Q1'] }, { id: 'C04', next: ['S2', '2028Q2'] },
    { id: 'C05', next: ['S2', '2028Q3'] }, { id: 'C06', next: ['S1', '2026Q4'] },
    { id: 'C07', next: ['S2', '2026Q3'] }, { id: 'C08', next: ['S1', '未知'] },
    { id: 'C09', grade: 'C', unfiled: true, hypothesis: 'S0' },
    { id: 'C10', grade: 'C', unfiled: true }, { id: 'C11', grade: 'D', unfiled: true },
    { id: 'C12', grade: 'C', unfiled: true, hypothesis: 'S2' },
  ]);
  assert.deepEqual(upcoming(data).entries.map((e) => e.id), ['C01', 'C02', 'C03', 'C04']);
  assert.deepEqual(upcoming(data).appendix.map((e) => e.id), ['C09', 'C10']);
  assert.deepEqual(upcoming({ ...data, updated: '未填' }).entries.map((e) => e.id), ['C01', 'C02']);
});
test('T5：预计供给响应只取下一阶段 S4，按起点排序，未知稳定置后', (t) => {
  const data = temporalSnapshot(t, [
    { id: 'C01', next: ['S4', '未知'] }, { id: 'C02', next: ['S4', '2028Q1'] },
    { id: 'C03', next: ['S4', '2027Q2'] }, { id: 'C04', next: ['S3', '2027Q1'] },
    { id: 'C05', stage: 'S4' }, { id: 'C06', next: ['S4', '未知'] },
  ]);
  assert.deepEqual(expectedRelief(data).map((e) => e.id), ['C03', 'C02', 'C01', 'C06']);
});

test('缓解窗口由标注季度计算，跨年、单季度与边界精确', () => {
  assert.equal(quarterLabel(quarterOf('2026-10-09')), '2026Q4');
  assert.equal(reliefWindow(kb.constraints.find((c) => c.id === 'C12')).label, '2027Q2—2028Q1');
  assert.equal(reliefWindow({ annotated: '2027-01-01', reliefQuarters: [1, 1] }).label, '2027Q2—2027Q2');
  assert.equal(reliefWindow({ annotated: '2026-10-01', reliefQuarters: [24, 24] }).column, 25);
  assert.equal(reliefWindow({ annotated: '2026-10-01', reliefQuarters: [24, 24] }).span, 1);
  const clipped = reliefWindow({ annotated: '2026-10-01', reliefQuarters: [23, 30] });
  assert.equal(clipped.clipped, true); assert.equal(clipped.span, 2);
  assert.equal(reliefWindow({ annotated: '2033-01-01', reliefQuarters: [1, 3] }).visible, false);
  assert.equal(reliefWindow({ annotated: null, reliefQuarters: [1, 3] }), null);
  assert.equal(reliefWindow({ annotated: '2026-10-01', reliefQuarters: [3, 1] }), null);
  for (const value of [null, '', '2026-13-01', '2026-02-30']) assert.equal(quarterOf(value), null);
});
test('标注日期不能被较晚的变更日志日期替代', () => {
  const c = parseConstraint('# 测试\n| 字段 | 值 |\n|---|---|\n| 阶段 | S2，标注日期 2026-10-09 |\n| 距缓解时间 | 2—5 季度 |\n## 变更日志\n- 2027-05-01：补充', 'C99-test.md');
  assert.equal(c.annotated, '2026-10-09'); assert.equal(c.updated, '2027-05-01');
  assert.equal(reliefWindow(c).label, '2027Q2—2028Q1');
});
test('迁移六层顺序、人才归属与不重复分配', () => {
  const layers = migrationLayers(kb);
  assert.deepEqual(layers.map((l) => l.title), ['算力芯片', '存储与封装', '互联与光', '电力、散热、土建', '材料、耗材、设备', '人才']);
  assert.ok(layers[5].entries.some((e) => e.id === 'C63'));
  const ids = layers.flatMap((l) => l.entries.map((e) => e.id));
  assert.equal(new Set(ids).size, ids.length);
});
test('Phase 第 4/8 节原文、任务倒序、可选公司目录与空字段', () => {
  assert.deepEqual(kb.phaseSections.map((s) => s.title), ['4. 阶段计划', '8. Phase 1 执行记录']);
  assert.match(kb.phaseSections[0].html, /Phase 0/);
  assert.match(kb.phaseSections[1].html, /执行记录/);
  const snapshot = parseKnowledgeBase({ 'tasks/jobs.json': JSON.stringify({ early: { started: '2026-01-01' }, late: { started: '2026-10-09' }, missing: null }), 'companies/example.md': '# 公司\n## 分析\n正文' });
  assert.deepEqual(snapshot.jobs.map((j) => j.name), ['late', 'early', 'missing']);
  assert.equal(snapshot.jobs[2].status, ''); assert.equal(snapshot.companies.length, 1);
  assert.deepEqual(parseKnowledgeBase({}).companies, []);
  assert.deepEqual(parseKnowledgeBase({}).phaseSections, []);
  assert.equal(jobState('failed').stage, 'S4'); assert.equal(jobState('').label, '未填');
});
test('A/B/C/D 完成度与审核分母来自档案实际审核', () => {
  // Grade assignments evolve with research; use a fixed snapshot for exact counts.
  const stats = progressStats({ entries: [
    { grade: 'A', dossier: { review: { verdict: '通过，附修改要求' } } },
    { grade: 'A', dossier: { review: { verdict: '不通过' } } },
    { grade: 'B', dossier: { review: null } }, { grade: 'B', dossier: null },
    { grade: 'C', dossier: null },
  ] });
  assert.deepEqual(stats.map((s) => s.total), [2, 2, 1, 0]);
  assert.deepEqual(stats.map((s) => s.filed), [2, 1, 0, 0]);
  assert.deepEqual(stats.map((s) => s.reviewed), [2, 0, 0, 0]);
  assert.equal(stats[0].passed, 1);
  assert.equal(reviewPassed('不通过'), false); assert.equal(reviewPassed('未通过'), false);
  assert.equal(reviewPassed('通过，附修改要求'), true);
  assert.equal(progressStats(parseKnowledgeBase({}))[0].total, 0);
});
test('F6：最近变更按字符截取前 100 字，直达变更日志且不修改原文', () => {
  const long = '更新🧪'.repeat(40);
  const fixture = { constraints: [{ id: 'C99', title: '示例', changelog: [
    { date: '2026-10-09', text: long }, { date: '2026-10-08', text: '短日志' },
  ] }] };
  const changes = recentChanges(fixture);
  assert.equal(Array.from(changes[0].text).length, 100);
  assert.equal(changes[0].text, Array.from(long).slice(0, 100).join(''));
  assert.equal(changes[0].href, '/c/C99/#变更日志');
  assert.equal(changes[1].text, '短日志');
  assert.equal(fixture.constraints[0].changelog[0].text, long);
  for (const change of recentChanges(kb)) {
    assert.ok(kb.constraints.find((c) => c.id === change.id).html.includes('id="变更日志"'));
  }
});
test('加粗日期日志不丢失；最近 30 条按日期倒序并有卡点来源', () => {
  assert.deepEqual(parseChangelog('- **2026-10-09：建档。**\n- 2026-10-10：修订'), [{ date: '2026-10-09', text: '建档。' }, { date: '2026-10-10', text: '修订' }]);
  const changes = recentChanges(kb);
  assert.equal(changes.length, 30);
  assert.ok(changes.every((c, i) => c.id && (i === 0 || c.date <= changes[i - 1].date)));
  for (const d of [...kb.reviews, ...kb.signals]) for (const section of d.sections) assert.ok(d.html.includes(`id="${section.id}"`));
});
test('check-dist 独立发现所有源页面，缺页 CLI 退出码为 1', () => {
  const scratch = fileURLToPath(new URL('../.astro/', import.meta.url));
  mkdirSync(scratch, { recursive: true });
  const root = mkdtempSync(join(scratch, 'check-dist-test-'));
  const dist = join(root, 'dist');
  try {
    for (const dir of ['constraints', 'map', 'reviews', 'signals', 'companies']) mkdirSync(join(root, dir));
    writeFileSync(join(root, 'constraints/C99-only-file.md'), '# 档案');
    writeFileSync(join(root, 'constraints/_register.md'), '| C98 | 未建档 |');
    writeFileSync(join(root, 'map/01-中文.md'), '# 环节');
    writeFileSync(join(root, 'reviews/2026-10-09.md'), '# 复盘');
    writeFileSync(join(root, 'signals/2026-10-09.md'), '# 信号');
    writeFileSync(join(root, 'signals/_funding-quality.md'), '# 付费与融资质量');
    writeFileSync(join(root, 'signals/_regional-power.md'), '# 区域电力与接入');
    assert.deepEqual(readSnapshot(root)['companies/example.md'], undefined);
    assert.deepEqual(parseKnowledgeBase(readSnapshot(root)).companies, []);
    assert.equal(expectedPages(root).length, 30); // Includes the full US comparison route as a required content page.
    assert.ok(expectedPages(root).includes('compare/us/index.html'));
    assert.ok(expectedPages(root).includes('framework/index.html'));
    assert.ok(expectedPages(root).includes('brief/index.html'));
    assert.ok(expectedPages(root).includes('brief/slides/index.html'));
    assert.ok(expectedPages(root).includes('brief/images/index.html'));
    assert.ok(expectedPages(root).includes('timeline/index.html'));
    assert.ok(expectedPages(root).includes('signals/_funding-quality/index.html'));
    assert.ok(expectedPages(root).includes('signals/_regional-power/index.html'));
    for (const page of expectedPages(root)) { mkdirSync(join(dist, page, '..'), { recursive: true }); writeFileSync(join(dist, page), '<html></html>'); }
    mkdirSync(join(dist, 'pagefind'));
    for (const asset of ['pagefind-ui.js', 'pagefind-ui.css', 'pagefind.js', 'pagefind-entry.json']) writeFileSync(join(dist, 'pagefind', asset), '');
    assert.deepEqual(checkDist(root, dist).missing, []);
    rmSync(join(dist, 'map/01-中文/index.html'));
    assert.deepEqual(checkDist(root, dist).missing, ['map/01-中文/index.html']);
    const cli = spawnSync(process.execPath, [fileURLToPath(new URL('../scripts/check-dist.mjs', import.meta.url)), root, dist], { encoding: 'utf8' });
    assert.equal(cli.status, 1); assert.match(cli.stderr, /01-中文/);
  } finally { rmSync(root, { recursive: true, force: true }); }
});
