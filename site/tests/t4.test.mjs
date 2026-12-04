import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { loadKnowledgeBase, readSnapshot } from '../src/lib/load.ts';
import { ATTRIBUTES, CHAIN_GROUPS, PANEL_CATEGORIES, parseConstraint, parseRegister, parseKnowledgeBase, parseNodes, parseRent, parseIndicators, parsePanel, parseQuality, parseRejected, attributeSymbol, typeSymbol, stripEvidence } from '../src/lib/kb.ts';
import { panelCards } from '../src/lib/views.ts';

const kb = loadKnowledgeBase();
const table = (headers, rows) => `| ${headers.join(' | ')} |\n| ${headers.map(() => '---').join(' | ')} |\n${rows.map((row) => `| ${row.join(' | ')} |`).join('\n')}`;
const fields = (rows) => `# 示例\n${table(['字段', '值'], rows)}`;
const register = (extra = []) => `## 01 算力\n${table(['ID', '名称', '类型', '阶段', '公司', '级别', ...extra.map(([key]) => key)], [['C01', '测试', '技术垄断', 'S2', '公司', 'A', ...extra.map(([, value]) => value)]])}`;

test('T4：对象属性取主属性，状态取正文首枚举，保留证据原文', () => {
  const attribute = '次：物理短缺；主：技术-生态收费权；依据：生态壁垒';
  const pricing = '【推断】预期：待核验；置信度低；2026-10-09';
  const c = parseConstraint(fields([['对象属性', attribute], ['供需状态', '【推断】扩产爬坡；局部紧张待缓解'], ['优势状态', '【推断】增强，之前验证中'], ['定价与证据状态', pricing]]), 'C99.md');
  assert.equal(c.attribute, '技术-生态收费权'); assert.equal(c.attributeText, attribute);
  assert.equal(c.supply, '扩产爬坡'); assert.equal(c.advantage, '增强'); assert.equal(c.pricing, pricing);
  for (const a of ATTRIBUTES) assert.equal(parseConstraint(fields([['对象属性', `主：${a}；依据`]]), 'C99.md').attribute, a);
});

test('T4：缺字段与空字段退回未填，未评估定价为 null，缺节点为空', () => {
  for (const text of ['# 空档案', fields([['对象属性', ''], ['供需状态', ''], ['优势状态', ''], ['定价与证据状态', '']])]) {
    const c = parseConstraint(text, 'C99.md');
    for (const key of ['attribute', 'attributeText', 'supply', 'advantage', 'pricing']) assert.equal(c[key], '未填', key);
    assert.deepEqual(c.nodes, []);
  }
  assert.equal(parseConstraint(fields([['定价与证据状态', '【推断】未评估，尚待证据']]), 'C99.md').pricing, null);
  const empty = parseKnowledgeBase({});
  for (const key of ['indicators', 'panel', 'quality', 'rejected', 'ledgers']) assert.deepEqual(empty[key], []);
  assert.equal(empty.latestScan, null);
});

test('T4：六列与九列登记表兼容，三维状态不改前六列', () => {
  const old = parseRegister(register())[0];
  const newer = parseRegister(register([['对象属性', '区域交付权+次：物理短缺'], ['供需状态', '局部紧张'], ['优势状态', '稳定']]))[0];
  for (const key of ['id', 'name', 'type', 'hypothesis', 'holders', 'grade', 'segment', 'segmentId']) assert.equal(newer[key], old[key]);
  for (const key of ['attribute', 'supply', 'advantage']) assert.equal(old[key], '未填');
  assert.deepEqual([newer.attribute, newer.supply, newer.advantage], ['区域交付权', '局部紧张', '稳定']);
});

test('T4：空章节及缺登记章节均保留十七层，map 无 C 行仍可关联', () => {
  assert.deepEqual(CHAIN_GROUPS, { '需求与回报': ['11', '16'], '技术供给': ['01', '02', '03', '04', '05', '10', '14', '15'], '交付条件': ['06', '07', '08', '09', '17'], '延伸与背景': ['12', '13'] });
  for (const text of ['', '## 14 AI 运行软件\n\n索引层\n\n## 17 资金合同与交付']) {
    const data = parseKnowledgeBase({ 'constraints/_register.md': text, 'map/14-软件.md': '# 14 软件\n只做索引' });
    assert.equal(data.segments.length, 17); assert.equal(new Set(data.segments.map((s) => s.id)).size, 17);
    assert.equal(data.segments.find((s) => s.id === '14').map.slug, '14-软件');
    assert.equal(data.entries.length, 0);
  }
});

test('T4：档案三维状态优先，档案缺项回退登记值', () => {
  const data = parseKnowledgeBase({ 'constraints/_register.md': register([['对象属性', '物理短缺'], ['供需状态', '普遍紧张'], ['优势状态', '稳定']]), 'constraints/C01-test.md': fields([['供需状态', '扩产爬坡']]) });
  assert.deepEqual([data.entries[0].attribute, data.entries[0].supply, data.entries[0].advantage], ['物理短缺', '扩产爬坡', '稳定']);
});

test('T4：六属性符号与缺属性时的旧类型符号', () => {
  assert.deepEqual(ATTRIBUTES.map((a) => attributeSymbol(a)), ['●', '◆', '▲', '○', '□', '△']);
  assert.equal(attributeSymbol('未填', '技术寡头'), '◆');
  assert.equal(attributeSymbol('', '产能短缺'), '●');
  assert.equal(attributeSymbol(), '○');
});

test('T4：六节点解析三种状态，空格回退且不会误取后续表格', () => {
  const names = ['设备到厂', '合格量产', '客户认证', '同规格交期或价格松动', '供应商利润兑现', '市场预期变化'];
  const text = `# 档案\n## 供给响应\n### 缓解节点表\n${table(['节点', '状态', '日期', '主张性质', '来源'], names.map((n, i) => [n, ['已发生', '排期', '未知'][i % 3], i ? '' : '2026-10-09', '实绩', '[公告](https://example.com/a)']))}\n### 其他表\n${table(['公司', '指标'], [['不属于节点', '9']])}`;
  const nodes = parseNodes(text);
  assert.equal(nodes.length, 6); assert.deepEqual(nodes.map((n) => n.node), names);
  assert.deepEqual(nodes.slice(0, 3).map((n) => n.status), ['已发生', '排期', '未知']);
  assert.equal(nodes[1].date, '未填'); assert.match(nodes[0].source, /https:\/\/example.com\/a/);
  assert.deepEqual(parseNodes('# 无节点'), []);
});

test('T4：拿租者第六列及旧五列表/H3 列表均兼容', () => {
  const cols = ['公司', 'ticker', '占比', '纯度', '备注'];
  const [old] = parseRent(table(cols, [['示例', 'TEST', '20%', '高', '来源']]));
  assert.equal(old.access, '未填'); assert.equal(old.accessPending, false);
  const [rent] = parseRent(table([...cols, '载体与准入'], [['示例', 'TEST', '20%', '高', '来源', '美元载体，准入待确认']]));
  assert.equal(rent.accessPending, true); assert.equal(rent.access, '美元载体，准入待确认'); assert.equal(rent.purity, old.purity);
  assert.equal(parseRent('### 公司\n- ticker：TEST\n- 暴露纯度：高\n- 载体与准入：准入待确认')[0].accessPending, true);
});

test('T4：扫描清单十列与旧八列位置正确，最后两列缺失不猜测', () => {
  const cols = ['指标 ID', '卡点', '指标口径', '来源', '频率', '规则', '最近读数', '日期'];
  const row = ['C01-1', 'C01', '收入', '来源', '季', '规则', '未取', '2026-10-09'];
  const [old] = parseIndicators(table(cols, [row]));
  assert.equal(old.panel, '未填'); assert.equal(old.status, '未填');
  const [item] = parseIndicators(table([...cols, '面板类别', '状态'], [[...row, PANEL_CATEGORIES[0], '本周未取']]));
  assert.deepEqual(item, { id: 'C01-1', cid: 'C01', metric: '收入', freq: '季', reading: '未取', date: '2026-10-09', panel: PANEL_CATEGORIES[0], status: '本周未取' });
  assert.equal(parseIndicators(table(cols, [['D14-1', ...row.slice(1)]])).length, 1);
});

test('T4：本周面板支持十类标题、列表项、多行与缺段', () => {
  const headings = `## 本周面板\n${PANEL_CATEGORIES.map((c, i) => `### ${i + 1}. ${c}\n变化${i}\n\n例外${i}`).join('\n')}\n## 附录\n不要混入`;
  const result = parsePanel(headings);
  assert.equal(result.length, 10); assert.equal(result[0].category, PANEL_CATEGORIES[0]);
  assert.match(result[0].text, /变化0[\s\S]*例外0/); assert.ok(!result.at(-1).text.includes('不要混入'));
  const list = parsePanel(`## 3. 本周面板\n- **${PANEL_CATEGORIES[0]}**：没有新增\n  延续核验\n- ${PANEL_CATEGORIES[1]}：未知`);
  assert.equal(list.length, 2); assert.match(list[0].text, /没有新增[\s\S]*延续核验/); assert.equal(list[1].text, '未知');
  assert.deepEqual(parsePanel('## 阶段变动候选\n无'), []);
  assert.deepEqual(parsePanel('```md\n## 本周面板\n### 合格产能\n伪面板\n```'), []);
});

test('T4：最新扫描日期/文件名排序，旧面板不填入新扫描，账本独立', () => {
  const data = parseKnowledgeBase({ 'signals/2026-10-08-scan.md': '## 本周面板\n- 合格产能：旧变化', 'signals/2026-10-09-scan-a.md': '# A', 'signals/2026-10-09-scan-b.md': '# B\n## 阶段变动候选\n- C01 待审\n## 立即复核\n- C02 新证据', 'signals/2026-10-10-observation.md': '# 普通信号', 'signals/_scan-list.md': '# 清单', 'signals/_delivery-ledger.md': '# 账本' });
  assert.equal(data.latestScan.slug, '2026-10-09-scan-b'); assert.deepEqual(data.panel, []);
  assert.match(data.stageCandidates, /C01/); assert.match(data.immediateReview, /C02/);
  assert.equal(data.signals.length, 4); assert.equal(data.ledgers.length, 2);
  assert.ok(data.ledgers.every((d) => d.slug.startsWith('_') && d.html !== undefined && d.title));
  assert.ok(kb.signals.every((d) => !d.slug.startsWith('_')));
});

test('T4：面板固定十卡，状态别名与未知分别计数，不把未填算成未取', () => {
  const statuses = ['有读数', '部分读数', '本周未取', '需订阅', '季度待发布', '未填'];
  const cards = panelCards({ indicators: statuses.map((status) => ({ panel: PANEL_CATEGORIES[0], status })), panel: [] });
  assert.equal(cards.length, 10); assert.equal(cards[0].count, 6);
  assert.deepEqual(cards[0].statuses.map((s) => s.count), [1, 1, 1, 1, 1, 1]);
  assert.equal(cards[0].text, '未知'); assert.equal(cards[1].count, 0);
  const actual = panelCards(kb);
  assert.equal(actual.reduce((sum, c) => sum + c.count, 0), kb.indicators.filter((i) => PANEL_CATEGORIES.includes(i.panel)).length);
});

test('T4：质量与否定假说各取最近含相应段落的复盘，缺单元格不抛错', () => {
  const quality = `## 5. 研究质量指标\n${table(['指标', '本期', '上期', '备注'], [['误判', '2', '', '待核验']])}`;
  const rejected = '## 被否定的候选与假说\n- **候选 A**：反证成立\n  补充依据\n1. 候选 B：不构成短缺\n## 后续\n- 不要混入';
  assert.deepEqual(parseQuality(quality), [{ metric: '误判', current: '2', previous: '未填', note: '待核验' }]);
  assert.deepEqual(parseRejected(rejected), ['候选 A：反证成立 补充依据', '候选 B：不构成短缺']);
  const data = parseKnowledgeBase({ 'reviews/2026-10-06.md': quality + '\n' + rejected, 'reviews/2026-10-07.md': quality.replace('2', '3'), 'reviews/2026-10-08.md': rejected.replace('候选 A', '候选 C'), 'reviews/2026-10-09.md': '# 无新增段落' });
  assert.equal(data.qualityReview.slug, '2026-10-07'); assert.equal(data.quality[0].current, '3');
  assert.equal(data.rejectedReview.slug, '2026-10-08'); assert.match(data.rejected[0], /候选 C/);
});

test('T4：真实 C43 使用技术升级口径，A 级字段及实际扫描行数可读', () => {
  const c43 = kb.constraints.find((c) => c.id === 'C43');
  assert.match(stripEvidence(c43.type), /^技术升级/); assert.equal(typeSymbol(c43.type), '○');
  const a = kb.entries.find((e) => e.grade === 'A' && e.dossier?.attribute !== '未填');
  assert.ok(a); assert.ok(ATTRIBUTES.includes(a.dossier.attribute));
  const source = readSnapshot()['signals/_scan-list.md'];
  const ids = [...source.matchAll(/^\|\s*([CD]\d+-\d+)\s*\|/gm)].map((match) => match[1]);
  assert.deepEqual(kb.indicators.map((indicator) => indicator.id), ids);
  assert.ok(ids.some((id) => id.startsWith('D')));
});

test('T4：390px 单列阅读与主题色复用的静态布局约束', () => {
  const css = readFileSync(new URL('../src/styles/global.css', import.meta.url), 'utf8');
  assert.match(css, /\.chain-groups\s*\{[^}]*grid-template-columns: minmax\(0, 2fr\) minmax\(0, 1fr\)/);
  assert.match(css, /@media \(max-width: 760px\)[\s\S]*\.chain-group\[data-group\] \.group-segments\s*\{[^}]*grid-template-columns: minmax\(0, 1fr\)/);
  assert.match(css, /\.chain-group \.chip-name\s*\{[^}]*white-space: normal/);
  for (const state of ['已发生', '排期', '未知']) assert.ok(css.includes(`[data-node-status='${state}']`));
  assert.match(css, /\.status-badges \.pill\s*\{[^}]*white-space: normal/);
});
