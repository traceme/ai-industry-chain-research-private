import test from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { KB_ROOT, loadKnowledgeBase } from '../src/lib/load.ts';
import { parseConstraint, parseKnowledgeBase, parseRegister, parseRejected, inferMarket, inferMarkets, extractTickers, parseRent, normalizeStage, sourceLink, renderMarkdown, purityOf, typeGroup, typeSymbol } from '../src/lib/kb.ts';

const kb = loadKnowledgeBase();
const reviewBody = '## 研究质量指标\n| 指标 | 本期 |\n|---|---|\n| 误判 | 1 |\n\n## 被否定的候选与假说\n- 候选不成立';

test('最新复盘：同日优先上一次引用链的链尾，日期优先于链尾', () => {
  const files = {
    'reviews/2026-10-10-phase4.md': reviewBody,
    'reviews/2026-10-10-goal-review.md': '# 复盘\n\n上一次：reviews/2026-10-10-phase4.md（深研）。\n\n' + reviewBody,
  };
  for (const snapshot of [files, Object.fromEntries(Object.entries(files).reverse())]) {
    const data = parseKnowledgeBase(snapshot);
    assert.equal(data.qualityReview.slug, '2026-10-10-goal-review');
    assert.equal(data.rejectedReview.slug, '2026-10-10-goal-review');
  }
  const later = parseKnowledgeBase({ ...files, 'reviews/2026-10-11.md': reviewBody });
  assert.equal(later.qualityReview.slug, '2026-10-11');
  assert.equal(later.rejectedReview.slug, '2026-10-11');
});

test('最新复盘：无法区分链尾时回退 slug 降序，包括循环引用', () => {
  for (const cycle of [false, true]) {
    const data = parseKnowledgeBase({
      'reviews/2026-10-10-a.md': (cycle ? '上一次：reviews/2026-10-10-z.md\n\n' : '') + reviewBody,
      'reviews/2026-10-10-z.md': (cycle ? '上一次：reviews/2026-10-10-a.md\n\n' : '') + reviewBody,
    });
    assert.equal(data.qualityReview.slug, '2026-10-10-z');
    assert.equal(data.rejectedReview.slug, '2026-10-10-z');
  }
});

test('最新复盘：质量与否定各自跳过空解析结果，缺节或全部为空时容错', () => {
  const data = parseKnowledgeBase({
    'reviews/2026-10-09.md': reviewBody,
    'reviews/2026-10-10-z.md': reviewBody,
    'reviews/2026-10-10-a.md': '上一次：reviews/2026-10-10-z.md\n\n## 研究质量指标\n| 指标 | 本期 |\n|---|---|\n\n## 被否定的候选与假说\n\n',
    'reviews/2026-10-11.md': '## 研究质量指标\n\n## 被否定的候选与假说\n最新段落',
    'reviews/2026-10-12.md': '# 缺少两节',
  });
  assert.equal(data.qualityReview.slug, '2026-10-10-z');
  assert.equal(data.rejectedReview.slug, '2026-10-11');
  assert.deepEqual(data.rejected, ['最新段落']);
  const empty = parseKnowledgeBase({ 'reviews/2026-10-10.md': '## 研究质量指标\n\n## 被否定的候选与假说\n\n' });
  assert.equal(empty.qualityReview, null);
  assert.equal(empty.rejectedReview, null);
});

test('否定节：无列表时逐个非空段落解析，保留段内换行并去掉首尾空白', () => {
  assert.deepEqual(parseRejected('## 被否定的候选与假说\n\n  第一段\n续行  \n\n \n第二段  \n\n## 后续\n不属于否定节'), ['第一段\n续行', '第二段']);
  assert.deepEqual(parseRejected('## 被否定的候选与假说\n说明段落\n\n- 列表条目'), ['列表条目']);
  assert.deepEqual(parseRejected('## 被否定的候选与假说\n\n'), []);
  assert.deepEqual(parseRejected('# 缺节'), []);
});

test('真实仓库：历史否定记录保留，质量与反证读取最新有内容的复盘', () => {
  assert.ok(kb.rejected.length >= 1);
  assert.ok(kb.reviews.some((review) => review.slug === '2026-10-10-goal-review'));
  assert.equal(kb.rejectedReview.slug, '2026-10-21-weekly-evidence-review');
  assert.equal(kb.qualityReview.slug, '2026-11-06-project-review-and-next-priorities');
  const companies = kb.quality.find((row) => row.metric === '完成分部桥与现金流配对的公司数');
  assert.match(companies.current, /历史完整0\/22沿用/);
  assert.match(companies.note, /未重启P14/);
});

test('F5：C09 Hanmi 仅归韩国，交易所名称不能成为美股 ticker', () => {
  const hanmi = kb.constraints.find((c) => c.id === 'C09').highPurity.find((r) => r.company.includes('Hanmi'));
  assert.deepEqual(hanmi.markets, ['韩国']);
  assert.equal(hanmi.ticker, '042700.KS');
});
test('F5：C11 台积电同时归台湾与美国，ticker 不含 TWSE', () => {
  const tsmc = kb.constraints.find((c) => c.id === 'C11').highPurity.find((r) => r.company.includes('台积电'));
  assert.deepEqual(tsmc.markets, ['台湾', '美国']);
  assert.equal(tsmc.ticker, '2330.TW / TSM');
});
test('F5：代码形态优先，交易所兜底，双上市与未知市场保留', () => {
  const cases = {
    '日本': ['东京', 'Prime', 'TSE'], '韩国': ['KOSPI', 'KOSDAQ', 'KRX'], '台湾': ['TWSE', 'TPEx', '台湾'],
    '美国': ['NYSE', 'Nasdaq'], 'A股': ['上交所', '深交所', '科创板'], '香港': ['港交所'],
    '欧洲': ['Euronext', 'Xetra', 'Borsa', 'SIX', 'Wiener'],
  };
  for (const [market, exchanges] of Object.entries(cases)) for (const exchange of exchanges) {
    assert.deepEqual(extractTickers(exchange), [], exchange);
    const [rent] = parseRent(`| 公司 | ticker | 占比 | 纯度 |\n|---|---|---|---|\n| 示例 | ${exchange} | 未填 | 高 |`);
    assert.deepEqual(rent.markets, [market], exchange);
  }
  assert.deepEqual(inferMarkets('042700.KS / KOSPI / NYSE'), ['韩国']);
  assert.deepEqual(inferMarkets('ASML.AS / ASML / Nasdaq'), ['欧洲', '美国']);
  assert.deepEqual(inferMarkets('TWSE / NYSE'), ['台湾', '美国']);
  assert.deepEqual(extractTickers('A ABCDE ABCDEF'), ['A', 'ABCDE']);
  for (const value of ['未核实', '123.T', '12345.KS', '1234567.SZ', 'abc', 'ABCDEF']) assert.deepEqual(inferMarkets(value), [], value);
  assert.deepEqual(inferMarkets('私有'), ['未上市']);
});
test('真实仓库：档案数等于 constraints/C*.md 文件数', () => {
  const files = readdirSync(join(KB_ROOT, 'constraints')).filter((f) => /^C.*\.md$/.test(f));
  assert.ok(files.length > 0);
  assert.equal(kb.constraints.length, files.length);
});
test('真实仓库：C12 stage 为 S3，durability 为 3', () => {
  const c = kb.constraints.find((c) => c.id === 'C12');
  assert.equal(c.stage, 'S3');
  assert.equal(c.durability, 3);
});
test('真实仓库：C16 highPurity 含 ASML', () => {
  assert.ok(kb.constraints.find((c) => c.id === 'C16').highPurity.some((r) => r.company === 'ASML'));
});
test('真实仓库：登记表数量跟随实际 C 行且不少于 82，D01—D06 单独作为需求指标', () => {
  const count = [...readFileSync(join(KB_ROOT, 'constraints/_register.md'), 'utf8').matchAll(/^\|\s*C\d+\s*\|/gm)].length;
  assert.ok(count >= 82);
  assert.equal(kb.register.length, count);
  assert.equal(new Set(kb.register.map((r) => r.id)).size, count);
  const demandCount = [...readFileSync(join(KB_ROOT, 'constraints/_register.md'), 'utf8').matchAll(/^\|\s*D\d+\s*\|/gm)].length;
  assert.equal(kb.demand.length, demandCount);
  assert.deepEqual(kb.demand.slice(0, 6).map((d) => d.id), ['D01', 'D02', 'D03', 'D04', 'D05', 'D06']);
});
test('C12 兼容审核后的 H3/列表拿租者，保留中、中、低与审核结论', () => {
  const c = kb.constraints.find((c) => c.id === 'C12');
  assert.deepEqual(c.reliefQuarters, [2, 5]);
  assert.equal(c.rent.length, 3);
  assert.deepEqual(c.rent.map((r) => r.purity), ['中', '中', '低']);
  assert.equal(c.highPurity.length, 0);
  assert.ok(c.rent[0].ticker.includes('2330.TW'));
  assert.equal(c.rent[1].ticker, '3711.TW / ASX'); // SPIL in the following explanatory sentence is not a ticker.
  assert.equal(c.summary.length, 5);
  assert.ok(!c.summary.some((s) => s.includes('【')));
  assert.equal(c.review.verdict, '通过，附 4 条修改要求，与后续档案一并批量退回。');
  assert.ok(c.changelog.length >= 2);
});
test('B 级简档保留未核实状态，不编造持久性与缓解区间', () => {
  const c = kb.constraints.find((c) => c.id === 'C07');
  assert.equal(c.stage, 'S2');
  assert.equal(c.durability, null);
  assert.equal(c.reliefQuarters, null);
  assert.equal(c.rent.length, 5);
  assert.equal(c.rent[2].ticker, '285A.T');
  assert.match(c.html, /data-purity="低"/);
});
test('完全缺字段的档案与缺目录快照可以解析', () => {
  const c = parseConstraint('# 空档案\n\n## 机制\n未填', 'C99-empty.md');
  assert.equal(c.stage, '待定');
  assert.equal(c.durability, null);
  assert.equal(c.reliefQuarters, null);
  assert.deepEqual(c.summary, []);
  assert.deepEqual(c.rent, []);
  assert.deepEqual(c.changelog, []);
  assert.equal(c.review, null);
  const empty = parseKnowledgeBase({});
  assert.deepEqual(empty.constraints, []);
  assert.deepEqual(empty.jobs, []);
  assert.deepEqual(empty.reviews, []);
  assert.deepEqual(empty.signals, []);
});
test('不把登记假设覆盖到档案阶段', () => {
  const c = kb.entries.find((e) => e.id === 'C12');
  const register = readFileSync(join(KB_ROOT, 'constraints/_register.md'), 'utf8');
  const row = register.split('\n').find((line) => /^\|\s*C12\s*\|/.test(line));
  assert.equal(c.hypothesis, row.split('|')[4].trim());
  assert.equal(c.dossier.stage, kb.constraints.find((entry) => entry.id === 'C12').stage);
  const fixture = parseKnowledgeBase({
    'constraints/_register.md': '## 01 算力\n| ID | 名称 | 类型 | 阶段 | 公司 | 级别 |\n|---|---|---|---|---|---|\n| C99 | 示例 | 产能短缺 | S3 到 S4 | 公司 | A |',
    'constraints/C99-test.md': '# 示例\n| 字段 | 值 |\n|---|---|\n| 阶段 | S2 |',
  }).entries[0];
  assert.equal(fixture.hypothesis, 'S3 到 S4');
  assert.equal(fixture.dossier.stage, 'S2');
  assert.equal(fixture.stage, 'S2');
  assert.equal(normalizeStage('无阶段'), '待定');
  assert.equal(normalizeStage('【推断】S2，S3 待确认'), 'S2');
});
test('市场映射覆盖规定后缀，区分日本字母数字代码与美国', () => {
  const cases = { '285A.T': '日本', '000660.KS': '韩国', '042700.KQ': '韩国', '2330.TW': '台湾', '6488.TWO': '台湾',
    '600000.SS': 'A股', '000001.SZ': 'A股', '0522.HK': '香港', 'ASML.AS': '欧洲', 'ENR.DE': '欧洲', 'SU.PA': '欧洲',
    'TPRO.MI': '欧洲', 'VACN.SW': '欧洲', 'ATS.VI': '欧洲', 'RR.L': '欧洲', 'MTRS.ST': '欧洲', 'ASML': '未填', '私有': '未上市' };
  for (const [ticker, market] of Object.entries(cases)) assert.equal(inferMarket(ticker), market, ticker);
});
test('业务与集团评级取第一个评级，在 note 保留限定原文', () => {
  const c = parseConstraint('# 纯度\n## 谁拿租\n| 公司 | ticker | 占比 | 纯度 | 备注 |\n|---|---|---|---|---|\n| 示例 | TEST | 未核实 | 业务高／集团低 | 原文 |', 'C99-purity.md');
  assert.equal(c.highPurity.length, 1);
  assert.equal(c.rent[0].purity, '高');
  assert.equal(c.rent[0].purityText, '业务高／集团低');
  assert.match(c.rent[0].note, /业务高／集团低/);
});
test('F1：首评级不受后续最高修饰影响，C05 与 C12 均无高纯度', () => {
  assert.equal(purityOf('【推断】**中**，组内相对最高'), '中');
  assert.equal(purityOf('【事实】高；集团低'), '高');
  assert.equal(purityOf('低，业务集中度高'), '低');
  assert.equal(purityOf('未核实，可能高'), '未填');
  assert.deepEqual(kb.constraints.find((c) => c.id === 'C05').highPurity, []);
  assert.deepEqual(kb.constraints.find((c) => c.id === 'C12').highPurity, []);
});
test('F2：垄断与寡头优先于短缺，其余类型保留其他', () => {
  for (const type of ['技术垄断', '技术寡头', '技术双寡头', '产能短缺，寡头', '寡头']) {
    assert.equal(typeGroup(type), '技术垄断'); assert.equal(typeSymbol(type), '◆');
  }
  assert.equal(typeSymbol('短缺受益'), '●');
  assert.equal(typeSymbol('政策型'), '○');
  assert.equal(typeSymbol(), '○');
});
test('F3/F4：PHASE 第一行优先，登记假设计数只含未建档项', () => {
  assert.equal(kb.phase, readFileSync(join(KB_ROOT, 'docs/PHASE.md'), 'utf8').split(/\r?\n/)[0].trim());
  assert.equal(parseKnowledgeBase({ 'docs/PHASE.md': '研究方维护的状态\n第二行' }).phase, '研究方维护的状态');
  assert.equal(parseKnowledgeBase({}).phase, '未填');
  assert.equal(kb.hypothesisCount, kb.entries.filter((e) => !e.dossier).length);
  const filedIds = new Set(readdirSync(join(KB_ROOT, 'constraints')).map((name) => name.match(/^(C\d+).*\.md$/)?.[1]).filter(Boolean));
  assert.equal(kb.hypothesisCount, kb.register.filter((entry) => !filedIds.has(entry.id)).length);
});
test('Markdown 表格正确处理转义竖线；忽略代码块中的登记行', () => {
  const source = '## 01 算力\n| ID | 名称 | 类型 | 阶段 | 公司 | 级别 |\n|---|---|---|---|---|---|\n| C01 | A \\| B | 技术垄断 | S2 | 示例 | A |\n\n```md\n## 02 伪标题\n| C02 | 错误 | 类型 | S2 | 示例 | A |\n```';
  const rows = parseRegister(source);
  assert.equal(rows.length, 1);
  assert.equal(rows[0].name, 'A | B');
  assert.equal(rows[0].segmentId, '01');
});
test('H2 目录有唯一锚点，正文标题对应同一锚点', () => {
  const c = parseConstraint('# 标题\n## 机制\n正文\n## 机制\n补充', 'C99-test.md');
  assert.deepEqual(c.sections.map((s) => s.id), ['机制', '机制-1']);
  for (const s of c.sections) assert.ok(c.html.includes(`id="${s.id}"`));
});
test('相对 Markdown 链接转为站内路由，中文 slug 保留', () => {
  assert.equal(sourceLink('../map/07-电力.md', 'constraints/C48-turbines.md'), '/map/07-电力/');
  assert.equal(sourceLink('08-散热与数据中心基础设施.md', 'map/07-电力.md'), '/map/08-散热与数据中心基础设施/');
  assert.equal(sourceLink('../constraints/C12-cowos-soic.md#机制', 'map/03-先进制程与封装.md'), '/c/C12/#机制');
  assert.equal(sourceLink('../constraints/_register.md#07-电力', 'map/07-电力.md'), '/ledger/');
  assert.equal(sourceLink('../templates/constraint.md', 'constraints/C12-cowos-soic.md'), null);
  assert.equal(sourceLink('https://example.com/file.md', 'map/07-电力.md'), 'https://example.com/file.md');
  assert.ok(!renderMarkdown('<script>alert(1)</script>').includes('<script>'));
});
test('研究正文的公司链接可点击并保留公司文件名和章节锚点', () => {
  for (const source of ['constraints/C16-euv-lithography.md', 'signals/_evidence-series.md', 'reviews/2026-10-15-next-phase-review.md']) {
    const html = renderMarkdown('[EUV机型收入与Intel验收复核](../companies/ASML.md#验收)', source);
    assert.match(decodeURI(html), /href="\/companies\/ASML\/#验收"/);
    assert.doesNotMatch(html, /source-reference/);
  }
  assert.equal(sourceLink('2330-TW.md', 'companies/ASML.md'), '/companies/2330-TW/');
  assert.equal(sourceLink('../templates/company.md', 'companies/ASML.md'), null);
});
test('结构层、任务、设计文档、复盘与信号供 T2 直接复用', () => {
  assert.ok(kb.maps.length >= 13);
  const power = kb.maps.find((m) => m.slug === '07-电力');
  assert.ok(power.ids.includes('C48'));
  assert.ok(power.html.includes('/map/08-散热与数据中心基础设施/'));
  assert.ok(kb.jobs.some((j) => j.name === 'C12' && j.job === '' && j.status && j.started)); // 发布快照仅保留进度，排除执行标识。
  assert.match(kb.design, /Phase 1/);
  for (const d of [...kb.reviews, ...kb.signals].filter((d) => /^\d{4}-\d{2}-\d{2}/.test(d.slug))) assert.match(d.date, /^\d{4}-\d{2}-\d{2}$/);
});

test('公司身份：Nasdaq GM是市场层级，独立GM代码仍可识别', () => {
  assert.deepEqual(extractTickers('AAOI／Nasdaq GM'), ['AAOI']);
  assert.deepEqual(extractTickers('GM／NYSE'), ['GM']);
});
test('公司身份：澳洲交易所ASX不等于日月光ADR', () => {
  assert.deepEqual(extractTickers('LYC.AX, ASX'), []);
  assert.deepEqual(extractTickers('NXT（NXT.AX）/ 澳大利亚 ASX'), ['NXT']);
  assert.deepEqual(extractTickers('3711.TW / ASX'), ['3711.TW', 'ASX']);
  assert.deepEqual(extractTickers('ASX／NYSE ADS'), ['ASX']);
});
test('公司身份：旁注中的ticker字样不能生成跨公司拿租者', () => {
  const rents = parseRent('### 相邻环节与名单调整\n- 载体与准入：ADR ABBNY；ADR SBGSY\n- 【事实】ABB，ticker 核验（来源：https://example.com）已出售相关业务。');
  assert.deepEqual(rents, []);
  assert.ok(!kb.constraints.find(c => c.id === 'C49').rent.some(r => r.company === '相邻环节与名单调整'));
});
