/** K1 / 2026-10-10 兼容取舍：
 * 旧档案缺「代码与市场」时读 H1，数字代码可借文件名补后缀；缺核验字段不借变更日填充。
 * supply 沿用首段枚举（旧视图用精确比较），完整分段由 supplySegments 保留。
 * 范围外是 admission 的额外标记，含义为「范围外·待确认」，不会提升成已确认。
 * 来源计数按括注计，URL 去重不代表独立性；扫描 cid 归一到 C/D 编号，重复披露不合并。
 * 变更窗口以最近扫描日往前 28 天为下限，包含其后已写入档案的变更。
 */
import test from 'node:test';
import assert from 'node:assert/strict';
import { readSnapshot } from '../src/lib/load.ts';
import {
  parseCompany, parseAccess, parseMarkets, parseMapMeta, parseSupplySegments, parseSourceNote,
  parseScanItems, parseCandidates, parseGlossary, evidenceTags, stripEvidence, parseKnowledgeBase,
} from '../src/lib/kb.ts';

const table = (headers, rows) => `| ${headers.join(' | ')} |\n| ${headers.map(() => '---').join(' | ')} |\n${rows.map((r) => `| ${r.join(' | ')} |`).join('\n')}`;
const fields = (rows) => table(['字段', '值'], rows);
const snapshot = readSnapshot();
const rules = parseMarkets(snapshot['docs/MARKETS.md']);
const kb = parseKnowledgeBase(snapshot);

test('P2：前缀载体语法保留档案主载体与全部次载体', () => {
  // Data wins: ASML's profile primary is Amsterdam; targets chooses its US carrier separately.
  const asml = parseCompany(snapshot['companies/ASML.md'], 'companies/ASML.md', rules);
  assert.deepEqual(asml.tickers, [
    { ticker: 'ASML', market: '欧洲', primary: true },
    { ticker: 'ASML', market: '美国', primary: false },
  ]);
  const tsm = parseCompany(snapshot['companies/2330-TW.md'], 'companies/2330-TW.md', rules);
  assert.deepEqual(tsm.tickers, [
    { ticker: '2330.TW', market: '台湾', primary: true },
    { ticker: 'TSM', market: '美国', primary: false },
  ]);
  const besi = parseCompany(snapshot['companies/BESI-AS.md'], 'companies/BESI-AS.md', rules);
  assert.deepEqual(besi.tickers, [
    { ticker: 'BESI', market: '欧洲', primary: true },
    { ticker: 'BESIY', market: '美国', primary: false },
  ]);
  for (const slug of ['ASML', '2330-TW', 'BESI-AS']) {
    assert.equal(parseCompany(snapshot[`companies/${slug}.md`], `${slug}.md`).tickers.filter((t) => t.primary).length, 1);
  }
  const multiple = parseCompany('# Example\n' + fields([['代码与市场', '主载体：AAA／Euronext Amsterdam；其他载体：BBBBY／OTC（说明；不分割）、CCC／Nasdaq']]), 'AAA.md', rules);
  assert.deepEqual(multiple.tickers.map((t) => t.ticker), ['AAA', 'BBBBY', 'CCC']);
  assert.equal(multiple.tickers.filter((t) => t.primary).length, 1);
});

test('T8 company：结构字段、首条论点、去重 URL 与渲染兼容', () => {
  const text = '# 示例（OLD，Nasdaq）\n' + fields([
    ['代码与市场', '2330.TW, TWSE；TSM, NYSE ADR'], ['最近核验日', '2026-10-09'],
    ['关联卡点', '[C11](../constraints/C11.md)、C12、C11'], ['暴露纯度', '【推断】高；集团中'],
    ['载体与准入', '载体：TSM／NYSE ADR；币种：USD；流动性：未核实；准入：已确认'],
    ['市值与估值快照', '2026-10-08（来源：https://example.com/a，2026-10-09）'],
  ]) + '\n## 论点与反证\n- 论点：【推断】有壁垒。\n- 论点：不取第二条\n- 反证：替代。\n- 研究触发：认证。\n## 变更日志\n- 2026-10-10：建档。\n[来源](https://example.com/a)';
  const c = parseCompany(text, 'companies/TEST.md', rules);
  assert.equal(c.slug, 'TEST'); assert.equal(c.name, '示例'); assert.match(c.title, /OLD/);
  assert.deepEqual(c.tickers.map((t) => [t.ticker, t.market, t.primary]), [['2330.TW', '台湾', false], ['TSM', '美国', true]]);
  assert.deepEqual(c.markets, ['台湾', '美国']); assert.deepEqual(c.constraintIds, ['C11', 'C12']);
  assert.equal(c.verifiedAt, '2026-10-09'); assert.equal(c.valuationDate, '2026-10-08');
  assert.equal(c.purity, '高'); assert.equal(c.access.currency, 'USD');
  assert.equal(c.thesis, '【推断】有壁垒。'); assert.equal(c.counter, '替代。'); assert.equal(c.trigger, '认证。');
  assert.equal(c.sourceCount, 1); assert.equal(c.changes[0].date, '2026-10-10');
  assert.ok(c.html.includes('论点与反证')); assert.equal(c.sections.length, 2);
});

test('T8 company：全角、双括号、多载体与无后缀旧 H1', () => {
  for (const [h1, file, codes] of [
    ['台积电 (2330-TW, 台湾证券交易所；TSM, NYSE ADR)', '2330-TW.md', ['2330.TW', 'TSM']],
    ['BE Semiconductor Industries（BESI） (BESI, Euronext Amsterdam)', 'BESI-AS.md', ['BESI']],
    ['DISCO (6146, 东京 Prime)', '6146-T.md', ['6146.T']],
    ['Applied Digital（APLD，Nasdaq）', 'APLD.md', ['APLD']],
  ]) {
    for (const mappings of [[], rules]) {
      const c = parseCompany(`# ${h1}`, file, mappings);
      assert.deepEqual(c.tickers.map((t) => t.ticker), codes);
      assert.ok(c.tickers.every((t) => t.market !== '未填'));
    }
  }
});

test('T8 company：缺字段、非法日期与畸形表不借其他日期', () => {
  const c = parseCompany('# 空公司\n| 坏表\n## 变更日志\n- 2026-10-10：更新', 'empty.md');
  for (const key of ['verifiedAt', 'valuationDate', 'purity', 'thesis', 'counter', 'trigger']) assert.equal(c[key], '未填');
  assert.deepEqual(c.tickers, []); assert.deepEqual(c.constraintIds, []); assert.equal(c.access.admission, '未填');
  assert.equal(parseCompany('# 空\n' + fields([['最近核验日', '2026-99-99']]), 'empty.md').verifiedAt, '未填');
  assert.deepEqual(parseCompany().sections, []);
});

test('T8 markets：解析标签、后缀、状态；缺失和坏表为空', () => {
  assert.equal(rules.length, 17);
  assert.ok(rules.some((r) => r.label === '港' && r.markers === '.HK' && r.admission === '待确认'));
  assert.deepEqual(parseMarkets(), []); assert.deepEqual(parseMarkets('| 破损 | 表 |'), []);
  assert.deepEqual(parseMarkets(table(['市场标签', '国家或地区', '交易所', '代码后缀或标记', '准入状态'], [['测试', '测试国', 'TESTEX', '.ZZ', '错误']])), []);
});

test('T8 access：五条硬规则与带日期的确认句', () => {
  for (const mappings of [[], rules]) {
    assert.equal(parseAccess('2330.TW；准入：已确认', '', mappings).admission, '暂不交易');
    for (const value of ['0522.HK；准入：已确认', 'OTC NSANY；准入：已确认', 'OTC；准入已确认（委托人）']) {
      assert.equal(parseAccess(value, '', mappings).admission, '待确认');
    }
    assert.equal(parseAccess('0522.HK；准入已确认（委托人 2026-10-09）', '', mappings).admission, '已确认');
    assert.equal(parseAccess('OTC；准入已确认（委托人 2026-99-99）', '', mappings).admission, '待确认');
    assert.equal(parseAccess('HPS.A／TSX；准入：已确认', '', mappings).admission, '范围外');
    assert.equal(parseAccess('', '香港', mappings).admission, '未填');
  }
  for (const value of ['XYZ.TO', 'XYZ.TA', 'XYZ.AX', 'XYZ.SI', 'XYZ.SR']) assert.equal(parseAccess(value, '', rules).admission, '范围外');
  const raw = '载体：本地 TEST／NYSE；币种：USD；流动性：已核实（2026-10-09）；准入：已确认';
  assert.deepEqual(parseAccess(raw), { vehicle: '本地 TEST／NYSE', currency: 'USD', liquidity: '已核实（2026-10-09）', admission: '已确认', raw });
  assert.equal(parseAccess('载体：TEST；流动性：活跃；准入：不明').liquidity, '未核实');
  assert.equal(parseAccess('载体：TEST；流动性：未核实（此前已核实）').liquidity, '未核实');
  assert.equal(parseAccess('NYSE').admission, '未填');
  assert.equal(parseAccess('载体：本地普通股；说明：0522.HK；准入：已确认', '', rules).admission, '待确认');
  assert.equal(parseAccess('准入：已确认', '台湾', rules).admission, '暂不交易');
  assert.equal(parseAccess('准入：已确认', '香港', rules).admission, '待确认');
  assert.equal(parseAccess('2330／TWSE；准入：已确认', '', rules).admission, '暂不交易');
});

test('T8 markets：合成后缀规则来自快照且互不污染', () => {
  const market = table(['市场标签', '国家或地区', '交易所', '代码后缀或标记', '准入状态'], [['范围外', '示例国', 'ZEX', '.ZZ', '范围外·待确认']]);
  const file = '# 示例 (CODE.ZZ, ZEX)\n' + fields([['载体与准入', '载体：CODE.ZZ；准入：已确认']]);
  const first = parseKnowledgeBase({ 'docs/MARKETS.md': market, 'companies/CODE.md': file });
  assert.equal(first.companies[0].tickers[0].market, '范围外');
  assert.equal(first.companies[0].access.admission, '范围外');
  const fallback = parseKnowledgeBase({ 'companies/CODE.md': '# 公司 (TEST, NYSE)' });
  assert.equal(fallback.companies[0].tickers[0].market, '美国');
  assert.deepEqual(fallback.markets, []);
  const rentText = '# 卡点\n## 谁拿租\n' + table(['公司', 'ticker', '占比', '纯度'], [['示例', 'CODE.ZZ', '未填', '中']]);
  assert.deepEqual(parseKnowledgeBase({ 'docs/MARKETS.md': market, 'constraints/C01.md': rentText }).constraints[0].rent[0].markets, ['范围外']);
});

test('T8 map：定位、两种条目与去链接迁移首条', () => {
  const text = '# 02 存储\n定位：[输入](x.md)到输出。\n## 卡点在哪\n- C05｜HBM：良率约束。\n- C48 重型燃气轮机：交付约束。\n- C99 没有冒号\n## 迁移逻辑（推断）\n- 本环节缓解后：检查[电力](07.md)。\n- 不取第二条';
  const meta = parseMapMeta(text, '02.md');
  assert.deepEqual(meta, { position: '输入到输出。', why: { C05: '良率约束。', C48: '交付约束。' }, next: '检查电力。' });
  assert.equal(parseMapMeta(text.replace('缓解后：', '缓解：')).next, meta.next);
  assert.deepEqual(parseMapMeta(), { position: '未填', why: {}, next: '未填' });
  assert.deepEqual(parseMapMeta('```md\n## 卡点在哪\n- C01 测试：伪条目\n```').why, {});
  assert.equal(parseMapMeta('```md\n定位：伪定位\n```').position, '未填');
});

test('T8 supply：首段优先，括注分号不拆，缺失与畸形保留', () => {
  const value = 'HBM：局部紧张（韩国；客户甲，2026-10-09）；DDR：缓解（全球）';
  assert.deepEqual(parseSupplySegments(value), [
    { label: 'HBM', state: '局部紧张', note: '韩国；客户甲，2026-10-09' }, { label: 'DDR', state: '缓解', note: '全球' },
  ]);
  assert.deepEqual(parseSupplySegments(), []); assert.deepEqual(parseSupplySegments('未填'), []);
  assert.deepEqual(parseSupplySegments('???'), [{ label: '未填', state: '未填', note: '???' }]);
  assert.equal(parseSupplySegments('HBM：局部紧张（韩国（客户甲））')[0].note, '韩国（客户甲）');
  const files = { 'constraints/_register.md': '## 02 存储\n' + table(['ID', '名称', '类型', '阶段', '公司', '级别', '属性', '供需'], [['C05', 'HBM', '短缺', 'S2', '示例', 'A', '', value]]) };
  const data = parseKnowledgeBase(files);
  assert.equal(data.entries[0].supply, '局部紧张'); assert.deepEqual(data.entries[0].supplySegments, parseSupplySegments(value));
  files['constraints/C05.md'] = '# HBM\n' + fields([['供需状态', '先进：扩产爬坡；旧代：过剩']]);
  assert.equal(parseKnowledgeBase(files).entries[0].supplySegments[0].state, '扩产爬坡');
});

test('T8 source：两段、三段、链接括注、去重及非法日期', () => {
  const text = '（来源：https://example.com/a，2026-10-09，独立）（来源：[公告](https://example.com/a)，2026-10-08，转述）（来源：https://example.com/b，2026-10-07）';
  assert.deepEqual(parseSourceNote(text), { urls: ['https://example.com/a', 'https://example.com/b'], dated: 3, independent: 1, relayed: 1 });
  assert.deepEqual(parseSourceNote(), { urls: [], dated: 0, independent: 0, relayed: 0 });
  assert.equal(parseSourceNote('（来源：https://example.com/a，2026-99-99，转述）').dated, 0);
  assert.equal(parseSourceNote('（来源：缺 URL，2026-10-09，独立）').independent, 0);
  assert.equal(parseSourceNote('（来源：https://example.com/a，2026-10-09').urls.length, 0);
});

test('T8 scan：候选、立即复核、多 cid、指标截断后仍取完整来源', () => {
  const text = '## 阶段变动候选\n- C01、C02：【推断】复核。\n  继续说明。\n## 立即复核\n- C05：【事实】合同变化。\n## 读数\n' + table(['指标', '正文'], [
    ['D01-1', `【事实】【计算】首次补录${'读数'.repeat(100)}（来源：https://example.com/a，2026-10-08，独立）`],
    ['C02-2', '本周未取'], ['C03', '非指标'], ['C04-1', ''],
  ]);
  const items = parseScanItems(text, '2026-10-09');
  assert.deepEqual(items.map((i) => [i.cid, i.kind]), [['C01', '候选'], ['C02', '候选'], ['C05', '立即复核'], ['D01', '指标'], ['C02', '指标']]);
  assert.equal(Array.from(items[3].text).length, 160); assert.equal(items[3].source, 'https://example.com/a');
  assert.equal(items[3].sourceDate, '2026-10-08'); assert.ok(items[3].tags.includes('首次补录'));
  assert.ok(items[4].tags.includes('本周未取')); assert.equal(items[2].claim, '合同');
  assert.deepEqual(parseScanItems('', '2026-10-09'), []); assert.deepEqual(parseScanItems(text, 'bad-date'), []);
  assert.deepEqual(parseScanItems('## 阶段变动候选\n本周无。', '2026-10-09'), []);
});

test('T8 kb：只取最近四份扫描，包含窗口内档案和公司变更', () => {
  const files = Object.fromEntries(['01', '02', '03', '04', '05'].map((day) => [`signals/2026-10-${day}-scan.md`, table(['指标', '读数'], [['C01-1', '【事实】读数']])]));
  files['constraints/C01.md'] = '# 卡点\n## 变更日志\n- 2026-09-01：太旧\n- 2026-10-04：阶段复核';
  files['companies/TEST.md'] = '# 公司 (TEST, NYSE)\n' + fields([['关联卡点', 'C01、C02']]) + '\n## 变更日志\n- 2026-10-06：公司更新';
  files['signals/2026-10-07-other.md'] = table(['指标', '读数'], [['C01-1', '不是扫描']]);
  const data = parseKnowledgeBase(files);
  assert.equal(data.scanItems.filter((i) => i.kind === '指标').length, 4);
  assert.equal(data.scanItems.filter((i) => i.kind === '变更').length, 3);
  assert.ok(data.scanItems.every((i) => i.cid && i.date !== '2026-09-01'));
  assert.deepEqual(parseKnowledgeBase({}).scanItems, []);
});

test('T8 candidate / glossary：表头映射、链接与缺失字段容错', () => {
  const c = parseCandidates(table(['名称', '层级', '评估文件'], [['新议题', '互联', '[评估](reviews/test.md)']]));
  assert.deepEqual(c, [{ name: '新议题', level: '未填', layer: '互联', status: '未填', file: 'reviews/test.md', trigger: '未填' }]);
  assert.deepEqual(parseCandidates(), []); assert.deepEqual(parseCandidates('| 坏 | 表'), []);
  assert.deepEqual(parseGlossary(table(['术语', '一句解释'], [['HBM', '高带宽存储'], ['空词', '']])), [
    { term: 'HBM', explanation: '高带宽存储' }, { term: '空词', explanation: '未填' },
  ]);
  assert.deepEqual(parseGlossary(), []); assert.deepEqual(parseGlossary('| 坏 | 表'), []);
  assert.deepEqual(parseKnowledgeBase({}).glossary, []);
  const glossary = table(['术语', '一句解释'], [['HBM', '存储']]) + '\n\n' + table(['日期', '变更'], [['2026-10-09', '不属于术语']]);
  assert.equal(parseGlossary(glossary).length, 1);
});

test('T8 evidence：五类标签且其余内容 HTML 转义，stripEvidence 不改', () => {
  for (const label of ['事实', '推断', '共识', '计算', '假设']) assert.equal(evidenceTags(`【${label}】`), `<span class="ev" data-ev="${label}">${label}</span>`);
  assert.equal(evidenceTags('<script>"x" &</script>【未知】'), '&lt;script&gt;&quot;x&quot; &amp;&lt;/script&gt;【未知】');
  assert.equal(evidenceTags(), ''); assert.equal(evidenceTags('【事实'), '【事实');
  assert.equal(stripEvidence('【事实】**正文**'), '正文');
});

test('T8 真实库：22 公司、17 map、至少 84 why、两扫描至少 50 条、19 候选', () => {
  const files = Object.entries(snapshot).filter(([path]) => /^companies\/.*\.md$/.test(path));
  assert.equal(files.length, 22); assert.equal(kb.companies.length, 22);
  for (const [path, text] of files) {
    const c = parseCompany(text, path);
    assert.ok(c.tickers.length && c.tickers.every((t) => t.ticker && t.market !== '未填'), path);
    assert.equal(c.tickers.filter((t) => t.primary).length, 1, path);
  }
  const whyTotal = kb.maps.reduce((count, map) => count + Object.keys(map.why).length, 0);
  assert.equal(kb.maps.length, 17); assert.ok(whyTotal >= 84); assert.ok(Object.keys(kb.why).length >= 84);
  for (const map of kb.maps) { assert.equal(kb.next[map.slug.slice(0, 2)], map.next); for (const id of Object.keys(map.why)) assert.ok(kb.why[id]); }
  const scans = ['a', 'b'].flatMap((suffix) => parseScanItems(snapshot[`signals/2026-10-09-scan-${suffix}.md`], '2026-10-09'));
  assert.ok(scans.length >= 50); assert.ok(scans.every((i) => i.date === '2026-10-09' && /^[CD]\d{2}$/.test(i.cid)));
  assert.equal(parseCandidates(snapshot['reviews/_candidates.md']).length, 19);
  assert.ok(snapshot['docs/MARKETS.md']); assert.ok(snapshot['reviews/_candidates.md']);
  console.log(`T8 实际值：公司 ${files.length} / why ${whyTotal}（去重 ${Object.keys(kb.why).length}） / 扫描 ${scans.length} / 候选 ${kb.candidates.length}`);
});
