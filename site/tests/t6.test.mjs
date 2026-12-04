import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { loadKnowledgeBase, readSnapshot } from '../src/lib/load.ts';
import { parseBrief, parseWatchlist, parseKnowledgeBase } from '../src/lib/kb.ts';
import { briefKpis } from '../src/lib/views.ts';

const files = readSnapshot(), kb = loadKnowledgeBase();
const table = (headers, rows) => `| ${headers.join(' | ')} |\n|${headers.map(() => '---').join('|')}|\n${rows.map((r) => `| ${r.join(' | ')} |`).join('\n')}`;

test('P15：产业汇报标题、十节结构、文首日期与证据边界', () => {
  const brief = parseBrief(files['docs/BRIEF.md']);
  assert.equal(brief.title, 'AI产业链全景、卡点分布与轮动节奏');
  const sourceDate = files['docs/BRIEF.md'].match(/^更新：(\d{4}-\d{2}-\d{2})/m)?.[1];
  assert.ok(sourceDate, '真实汇报须声明更新日期');
  assert.equal(brief.updated, sourceDate);
  assert.deepEqual(brief.sections.map((s) => s.title), ['汇报结论', '全景依赖与覆盖边界', '卡点分布：按机制与证据判断', '关键链条：机制、角色与验证', '轮动节奏：四条时间线', '五条条件迁移路径', '情景、反证与会议讨论', '跟踪计划与证据边界', '主要来源与口径', '附录口径与术语']);
  assert.equal((brief.sections[0].html.match(/<li>/g) ?? []).length, 5);
  assert.match(brief.sections[2].html, /尚不能判断/);
  assert.match(brief.sections[4].html, /不能组合成统一轮动日历/);
  assert.deepEqual(kb.brief, brief);
});
test('T6：BRIEF 按 H2 分节、代码伪标题忽略、表格仅去标签且不改措辞', () => {
  const brief = parseBrief('# 标题\n更新：2026-10-10\n## 方法\n【推断】原文\n### 子节\n正文\n```md\n## 伪标题\n```\n## 里程碑\n' + table(['日期', '事项'], [['2026-10-10', '【事实】**原文**，A/B 保留。']]));
  assert.equal(brief.updated, '2026-10-10');
  assert.deepEqual(brief.sections.map((s) => s.title), ['方法', '里程碑']);
  assert.match(brief.sections[0].html, /【推断】原文/);
  assert.match(brief.sections[1].html, /<strong>原文<\/strong>，A\/B 保留。/);
  assert.ok(!brief.sections[1].html.includes('【事实】'));
  assert.equal(parseBrief('## 一句话\n更新：2030-01-01').updated, '未填');
});
test('T6：缺 BRIEF/watchlist 容错，根文件与 docs 快照均接入', (t) => {
  const root = mkdtempSync(join(tmpdir(), 'brief-snapshot-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const empty = loadKnowledgeBase(root);
  assert.deepEqual(empty.brief, { title: '未填', sections: [], updated: '未填' });
  assert.deepEqual(empty.watchlist, []);
  assert.deepEqual(parseBrief(), empty.brief);
  assert.deepEqual(parseWatchlist(), []);
  mkdirSync(join(root, 'docs'));
  writeFileSync(join(root, 'docs/BRIEF.md'), '# 临时汇报\n更新：2026-10-10\n## 一句话\n原文');
  writeFileSync(join(root, 'watchlist.md'), table(['卡点', '类型'], [['[C99 示例](constraints/C99.md)', '区域交付权']]));
  assert.equal(loadKnowledgeBase(root).brief.title, '临时汇报');
  assert.equal(loadKnowledgeBase(root).watchlist[0].id, 'C99');
});
test('T6：真实 watchlist 九行、链接 ID/名称与完整论点/阶段保留', () => {
  const rows = parseWatchlist(files['watchlist.md']);
  assert.equal(rows.length, 9);
  assert.deepEqual(rows.map((r) => r.id), ['C20', 'C02', 'C11', 'C68', 'C16', 'C17', 'C49', 'C52', 'C65']);
  assert.equal(rows[0].name, '先进封装设备');
  assert.equal(rows.at(-1).thesis, '租赁确认不等于实收；剩余工程及优先资本请求权决定普通股现金。');
  assert.equal(rows.at(-1).stage, 'S1 到 S2');
  assert.equal(rows.at(-1).verified, '2026-10-18（整理；读数日期见证据卡）');
  assert.equal(rows[4].targets, 'ASML／阿姆斯特丹');
  for (const row of rows) {
    assert.equal(row.href, `/c/${row.id}/`);
    assert.ok(Object.values(row).every((v) => !v.includes('【')));
  }
  assert.deepEqual(kb.watchlist, rows);
});
test('T6：watchlist 缺列/空列退回未填，ID 来自链接文字而非目标路径', () => {
  const source = table(['卡点', '类型', '阶段'], [
    ['[C99 **示例**](constraints/C01-other.md)', '【推断】技术整合'],
    ['[C98](constraints/C98.md)', '', ''],
    ['C97 非链接', '错误'], ['[无 ID](constraints/C96.md)', '错误'],
  ]);
  const rows = parseWatchlist(source);
  assert.equal(rows.length, 2);
  assert.equal(rows[0].id, 'C99'); assert.equal(rows[0].name, '示例');
  assert.equal(rows[0].type, '技术整合');
  for (const key of ['stage', 'targets', 'thesis', 'entry', 'exit', 'access', 'verified']) assert.equal(rows[0][key], '未填');
  assert.equal(rows[1].name, '未填');
  assert.deepEqual(parseWatchlist('```md\n' + source + '\n```'), []);
});
test('T6：watchlist Markdown 链接、转义竖线、标签与强调正确转为纯文本', () => {
  const source = table(['卡点', '类型', '阶段', '标的', '论点'], [['[C99 示例](x.md)', '【推断】技术整合', 'S2晚期【推断】', '[公司](https://example.com)', '【假设】**中性**；A \\| B，不改措辞。']]);
  const [row] = parseWatchlist(source);
  assert.equal(row.stage, 'S2晚期'); assert.equal(row.targets, '公司');
  assert.equal(row.thesis, '中性；A | B，不改措辞。');
});
test('T6：briefKpis 所有数值等于知识库计数，级别不混入 D 指标', () => {
  const values = Object.fromEntries(briefKpis(kb).map((k) => [k.id, k.value]));
  assert.deepEqual(values, {
    register: kb.register.length, dossiers: kb.constraints.length,
    ...Object.fromEntries(['A', 'B', 'C', 'D'].map((grade) => [`grade-${grade}`, kb.register.filter((e) => e.grade === grade).length])),
    companies: kb.companies.length, watchlist: kb.watchlist.length, indicators: kb.indicators.length,
    ledgers: kb.ledgers.length, reviews: kb.reviews.length, maps: kb.maps.length, updated: kb.updated,
  });
  assert.equal(['A', 'B', 'C', 'D'].reduce((sum, grade) => sum + values[`grade-${grade}`], 0), values.register);
});
test('T6：空知识库 KPI 为零与未填，不拿固定结构层数伪造文件计数', () => {
  for (const kpi of briefKpis(parseKnowledgeBase({}))) assert.equal(kpi.value, kpi.id === 'updated' ? '未填' : 0);
});
