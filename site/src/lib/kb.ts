import { parseResearch } from './research.ts';
import { parseSupplyRelations } from './supply-relations.ts';
/** Pure Markdown → knowledge-base transforms. File I/O lives in load.ts. */
import MarkdownIt from 'markdown-it';
import { posix } from 'node:path';
import { createHash } from 'node:crypto';

export const STAGES = ['S0', 'S1', 'S2', 'S3', 'S4', 'S5', '待定'] as const;
export type Stage = typeof STAGES[number];
export const STAGE_NAMES: Record<Stage, string> = {
  S0: '潜伏', S1: '显现', S2: '确认', S3: '共识顶', S4: '供给响应', S5: '解除或过剩', 待定: '待定',
};
export const CHAIN_GROUPS = {
  '需求与回报': ['11', '16'],
  '技术供给': ['01', '02', '03', '04', '05', '10', '14', '15'],
  '交付条件': ['06', '07', '08', '09', '17'],
  '延伸与背景': ['12', '13'],
};
export const ATTRIBUTES = ['物理短缺', '技术-生态收费权', '区域交付权', '新路线观察', '需求或金融约束', '政策管制'];
export const SUPPLY_STATES = ['未证实', '局部紧张', '普遍紧张', '扩产爬坡', '缓解', '过剩'];
export const ADVANTAGE_STATES = ['验证中', '稳定', '增强', '被侵蚀'];
export const PANEL_CATEGORIES = ['终端付费与推理后毛利', '固定负载资源成本', '可收费算力与实际利用率', '实际资本投入与租赁', '合同与资金兑现', '同规格价格与交期', '合格产能', '区域电力与调试', '新增订单质量', '公司每股现金与估值预期'];
export const PANEL_STATUSES = ['有读数', '部分', '未取', '需订阅', '季度待发布'];
export interface ReliefNode { node: string; status: string; date: string; claim: string; source: string }
export interface StageHistory { stage: Stage; start: string; end: string; event: string; claim: string; source: string }
export interface NextStage {
  stage: Stage | '维持' | null; window: [string, string] | null; windowText: string;
  trigger: string; reverse: string; basis: string; claim: string;
}
export interface Indicator { id: string; cid: string; metric: string; freq: string; reading: string; date: string; panel: string; status: string }
export interface PanelItem { category: string; text: string }
export interface Quality { metric: string; current: string; previous: string; note: string }
export interface RegisterEntry {
  id: string; name: string; type: string; hypothesis: string; holders: string;
  grade: string; segment: string; segmentId: string; attribute: string; supply: string; supplySegments: SupplySegment[]; advantage: string;
}
export interface Rent {
  company: string; ticker: string; share: string; purity: string; note: string;
  tickerText: string;
  purityText: string; market: string; markets: string[]; access: string; accessPending: boolean;
}
export interface Section { id: string; title: string; html: string }
export interface Brief { title: string; sections: Section[]; updated: string }
export interface WatchlistEntry {
  id: string; name: string; type: string; stage: string; targets: string; thesis: string;
  entry: string; exit: string; access: string; verified: string; href: string;
}
export interface Change { date: string; text: string }
export interface AuditSource { path: string; kind: '原始审核' | '执行摘要' | '当前版本补审' | '旧版本补审'; date: string; scope: string; html: string }
export interface AuditTrace { status: '已关联原审' | '待补原审' | '未整理'; sources: AuditSource[]; scope: string;
  current?: { verdict: string; matches: boolean; date: string; sha256: string } }
export interface Constraint {
  history: StageHistory[]; next: NextStage;
  id: string; slug: string; title: string; fields: Record<string, string>;
  attribute: string; attributeText: string; supply: string; supplySegments: SupplySegment[]; advantage: string; pricing: string | null; nodes: ReliefNode[];
  type: string; stage: Stage; segment: string; consensus: string; relief: string;
  durability: number | null; summary: string[]; reliefQuarters: [number, number] | null; annotated: string | null;
  rent: Rent[]; highPurity: Rent[]; sections: Section[]; html: string;
  changelog: Change[]; updated: string | null; review: { verdict: string; html: string } | null;
  audit: AuditTrace;
}
export interface Document { slug: string; title: string; html: string; sections: Section[]; date: string | null; ids: string[] }
export type Snapshot = Record<string, string>;
export interface MarketRule {
  label: string; country: string; exchange: string; markers: string; admission: string; basis: string;
}
export interface Access {
  vehicle: string; currency: string; liquidity: string;
  admission: '已确认' | '待确认' | '暂不交易' | '未填' | '范围外'; raw: string;
}
export interface SupplySegment { label: string; state: string; note: string }
export interface Company {
  slug: string; title: string; name: string; tickers: { ticker: string; market: string; primary: boolean }[];
  markets: string[]; verifiedAt: string; constraintIds: string[]; purity: string; access: Access;
  valuationDate: string; thesis: string; counter: string; trigger: string; changes: Change[];
  sourceCount: number; html: string; sections: Section[];
}
export interface ScanItem {
  date: string; cid: string; kind: '候选' | '立即复核' | '指标' | '变更'; text: string;
  source: string; sourceDate: string; claim: string; tags: string[];
}

const parser = new MarkdownIt({ html: false, linkify: false, typographer: false });
export function plain(value = ''): string {
  return parser.parseInline(value, {}).flatMap((token) => token.children ?? []).map((token) =>
    ['text', 'code_inline'].includes(token.type) ? token.content : token.type === 'softbreak' ? ' ' : ''
  ).join('').trim();
}
export function stripEvidence(value: string): string { return plain(value).replace(/【[^】]*】/g, '').trim(); }
export function normalizeStage(value = ''): Stage {
  const found = value.match(/S\d/);
  return found && STAGES.includes(found[0] as Stage) ? found[0] as Stage : '待定';
}
export function quarterIndex(label: string): number | null {
  const match = label.match(/^(\d{4})Q([1-4])$/);
  return match ? Number(match[1]) * 4 + Number(match[2]) - 1 : null;
}
export function quarterLabelOf(index: number): string { return `${Math.floor(index / 4)}Q${index % 4 + 1}`; }
export const quarterLabel = quarterLabelOf;
export function quarterOf(date: string | null): number | null {
  const match = date?.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!match) return null;
  const year = Number(match[1]), month = Number(match[2]), day = Number(match[3]);
  if (month < 1 || month > 12 || day < 1 || day > new Date(Date.UTC(year, month, 0)).getUTCDate()) return null;
  return year * 4 + Math.floor((month - 1) / 3);
}
export function typeGroup(value = ''): string {
  const label = stripEvidence(value).split(/[（(;；]/)[0];
  return /垄断|寡头/.test(label) ? '技术垄断' : label.includes('短缺') ? '产能短缺' : '其他';
}
export function typeSymbol(value = ''): string { return { 技术垄断: '◆', 产能短缺: '●', 其他: '○' }[typeGroup(value)]; }
/** First enum in source order, independent of the enum declaration order. */
function firstEnum(value: string | undefined, values: string[]): string {
  return stripEvidence(value ?? '').match(new RegExp(values.join('|')))?.[0] ?? '未填';
}
export function attributeOf(value = ''): string {
  return firstEnum(/主[：:]/.test(value) ? value.split(/主[：:]/)[1] : value, ATTRIBUTES);
}
export function attributeSymbol(attribute = '', legacyType = ''): string {
  return ({ '物理短缺': '●', '技术-生态收费权': '◆', '区域交付权': '▲', '新路线观察': '○', '需求或金融约束': '□', '政策管制': '△' } as Record<string, string>)[attribute] ?? typeSymbol(legacyType);
}
export function anchor(value: string): string {
  return plain(value).toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, '').trim().replace(/\s+/g, '-') || 'section';
}

/** Resolve relative KB links; unsupported source files remain readable text, never dead .md URLs. */
export function sourceLink(href: string, source = ''): string | null {
  if (/^(?:[a-z]+:|\/\/|#)/i.test(href)) return href;
  const [pathname, fragment] = href.split('#');
  // Local machine evidence has no public route; retain its source label, not a dead link.
  if (pathname.endsWith('.json')) return null;
  if (!pathname.endsWith('.md')) return href;
  let decoded = pathname;
  try { decoded = decodeURIComponent(pathname); } catch { /* Keep a malformed path as source text. */ }
  const resolved = posix.normalize(posix.join(posix.dirname(source), decoded));
  const suffix = fragment ? `#${fragment}` : '';
  const id = resolved.match(/^constraints\/(C\d{2})[^/]*\.md$/)?.[1];
  if (id) return `/c/${id}/${suffix}`;
  if (resolved === 'constraints/_register.md') return '/ledger/';
  const company = resolved.match(/^companies\/([^/]+)\.md$/)?.[1];
  if (company) return `/companies/${company}/${suffix}`;
  const route = resolved.match(/^(map|reviews|signals)\/(.+)\.md$/);
  if (route) return `/${route[1]}/${route[2]}/${suffix}`;
  if (resolved === 'docs/RESEARCH-FRAMEWORK.md') return `/framework/${suffix}`;
  if (resolved === 'docs/RESEARCH-OUTLOOK.md') return '/';
  if (resolved === 'docs/RESEARCH-MATURITY.md') return '/evidence/#maturity';
  if (resolved === 'docs/BRIEF.md') return `/brief/${suffix}`;
  if (resolved === 'docs/DESIGN.md') return `/progress/${suffix}`;
  return null;
}

function markdown(source = '') {
  const md = new MarkdownIt({ html: false, linkify: false });
  md.core.ruler.push('kb-links-headings-purity', (state) => {
    const used = new Map<string, number>();
    let inRent = false;
    let frameworkHeaders: string[] = [];
    let frameworkColumn = 0;
    for (let i = 0; i < state.tokens.length; i++) {
      const token = state.tokens[i];
      // Keep signs, thousands separators and decimal precision on one line.
      // Descriptions, dates and ranges still wrap within the scrollable table.
      if (token.type === 'td_open') {
        const cell = state.tokens[i + 1];
        if (cell?.type === 'inline' && cell.children?.every((child) => child.type === 'text')
          && /^[+−-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?%?$/.test(cell.content.trim())) {
          token.attrJoin('class', 'numeric-cell');
        }
      }
      // Framework and manager brief use stacked cells on narrow screens. Keep each field
      // tied to its Markdown header, including when subsequent tables differ.
      if (source === 'docs/RESEARCH-FRAMEWORK.md' || source === 'docs/BRIEF.md') {
        if (token.type === 'table_open') frameworkHeaders = [];
        if (token.type === 'tr_open') frameworkColumn = 0;
        if (token.type === 'th_open') {
          frameworkHeaders.push(plain(state.tokens[i + 1]?.content ?? ''));
          token.attrSet('scope', 'col');
        }
        if (token.type === 'td_open') token.attrSet('data-label', frameworkHeaders[frameworkColumn++] ?? '');
      }
      if (token.type === 'heading_open') {
        const title = plain(state.tokens[i + 1].content);
        const base = anchor(title), occurrence = used.get(base) ?? 0;
        used.set(base, occurrence + 1);
        token.attrSet('id', occurrence ? `${base}-${occurrence}` : base);
        if (token.tag === 'h2') inRent = title.startsWith('谁拿租');
      }
      if (inRent && token.type === 'tr_open') {
        const cells: string[] = [];
        for (let j = i + 1; j < state.tokens.length && state.tokens[j].type !== 'tr_close'; j++) {
          if (state.tokens[j].type === 'inline') cells.push(plain(state.tokens[j].content));
        }
        if (cells.length >= 4 && !cells[0].includes('公司')) token.attrSet('data-purity', purityOf(cells[3]));
      }
      for (const child of token.children ?? []) {
        if (child.type !== 'link_open') continue;
        const href = child.attrGet('href') ?? '';
        const target = sourceLink(href, source);
        if (target) child.attrSet('href', target);
        else {
          child.attrs = (child.attrs ?? []).filter(([key]) => key !== 'href');
          child.attrSet('title', `知识库原文：${href}`);
          child.attrSet('class', 'source-reference');
        }
      }
    }
  });
  md.renderer.rules.table_open = () => '<div class="table-scroll" tabindex="0" role="region" aria-label="数据表格"><table>\n';
  md.renderer.rules.table_close = () => '</table></div>\n';
  return md;
}
export function renderMarkdown(text: string, source = ''): string { return markdown(source).render(text); }

function h2Blocks(text: string): { title: string; body: string }[] {
  // Token maps ignore apparent headings inside fenced code blocks.
  const tokens = parser.parse(text, {}), lines = text.split('\n');
  const headings = tokens.flatMap((token, i) => token.type === 'heading_open' && token.tag === 'h2'
    ? [{ title: plain(tokens[i + 1].content), start: token.map[0], end: token.map[1] }] : []);
  return headings.map((h, i) => ({ title: h.title, body: lines.slice(h.end, headings[i + 1]?.start ?? lines.length).join('\n') }));
}
function tableRows(text: string, links = false, raw = false): string[][] {
  const tokens = parser.parse(text, {}), rows: string[][] = [];
  let row: string[] | null = null;
  for (const token of tokens) {
    if (token.type === 'tr_open') row = [];
    else if (token.type === 'tr_close' && row) { rows.push(row); row = null; }
    else if (token.type === 'inline' && row) row.push(raw ? token.content : plain(token.content) + (links ? (token.children ?? []).filter((t) => t.type === 'link_open').map((t) => ` (${t.attrGet('href')})`).join('') : ''));
  }
  return rows;
}
export function parseRegister(text: string): RegisterEntry[] {
  return h2Blocks(text).flatMap(({ title, body }) => tableRows(body)
    .filter((row) => /^C\d{2}$/.test(row[0]) && row.length >= 6)
    .map(([id, name, type, hypothesis, holders, grade, attribute, supply, advantage]) => ({ id, name, type, hypothesis, holders, grade, segment: title, segmentId: title.slice(0, 2),
      attribute: attributeOf(attribute), supply: parseSupplySegments(supply)[0]?.state ?? '未填', supplySegments: parseSupplySegments(supply), advantage: firstEnum(advantage, ADVANTAGE_STATES) })));
}
export function parseDemand(text: string) {
  return tableRows(text).filter((row) => /^D\d{2}$/.test(row[0])).map(([id, name, note]) => ({ id, name, note }));
}
// Exchange labels are metadata, never bare US stock symbols.
export const NON_TICKERS = new Set(['KOSPI', 'KOSDAQ', 'KRX', 'TWSE', 'TPEX', 'PRIME', 'TSE', 'NYSE', 'NASDAQ',
  'EURONEXT', 'XETRA', 'BORSA', 'SIX', 'WIENER', 'JPX', 'HKEX', 'ADS', 'ADR', 'US', 'USA', 'EUV', 'IPO', 'SMT', 'OTC',
  'TASE', 'TSX', 'TSXV', 'SGX', 'TW', 'SH', 'SZ', 'HK', 'KS', 'KQ', 'DE', 'AS', 'PA', 'MI', 'SW', 'ST', 'LSE', 'IR', 'SA']);
const MARKET_CODES: [RegExp, string][] = [
  // Preserve alphanumeric Japanese codes already present in the knowledge base (285A.T).
  [/^(?:\d{4}|\d{3}[A-Z])\.T$/, '日本'], [/^\d{6}\.(KS|KQ)$/, '韩国'],
  [/^\d{4}\.(TW|TWO)$/, '台湾'], [/^\d{6}\.(SS|SZ)$/, 'A股'], [/^\d{4,5}\.HK$/, '香港'],
  [/^[A-Z]+\.(AS|DE|PA|MI|SW|VI|L|ST)$/, '欧洲'], [/^[A-Z]{1,5}$/, '美国'],
];
const MARKET_EXCHANGES: [RegExp, string][] = [
  [/\b(KOSPI|KOSDAQ|KRX)\b/i, '韩国'], [/\b(TWSE|TPEx)\b|台湾/i, '台湾'],
  [/东京|\b(Prime|TSE)\b/i, '日本'], [/\b(NYSE|Nasdaq(?!\s+(?:Stockholm|Copenhagen|Helsinki)))\b|\b(?:US|USA|ADR|ADS|OTC)\b|纳斯达克|纽交所|纽约证券交易所/i, '美国'],
  [/\b(?:Stockholm|Copenhagen|Helsinki)\b/i, '欧洲'], [/TASE|TSX|TSXV|SGX|Tadawul|澳大利亚/i, '范围外'], [/上交所|深交所|科创板/, 'A股'], [/港交所/, '香港'], [/\b(Euronext|Xetra|Borsa|SIX|Wiener)\b/i, '欧洲'],
];
function tickerCell(value: string): string {
  return stripEvidence(value)
    .replace(/\bNasdaq\s+(?:GM|GS|CM)\b/gi, 'Nasdaq')
    .replace(/(\b[A-Z0-9]+\.AX\s*[,，/]\s*)ASX\b/g, '$1')
    .replace(/澳大利亚\s+ASX\b/g, '澳大利亚')
    .replace(/https?:\/\/[^\s，；）)]+/g, '').split('。')[0];
}
/** Semicolons delimit separate listing contexts in repository ticker cells. */
export function tickerContexts(value: string): string[] {
  return tickerCell(value).split(/[；;]/).map(part => part.trim()).filter(Boolean);
}
function codeMarket(ticker: string): string | undefined {
  return NON_TICKERS.has(ticker.toUpperCase()) ? undefined : MARKET_CODES.find(([pattern]) => pattern.test(ticker))?.[1];
}
export function extractTickers(value: string, rules: MarketRule[] = []): string[] {
  if (rules.length) {
    const text = normalizeCodes(tickerCell(value));
    const qualified = text.match(/\b[A-Z0-9]+\.[A-Z]+\b/g) ?? [];
    const bare = text.replace(/\b[A-Z0-9]+\.[A-Z]+\b/g, '').match(/\b[A-Z]{1,5}\b/g) ?? [];
    return [...new Set([...qualified, ...bare.filter((code) => !NON_TICKERS.has(code))])];
  }
  const text = tickerCell(value);
  const qualified = (text.match(/\b[A-Z0-9]+\.[A-Z]+\b/g) ?? []).filter((code) => codeMarket(code));
  const bare = text.replace(/\b[A-Z0-9]+\.[A-Z]+\b/g, '').match(/\b[A-Z]{1,5}\b/g) ?? [];
  return [...new Set([...qualified, ...bare.filter((code) => codeMarket(code))])];
}
/** Resolve qualified codes first, then bare codes from their original exchange context.
 * A bare symbol is an identity, not proof of a US listing. */
export function inferMarkets(value: string, rules: MarketRule[] = []): string[] {
  const contexts = tickerContexts(value);
  if (contexts.length > 1) return [...new Set(contexts.flatMap(context => inferMarkets(context, rules)))];
  const tickers = extractTickers(value, rules);
  const context = tickers.reduce((text, code) => text.replaceAll(code, ''), tickerCell(value));
  const contextual = rules.length
    ? matchingMarkets(context, rules).map(marketName)
    : MARKET_EXCHANGES.filter(([pattern]) => pattern.test(context)).map(([, market]) => market);
  const markets = tickers.flatMap(code => {
    if (!code.includes('.')) return contextual;
    if (!rules.length) return [codeMarket(code)!].filter(Boolean);
    const matches = matchingMarkets(code, rules);
    return matches.length ? matches.map(marketName) : ['范围外'];
  });
  if (tickers.length) return [...new Set(markets)];
  if (contextual.length) return [...new Set(contextual)];
  return /私有|未上市|非上市/.test(value) ? ['未上市'] : [];
}
export function inferMarket(ticker: string): string { return inferMarkets(ticker)[0] ?? '未填'; }
export function purityOf(value: string): string {
  const text = stripEvidence(value);
  // Read the leading rating, never a later superlative such as “组内相对最高”.
  // Explicit business/group splits use the first business rating; keep the qualification.
  return text.match(/^\s*([高中低])/)?.[1] ?? text.match(/^业务\s*([高中低])/)?.[1] ?? '未填';
}
function makeRent([company = '', rawTicker = '', share = '', purityText = '', note = '', access = '']: string[], rules: MarketRule[] = []): Rent {
  const tickers = extractTickers(rawTicker, rules);
  const privateCompany = /私有|未上市|非上市/.test(rawTicker) && tickers.length === 0;
  const markets = inferMarkets(rawTicker, rules);
  return { company: stripEvidence(company) || '未填', ticker: privateCompany ? '私有' : tickers.join(' / ') || '未填',
    tickerText: rawTicker,
    share: share || '未填', purity: purityOf(purityText), purityText: purityText || '未填', note: [purityText, note].filter(Boolean).join('；') || '未填',
    market: markets[0] ?? '未填', markets, access: access || '未填', accessPending: access.includes('准入待确认') };
}
export function parseRent(body: string, rules: MarketRule[] = []): Rent[] {
  const rows = tableRows(body).filter((r) => r.length >= 4 && !/^(公司|拿租者)$/.test(r[0]));
  if (rows.length) return rows.map((row) => makeRent(row, rules));
  // Reviewed dossiers such as C12 deliberately replaced long table cells with H3/list records.
  return body.split(/^### /m).slice(1).flatMap((block) => {
    const lines = block.split('\n'), company = plain(lines.shift() ?? '');
    const fields = new Map<string, string[]>();
    for (const line of lines) {
      const match = line.match(/^-\s+([^：:]+)[：:]\s*(.+)$/);
      if (match) fields.set(match[1], [...(fields.get(match[1]) ?? []), plain(match[2])]);
    }
    const field = (pattern: RegExp) => [...fields].filter(([key]) => pattern.test(key)).flatMap(([, values]) => values).join('；');
    const ticker = field(/^(?:ticker(?:\s*\/\s*市场)?|上市市场)$/i);
    return ticker ? [makeRent([company, ticker, field(/收入比/), field(/纯度/), field(/备注/), field(/载体与准入/)], rules)] : [];
  });
}
export function parseChangelog(body: string): Change[] {
  const entries: Change[] = [];
  for (const line of body.split('\n')) {
    const match = plain(line.trim().replace(/^[-*]\s+/, '')).match(/^(\d{4}-\d{2}-\d{2})\s*[：:｜|—-]?\s*(.*)$/);
    if (match) entries.push({ date: match[1], text: plain(match[2]) });
    else if (entries.length && line.trim()) entries[entries.length - 1].text += ` ${plain(line.trim().replace(/^[-*]\s+/, ''))}`;
  }
  return entries;
}
function renderParts(text: string, source: string) {
  const md = markdown(source), tokens = md.parse(text, {});
  const starts = tokens.flatMap((token, i) => token.type === 'heading_open' && token.tag === 'h2' ? [i] : []);
  const sections: Section[] = starts.map((start, i) => ({ id: tokens[start].attrGet('id'), title: plain(tokens[start + 1].content),
    html: md.renderer.render(tokens.slice(start, starts[i + 1] ?? tokens.length), md.options, {}) }));
  const body = tokens[0]?.type === 'heading_open' && tokens[0]?.tag === 'h1' ? tokens.slice(3) : tokens;
  return { sections, html: md.renderer.render(body, md.options, {}) };
}
export function parseConstraint(text: string, filename: string, reviewText?: string, rules: MarketRule[] = [], reviewSource?: string): Constraint {
  const slug = posix.basename(filename, '.md'), id = slug.match(/^C\d{2}/)?.[0] ?? slug;
  const blocks = h2Blocks(text);
  const section = (prefix: string) => blocks.find((b) => b.title.startsWith(prefix))?.body ?? '';
  const keys = ['类型', '阶段', '所属环节', '共识程度', '距缓解时间', '持久性评分', '对象属性', '供需状态', '优势状态', '定价与证据状态'];
  const fields = Object.fromEntries(tableRows(text).filter((r) => r.length === 2 && keys.includes(r[0])).map(([key, value]) => [key, value]));
  const summary = section('摘要').split('\n').filter((line) => /^[-*]\s/.test(line))
    .slice(0, 5).map((line) => stripEvidence(line.replace(/^[-*]\s+/, '')));
  const reliefMatch = `${fields['距缓解时间'] ?? ''} ${summary.join(' ')}`.match(/(\d+)\s*[–—\-到至]\s*(\d+)\s*个?季度/);
  const rent = parseRent(section('谁拿租'), rules), changelog = parseChangelog(section('变更日志'));
  const review = reviewText === undefined ? null : {
    verdict: reviewText.split('\n').map(plain).find((line) => /^结论[：:]/.test(line))?.replace(/^结论[：:]\s*/, '') ?? '未填',
    html: renderMarkdown(reviewText, reviewSource || `tasks/results/${id}.review.md`),
  };
  return { id, slug, title: plain(text.match(/^#\s+(.+)$/m)?.[1] ?? id), fields,
    history: parseStageHistory(text, filename), next: parseNextStage(text, filename),
    attribute: attributeOf(fields['对象属性']), attributeText: fields['对象属性'] || '未填',
    supply: parseSupplySegments(fields['供需状态'])[0]?.state ?? '未填', supplySegments: parseSupplySegments(fields['供需状态']), advantage: firstEnum(fields['优势状态'], ADVANTAGE_STATES),
    pricing: fields['定价与证据状态']?.includes('未评估') ? null : fields['定价与证据状态'] || '未填', nodes: parseNodes(text),
    type: fields['类型'] || '未填', stage: normalizeStage(fields['阶段']), segment: fields['所属环节'] || '未填',
    consensus: fields['共识程度'] ?? '', relief: fields['距缓解时间'] ?? '',
    durability: fields['持久性评分']?.match(/(\d)\s*\/\s*5/) ? Number(fields['持久性评分'].match(/(\d)\s*\/\s*5/)![1]) : null,
    summary, reliefQuarters: reliefMatch ? [Number(reliefMatch[1]), Number(reliefMatch[2])] : null,
    annotated: fields['阶段']?.match(/\d{4}-\d{2}-\d{2}/)?.[0] ?? null,
    rent, highPurity: rent.filter((r) => r.purity === '高'),
    ...renderParts(text, `constraints/${slug}.md`), changelog,
    updated: changelog.map((c) => c.date).sort().at(-1) ?? null, review, audit: { status: '未整理', sources: [], scope: '' } };
}
export function parseDocument(text: string, filename: string): Document {
  const slug = posix.basename(filename, '.md');
  return { slug, title: plain(text.match(/^#\s+(.+)$/m)?.[1] ?? slug), ...renderParts(text, filename),
    date: slug.match(/^\d{4}-\d{2}-\d{2}/)?.[0] ?? null, ids: [...new Set(text.match(/\bC\d{2}\b/g) ?? [])] };
}
/** H2/H3 sections may have a numeric prefix; stop at the next peer heading. */
export function namedSection(text: string, name: string): string | null {
  const tokens = parser.parse(text, {}), lines = text.split('\n');
  const index = tokens.findIndex((t, i) => t.type === 'heading_open' && plain(tokens[i + 1].content).replace(/^[\d.、)）\s]+/, '').startsWith(name));
  if (index < 0) return null;
  const heading = tokens[index];
  const next = tokens.slice(index + 1).find((t) => t.type === 'heading_open' && Number(t.tag.slice(1)) <= Number(heading.tag.slice(1)));
  return lines.slice(heading.map[1], next?.map?.[0] ?? lines.length).join('\n');
}
export function parseNodes(text: string): ReliefNode[] {
  return tableRows(namedSection(text, '缓解节点表') ?? '', true).filter((r) => r[0] && r[0] !== '节点')
    .map(([node, status, date, claim, source]) => ({ node, status: firstEnum(status, ['已发生', '排期', '未知']), date: date || '未填', claim: claim || '未填', source: source || '未填' }));
}
/** Invalid temporal fields are local errors: keep the rest of the dossier usable. */
export function parseStageHistory(text: string, filename = '未提供文件名'): StageHistory[] {
  const rows = tableRows(namedSection(text, '阶段历程') ?? '', true).filter((r) => r[0] !== '阶段');
  return rows.flatMap(([value, start = '', end = '', event = '', claim = '', source = ''], i) => {
    const stage = normalizeStage(value), from = quarterIndex(start), to = quarterIndex(end);
    if (stage === '待定' || (from === null && !(i === 0 && start === '不详')) ||
      (to === null && !(i === rows.length - 1 && end === '至今')) ||
      (from !== null && to !== null && from > to)) {
      console.warn(`[T5] ${filename}：阶段历程第 ${i + 1} 行非法，已丢弃（${value} | ${start} | ${end}）`);
      return [];
    }
    return [{ stage, start, end, event, claim, source }];
  });
}
export function parseNextStage(text: string, filename = '未提供文件名'): NextStage {
  const fields = Object.fromEntries(tableRows(namedSection(text, '下一阶段观察窗') ?? '', true));
  const raw = fields['预计下一阶段'] ?? '', windowText = fields['观察窗'] ?? '';
  const normalized = normalizeStage(raw);
  const stage = raw.includes('维持') ? '维持' : normalized !== '待定' ? normalized : raw.includes('待定') ? '待定' : null;
  if (raw && stage === null) console.warn(`[T5] ${filename}：预计下一阶段非法，已忽略（${raw}）`);
  const unknown = /^(未知|不适用)/.test(windowText);
  const match = unknown ? null : windowText.match(/(?<!\d)(\d{4}Q[1-4])(?:\s*[—–\-到至]\s*(\d{4}Q[1-4]))?(?!\d)/);
  // Preserve surrounding explanations, but never truncate an invalid endpoint to a valid quarter.
  const invalidQuarter = [...windowText.matchAll(/\d{4}Q\d+/g)].some(([q]) => quarterIndex(q) === null);
  const unfinishedRange = match && /^\s*[—–\-到至]/.test(windowText.slice(match.index! + match[0].length));
  let window: [string, string] | null = match && !invalidQuarter && !unfinishedRange ? [match[1], match[2] ?? match[1]] : null;
  if (window && quarterIndex(window[0])! > quarterIndex(window[1])!) window = null;
  if (windowText && !window && !unknown) console.warn(`[T5] ${filename}：观察窗非法，已忽略（${windowText}）`);
  return { stage, window, windowText, trigger: fields['触发条件'] ?? '', reverse: fields['反向路径'] ?? '',
    basis: fields['依据'] ?? '', claim: fields['主张性质'] ?? '' };
}
export function parseIndicators(text: string): Indicator[] {
  return tableRows(text).filter((r) => /^[CD]\d+-\d+$/.test(r[0])).map((r) => ({
    id: r[0], cid: r[1] || '未填', metric: r[2] || '未填', freq: r[4] || '未填',
    reading: r[6] || '未填', date: r[7] || '未填', panel: r[8] || '未填', status: r[9] || '未填',
  }));
}
export function parsePanel(text: string): PanelItem[] {
  const body = namedSection(text, '本周面板');
  if (body === null) return [];
  const tokens = parser.parse(body, {}), lines = body.split('\n');
  const markers = tokens.flatMap((t, i) => {
    if (t.type !== 'heading_open' && t.type !== 'list_item_open') return [];
    const inline = tokens.slice(i + 1).find((token) => token.type === 'inline');
    const label = plain(inline?.content ?? '').replace(/^[\d.、)）\s]+/, '');
    const category = PANEL_CATEGORIES.find((c) => label.startsWith(c));
    return category ? [{ category, start: t.map[0], end: t.map[1], heading: t.type === 'heading_open' }] : [];
  });
  return markers.map((m, i) => {
    const end = m.heading ? markers[i + 1]?.start ?? lines.length : m.end;
    const excerpt = lines.slice(m.start, end).join('\n').replace(/^\s*(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+)/, '');
    return { category: m.category, text: plain(excerpt).replace(/^[\d.、)）\s]+/, '').replace(m.category, '').replace(/^[：:\s]+/, '').trim() || '未知' };
  });
}
export function parseQuality(text: string): Quality[] {
  return tableRows(namedSection(text, '研究质量指标') ?? '').filter((r) => r[0] && !/^(指标|研究质量指标|指标名称)$/.test(r[0]))
    .map(([metric, current, previous, note]) => ({ metric, current: current || '未填', previous: previous || '未填', note: note || '未填' }));
}
export function parseRejected(text: string): string[] {
  const tokens = parser.parse(namedSection(text, '被否定的候选与假说') ?? '', {});
  const items: string[] = [];
  let depth = 0, parts: string[] = [];
  for (const token of tokens) {
    if (token.type === 'list_item_open') { if (depth === 0) parts = []; depth++; }
    if (token.type === 'inline' && depth) parts.push(plain(token.content));
    if (token.type === 'list_item_close' && --depth === 0) items.push(parts.join(' '));
  }
  if (items.length) return items;
  return tokens.flatMap((token, i) => token.type === 'inline' && tokens[i - 1]?.type === 'paragraph_open'
    ? [token.content.trim()].filter(Boolean) : []);
}
export function parseBrief(text = ''): Brief {
  const sections = renderParts(text, 'docs/BRIEF.md').sections.map((section) => ({ ...section,
    html: section.html.replace(/<(td|th)\b[^>]*>[\s\S]*?<\/\1>/g, (cell) => cell.replace(/【[^】]*】/g, '')),
  }));
  return { title: plain(text.match(/^#\s+(.+)$/m)?.[1] ?? '') || '未填', sections,
    updated: text.split(/^##\s/m)[0].match(/更新[：:]\s*(\d{4}-\d{2}-\d{2})/)?.[1] ?? '未填' };
}
/** A single Markdown status source for all reader entry points. Missing facts stay unknown. */
export function parseCurrentStatus(text = '') {
  const blocks = h2Blocks(text);
  const updated = text.split(/^##\s/m)[0].match(/更新[：:]\s*(\d{4}-\d{2}-\d{2})/)?.[1] ?? '未填';
  const groups = ['本周变化', '本周未变', '仍不能判断'].map((title) => {
    const body = blocks.find((block) => block.title === title)?.body.trim();
    return { title, html: renderMarkdown(body || '尚未核验，不能据此判断没有变化。', 'signals/_weekly-status.md') };
  });
  return { updated, groups };
}
export function parseWatchlist(text = ''): WatchlistEntry[] {
  return tableRows(text, false, true).flatMap((row) => {
    const tokens = parser.parseInline(row[0] ?? '', {})[0]?.children ?? [];
    const start = tokens.findIndex((token) => token.type === 'link_open');
    const end = tokens.findIndex((token, i) => i > start && token.type === 'link_close');
    if (start < 0 || end < 0) return [];
    const label = tokens.slice(start + 1, end).map((token) => token.content).join('').replace(/【[^】]*】/g, '').trim();
    const match = label.match(/^(C\d{2})\b\s*(.*)$/);
    if (!match) return [];
    const [, id, name] = match;
    const cell = (i: number) => stripEvidence(row[i] ?? '') || '未填';
    return [{ id, name: name || '未填', type: cell(1), stage: cell(2), targets: cell(3), thesis: cell(4),
      entry: cell(5), exit: cell(6), access: cell(7), verified: cell(8), href: `/c/${id}/` }];
  });
}
/** T8 uses snapshot-local rules; legacy inference remains the missing-file fallback. */
export function parseMarkets(text = ''): MarketRule[] {
  return tableRows(text).filter((r) => r[0] !== '市场标签' && r.length >= 5).flatMap(([label, country, exchange, markers, admission, basis]) => {
    if (!label || !markers || !/已确认|待确认|暂不交易|范围外|^—$/.test(admission)) {
      console.warn('[T8] 忽略非法市场映射行');
      return [];
    }
    return [{ label, country, exchange, markers, admission, basis: basis || '未填' }];
  });
}
function escapePattern(text: string): string { return text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
function normalizeCodes(text: string): string { return text.replace(/\b([A-Z0-9]+)-([A-Z]{1,3})\b/g, '$1.$2'); }
function marketName(rule: MarketRule): string {
  if (/ADR|^美/.test(rule.label)) return '美国';
  return ({ 日: '日本', 韩: '韩国', 欧: '欧洲', 英: '英国', 港: '香港', 台: '台湾' } as Record<string, string>)[rule.label[0]] ?? rule.label;
}
function matchingMarkets(value: string, rules: MarketRule[]): MarketRule[] {
  const text = normalizeCodes(stripEvidence(value));
  const nordic = /\bNasdaq\s+(?:Stockholm|Copenhagen|Helsinki)\b/i.test(text);
  const explicit = rules.filter((rule) => {
    const suffixes = rule.markers.match(/(?<![A-Z0-9])\.[A-Z]+\b/g) ?? [];
    if (suffixes.some((suffix) => new RegExp(`[A-Z0-9]${escapePattern(suffix)}\\b`, 'i').test(text))) return true;
    const codes = rule.markers.match(/\b[A-Z0-9]+\.[A-Z]+\b/g) ?? [];
    if (codes.some((code) => new RegExp(`\\b${escapePattern(code)}\\b`).test(text))) return true;
    const markers = rule.markers.split(/[、；，]/).map((v) => v.trim()).filter((v) => /^[A-Z][A-Za-z0-9]*$/.test(v));
    if (markers.some((v) => !(nordic && /^Nasdaq$/i.test(v)) && new RegExp(`\\b${escapePattern(v)}\\b`, 'i').test(text))) return true;
    return rule.markers.includes('五字母') && /\b[A-Z]{4}[YF]\b/.test(text);
  });
  if (explicit.length) return explicit;
  const exchanges = rules.filter((rule) => {
    if (nordic && /^美/.test(rule.label)) return false;
    const labels = rule.exchange.match(/[A-Za-z][A-Za-z]+(?: [A-Za-z]+)*/g) ?? [];
    return labels.some((v) => new RegExp(`\\b${escapePattern(v)}\\b`, 'i').test(text)) ||
      rule.exchange.split(/[、：（）／]/).some((v) => v.length > 1 && /[\u4e00-\u9fff]/.test(v) && text.includes(v));
  });
  if (exchanges.length) return exchanges;
  // Legacy exchange aliases (TWSE, 东京, etc.) name markets, not suffix policies.
  const aliases = MARKET_EXCHANGES.filter(([pattern]) => pattern.test(text)).map(([, name]) => name);
  const named = rules.filter((r) => aliases.includes(marketName(r)) && !/ADR|OTC/.test(r.label));
  if (named.length) return named;
  // Missing exchange evidence stays unknown; bare symbols can collide across markets.
  return [];
}
/** Optional rules are explicit dependencies, never mutable process-global configuration. */
export function parseAccess(cell = '', market = '', rules: MarketRule[] = []): Access {
  const raw = cell, text = stripEvidence(cell);
  const empty: Access = { vehicle: '未填', currency: '未填', liquidity: '未核实', admission: '未填', raw };
  if (!text || /^(未填|—|-)$/.test(text)) return empty;
  const fields = Object.fromEntries([...text.matchAll(/(?:^|[；;])\s*(载体|币种|流动性|准入)[：:]\s*([\s\S]*?)(?=[；;]\s*(?:载体|币种|流动性|准入)[：:]|$)/g)].map((m) => [m[1], m[2].trim()]));
  const vehicle = fields['载体'] || text.split(/[；;]/)[0];
  const currency = fields['币种'] || text.match(/\b(?:USD|TWD|JPY|KRW|HKD|CNY|RMB|EUR|GBP|CHF|SEK|CAD|AUD|SGD)\b/)?.[0] || '未填';
  const liquidityText = fields['流动性'] || text.split(/[；;。]/).find((v) => /流动性.*已核实|已核实.*流动性/.test(v)) || '';
  const liquidity = /已核实/.test(liquidityText) && !/未|尚未/.test(liquidityText.split('已核实')[0]) ? liquidityText : '未核实';
  const admissionText = fields['准入'] || text;
  let admission: Access['admission'] = /暂不交易/.test(admissionText) ? '暂不交易' : /待确认/.test(admissionText) ? '待确认' : /已确认/.test(admissionText) ? '已确认' : '未填';
  const context = normalizeCodes(`${text} ${market}`);
  const matches = matchingMarkets(context, rules);
  const legacy = rules.length ? [] : [...new Set([...inferMarkets(context),
    ...(context.match(/\b[A-Z0-9]+\.[A-Z]+\b/g) ?? []).flatMap((code) => inferMarkets(code))])];
  const confirmed = /准入已确认[（(]委托人\s+(\d{4}-\d{2}-\d{2})[）)]/.exec(text);
  const datedConfirmation = confirmed && quarterOf(confirmed[1]) !== null;
  if (datedConfirmation) admission = '已确认';
  if (matches.some((r) => r.admission.includes('暂不交易')) || legacy.includes('台湾') || /台(?:湾)?[（(]?本地|^台湾$/.test(market)) admission = '暂不交易';
  else if (matches.some((r) => r.admission.includes('范围外')) || market.includes('范围外') || legacy.includes('范围外') ||
    (!rules.length && /\b[A-Z0-9]+\.[A-Z]+\b/.test(vehicle) && !legacy.length)) admission = '范围外';
  else if (matches.some((r) => r.admission.includes('待确认')) || legacy.includes('香港') || market === '香港' || /\bOTC(?:QX|QB)?\b|\bPink\b/i.test(text)) admission = datedConfirmation ? '已确认' : '待确认';
  return { vehicle, currency, liquidity, admission, raw };
}
/** Split only top-level semicolons: scope/date notes can contain their own separators. */
function splitSegments(value: string, separator = /[；;]/): string[] {
  let depth = 0, start = 0;
  const parts: string[] = [];
  for (let i = 0; i < value.length; i++) {
    if ('（('.includes(value[i])) depth++;
    if ('）)'.includes(value[i])) depth = Math.max(0, depth - 1);
    if (depth === 0 && separator.test(value[i])) { parts.push(value.slice(start, i)); start = i + 1; }
  }
  parts.push(value.slice(start));
  return parts.map((v) => v.trim()).filter(Boolean);
}
export function parseSupplySegments(value = ''): SupplySegment[] {
  if (!value.trim() || value.trim() === '未填') return [];
  return splitSegments(stripEvidence(value)).map((part) => {
    const match = part.match(new RegExp(SUPPLY_STATES.join('|')));
    if (!match) return { label: '未填', state: '未填', note: part };
    const note = part.slice(match.index! + match[0].length).replace(/^[：:,，\s]+/, '').trim();
    return { label: part.slice(0, match.index).replace(/[：:\s]+$/, '') || '未填', state: match[0],
      note: note.replace(/^[（(]([\s\S]*)[）)]$/, '$1') || '未填' };
  });
}
export function parseMapMeta(text = '', filename = ''): { position: string; why: Record<string, string>; next: string } {
  const position = parser.parse(text, {}).filter((t) => t.type === 'inline').map((t) => plain(t.content))
    .find((line) => /^定位[：:]/.test(line))?.replace(/^定位[：:]\s*/, '') || '未填';
  const why: Record<string, string> = {};
  for (const line of listItems(namedSection(text, '卡点在哪') ?? '')) {
    const item = plain(line);
    const match = item.match(/^(C\d{2})\b[^：:]*[：:]\s*(.+)$/);
    if (match) why[match[1]] = match[2];
    else if (/^C\d/.test(item) && !why[item.slice(0, 3)]) console.warn(`[T8] ${filename}：忽略缺少说明的卡点条目`);
  }
  const first = listItems(namedSection(text, '迁移逻辑') ?? '')[0];
  const next = first ? plain(first).replace(/^本环节缓解(?:后)?[：:]\s*/, '') || '未填' : '未填';
  return { position, why, next };
}
function urlsIn(text: string): string[] {
  return [...new Set((text.match(/https?:\/\/[^\s<>"，；、（）\[\]]+/g) ?? []).map((url) => url.replace(/[).,;。]+$/, '')))];
}
function sourceNotes(text: string): { urls: string[]; date: string; kind: string }[] {
  // Markdown links contain parentheses; convert them before reading the source wrapper.
  const normalized = text.replace(/\[[^\]]*\]\((https?:\/\/[^\s]+?)\)/g, '$1');
  return [...normalized.matchAll(/[（(]来源[：:]\s*([^）)]*)[）)]/g)].flatMap((match) => {
    const urls = urlsIn(match[1]);
    if (!urls.length) return [];
    const date = match[1].match(/\d{4}-\d{2}-\d{2}/)?.[0] ?? '';
    return [{ urls, date: quarterOf(date) === null ? '' : date, kind: match[1].match(/[，,]\s*(独立|转述)(?:\s|$|[，,；;])/)?.[1] ?? '' }];
  });
}
export function parseSourceNote(text = ''): { urls: string[]; dated: number; independent: number; relayed: number } {
  const notes = sourceNotes(text);
  return { urls: [...new Set(notes.flatMap((n) => n.urls))], dated: notes.filter((n) => n.date).length,
    independent: notes.filter((n) => n.kind === '独立').length, relayed: notes.filter((n) => n.kind === '转述').length };
}
export function evidenceTags(text = ''): string {
  return parser.utils.escapeHtml(text).replace(/【(事实|推断|共识|计算|假设)】/g, '<span class="ev" data-ev="$1">$1</span>');
}
function scanItem(value: string, date: string, cid: string, kind: ScanItem['kind']): ScanItem {
  const note = sourceNotes(value)[0];
  const tags = [...new Set([...value.matchAll(/【([^】]+)】/g)].flatMap((m) => m[1].match(/事实|推断|共识|计算|假设/g) ?? []))];
  for (const tag of ['首次补录', '本周未取']) if (value.includes(tag)) tags.push(tag);
  return { date, cid, kind, text: Array.from(plain(value)).slice(0, kind === '指标' ? 160 : Infinity).join(''),
    source: note?.urls[0] ?? urlsIn(value)[0] ?? '未填', sourceDate: note?.date || '未填',
    claim: value.match(/实绩|指引|预测|计划|报价|合同|验收/)?.[0] ?? tags[0] ?? '未填', tags };
}
function listItems(text: string): string[] {
  const tokens = parser.parse(text, {}), items: string[] = [];
  let depth = 0, parts: string[] = [];
  for (const token of tokens) {
    if (token.type === 'list_item_open') { if (depth === 0) parts = []; depth++; }
    if (token.type === 'inline' && depth) parts.push(token.content);
    if (token.type === 'list_item_close') { depth--; if (depth === 0) items.push(parts.join(' ')); }
  }
  return items;
}
export function parseScanItems(text = '', date = ''): ScanItem[] {
  if (quarterOf(date) === null) { if (text) console.warn('[T8] 扫描日期非法，已忽略'); return []; }
  const items: ScanItem[] = [];
  for (const [section, kind] of [['阶段变动候选', '候选'], ['立即复核', '立即复核']] as const) {
    const body = namedSection(text, section) ?? '';
    const rows = listItems(body);
    // Some scans use bold paragraph labels instead of bullets.
    const paragraphs = rows.length ? rows : parser.parse(body, {}).filter((t) => t.type === 'inline' && t.level === 1).map((t) => t.content);
    for (const item of paragraphs) {
      const ids = [...new Set(plain(item).match(/\b[CD]\d{2}\b/g) ?? [])];
      for (const cid of ids) items.push(scanItem(item, date, cid, kind));
    }
  }
  for (const row of tableRows(text, false, true)) {
    const id = plain(row[0]).match(/^([CD]\d{2})-\d+$/);
    if (id && row[1]?.trim()) items.push(scanItem(row[1], date, id[1], '指标'));
  }
  return items;
}
/** Header-driven tables retain file links and tolerate absent optional columns. */
function records(text: string, headers: string[]): Record<string, string>[] {
  let columns: string[] = [];
  const result: Record<string, string>[] = [];
  let row: string[] = [];
  for (const token of parser.parse(text, {})) {
    if (token.type === 'table_open' || token.type === 'table_close') columns = [];
    if (token.type === 'tr_open') row = [];
    if (token.type === 'inline' && token.level >= 3) row.push(token.content);
    if (token.type !== 'tr_close') continue;
    if (headers.includes(plain(row[0] ?? ''))) { columns = row.map(plain); continue; }
    if (columns.length && row[0]?.trim()) result.push(Object.fromEntries(columns.map((key, i) => [key, row[i] || '未填'])));
  }
  return result;
}
export function parseCandidates(text = ''): { name: string; level: string; layer: string; status: string; file: string; trigger: string }[] {
  return records(text, ['候选', '名称']).map((row) => ({ name: plain(row['候选'] || row['名称']), level: plain(row['级别'] || '未填'),
    layer: plain(row['层级'] || '未填'), status: plain(row['状态'] || row['评估状态'] || '未填'),
    file: row['评估文件']?.match(/\]\(([^)]+)\)/)?.[1] ?? plain(row['评估文件'] || '未填'), trigger: plain(row['复核触发'] || '未填') }));
}
export function parseGlossary(text = ''): { term: string; explanation: string }[] {
  return records(text, ['术语']).map((row) => ({ term: plain(row['术语']), explanation: plain(row['一句解释'] || row['解释'] || '未填') }));
}
export function parseCompany(text = '', filename = '', rules: MarketRule[] = []): Company {
  const slug = posix.basename(filename, '.md'), title = plain(text.match(/^#\s+(.+)$/m)?.[1] ?? slug) || '未填';
  const intro = text.split(/^#{2,6}\s/m)[0];
  const fields = Object.fromEntries(tableRows(intro).filter((r) => r.length === 2));
  const groups = [...title.matchAll(/[（(]([^（）()]*)[）)]/g)].map((m) => m[1]);
  const codeText = fields['代码与市场'] || groups.findLast((g) => /[,，]/.test(g)) || groups.at(-1) || '';
  const tickers: Company['tickers'] = [];
  const add = (ticker: string, context: string, primary = false) => {
    if (NON_TICKERS.has(ticker.toUpperCase())) return;
    const mapped = rules.length ? matchingMarkets(context, rules).map(marketName) : [];
    const inferred = rules.length ? (/\b[A-Z0-9]+\.[A-Z]+\b/.test(context) ? ['范围外'] : []) : inferMarkets(context);
    const market = mapped[0] ?? inferred[0] ?? '未填';
    if (!tickers.some((t) => t.ticker === ticker && t.market === market)) tickers.push({ ticker, market, primary });
  };
  for (const part of splitSegments(normalizeCodes(plain(codeText)), /[；;、]/)) {
    const explicitPrimary = /^\s*主载体[：:]/.test(part);
    const segment = part.replace(/^\s*(?:主载体|其他载体)[：:]\s*/, '');
    const code = segment.match(/^\s*(?:本地[：:\s]*|(?:ADR|ADS)[：:\s]+)?([A-Z0-9]+(?:\.[A-Z]+)?)(?=[\s,，／/（(]|$)/)?.[1];
    if (code && !NON_TICKERS.has(code)) {
      // A numeric H1 code with no suffix uses the filename's canonical exchange code.
      const fileCode = normalizeCodes(slug);
      const ticker = /^\d+$/.test(code) && fileCode.startsWith(`${code}.`) ? fileCode : code;
      // Parenthetical source notes may name other exchanges; the carrier's own exchange wins.
      const context = /\./.test(ticker) ? ticker : segment.split(/[（(]/)[0];
      // Bare symbols with explicit exchanges must not be assumed to be US listings.
      const exchange = MARKET_EXCHANGES.find(([pattern]) => pattern.test(segment));
      if (!rules.length && !ticker.includes('.') && exchange) add(ticker, context.replace(ticker, ''), explicitPrimary);
      else add(ticker, context, explicitPrimary);
    } else if (/亦在|另于/.test(segment) && tickers.length) add(tickers[0].ticker, segment);
  }
  if (!tickers.length && /^[A-Z0-9]+(?:[.-][A-Z]+)?$/.test(slug)) add(normalizeCodes(slug), normalizeCodes(slug));
  const primary = tickers.find((t) => t.primary) ?? tickers.find((t) => t.market === '美国') ?? tickers[0];
  if (primary) primary.primary = true;
  const point = (label: string) => (namedSection(text, '论点与反证') ?? '').split('\n').map((v) => plain(v.replace(/^\s*[-*+]\s+/, '')))
    .find((v) => v.startsWith(`${label}：`) || v.startsWith(`${label}:`))?.replace(new RegExp(`^${label}[：:]\\s*`), '') || '未填';
  const dateIn = (value = '') => [...value.matchAll(/\d{4}-\d{2}-\d{2}/g)].map((m) => m[0]).find((d) => quarterOf(d) !== null) ?? '未填';
  return { slug, title, name: title.replace(/[（(].*$/, '').trim() || title, tickers, markets: [...new Set(tickers.map((t) => t.market))],
    verifiedAt: dateIn(fields['最近核验日']), constraintIds: [...new Set((fields['关联卡点'] ?? '').match(/\bC\d{2}\b/g) ?? [])],
    purity: purityOf(fields['暴露纯度'] ?? ''), access: parseAccess(fields['载体与准入'] ?? '', primary ? `${primary.ticker} ${primary.market}` : '', rules),
    valuationDate: dateIn(fields['市值与估值快照']), thesis: point('论点'), counter: point('反证'), trigger: point('研究触发'),
    changes: parseChangelog(namedSection(text, '变更日志') ?? ''), sourceCount: urlsIn(text).length, ...renderParts(text, `companies/${slug}.md`) };
}

export function parseKnowledgeBase(files: Snapshot) {
  const markets = parseMarkets(files['docs/MARKETS.md'] ?? '');
  const auditRows = records(files['tasks/review-index.md'] ?? '', ['卡点']);
  const currentAuditRows = records(files['tasks/review-index.md'] ?? '', ['对象']);
  const auditFor = (id: string, dossierText: string) => {
    const matches = auditRows.filter((row) => plain(row['卡点']) === id);
    const row = matches.length === 1 ? matches[0] : undefined;
    const safePath = (value = '') => /^tasks\/results\/[^/]+\.md$/.test(value) && !value.includes('..') && Object.hasOwn(files, value);
    const original = `tasks/results/${id}.review.md`;
    const mapped = plain(row?.['整档审核文件'] ?? '');
    const mappedText = safePath(mapped) ? files[mapped] : '';
    // Completed execution summaries and unrelated reviews cannot grant approval.
    const validMapped = mapped.endsWith('.review.md') && new RegExp(`\\b${id}\\b`).test(mappedText)
      && mappedText.split('\n').some((line) => /^结论[：:]/.test(plain(line)));
    const reviewPath = safePath(original) ? original : validMapped ? mapped : undefined;
    const scope = plain(row?.['适用范围'] ?? '原审核仅代表当时版本，不覆盖其后修订');
    const sources: AuditSource[] = [];
    if (reviewPath) sources.push({ path: reviewPath, kind: '原始审核',
      date: plain(row?.['原审日期'] ?? '')
        || files[reviewPath].match(/审核日期\s*[：:]?\s*(\d{4}-\d{2}-\d{2})/)?.[1]
        || files[reviewPath].match(/^#.*?(\d{4}-\d{2}-\d{2})/m)?.[1] || '原文未标审核日期',
      scope, html: renderMarkdown(files[reviewPath], reviewPath) });
    const execution = plain(row?.['执行摘要文件'] ?? '');
    if (safePath(execution)) sources.push({ path: execution, kind: '执行摘要', date: '原摘要未独立标注日期',
      scope: '只说明任务产出，不计为整档审核通过', html: renderMarkdown(files[execution], execution) });
    const currentMatches = currentAuditRows.filter((item) => plain(item['对象']) === id);
    const currentRow = currentMatches.length === 1 ? currentMatches[0] : undefined;
    const currentPath = plain(currentRow?.['当前审核文件'] ?? '');
    const currentText = safePath(currentPath) ? files[currentPath] : '';
    const sha256 = plain(currentRow?.['档案SHA256'] ?? '');
    const date = plain(currentRow?.['审核日期'] ?? '');
    const verdict = currentText.match(/^结论[：:]\s*(.+)$/m)?.[1];
    let current: AuditTrace['current'];
    if (currentPath.endsWith('.review.md') && new RegExp(`\\b${id}\\b`).test(currentText)
      && /^[a-f0-9]{64}$/.test(sha256) && currentText.includes(sha256)
      && /^\d{4}-\d{2}-\d{2}$/.test(date) && verdict) {
      const matches = createHash('sha256').update(dossierText).digest('hex') === sha256;
      current = { verdict, matches, date, sha256 };
      sources.unshift({ path: currentPath, kind: matches ? '当前版本补审' : '旧版本补审', date,
        scope: `${plain(currentRow?.['本轮范围'] ?? '')}；${matches ? '文件哈希匹配' : '文件已变更，须重新核对'}；SHA-256 ${sha256}`,
        html: renderMarkdown(currentText, currentPath) });
    }
    return { reviewPath, trace: { status: reviewPath ? '已关联原审' : row ? '待补原审' : '未整理', sources, scope, current } as AuditTrace };
  };
  const companies = Object.entries(files).filter(([path]) => /^companies\/[^/]+\.md$/.test(path))
    .sort(([a], [b]) => a.localeCompare(b)).map(([path, text]) => parseCompany(text, path, markets));
  const registerText = files['constraints/_register.md'] ?? '';
  const register = parseRegister(registerText);
  const constraints = Object.entries(files).filter(([path]) => /^constraints\/C\d+[^/]*\.md$/.test(path))
    .sort(([a], [b]) => a.localeCompare(b)).map(([path, text]) => {
      const audit = auditFor(posix.basename(path).slice(0, 3), text);
      const constraint = parseConstraint(text, path, audit.reviewPath ? files[audit.reviewPath] : undefined, markets, audit.reviewPath);
      return { ...constraint, audit: audit.trace };
    });
  const documents = (dir: string) => Object.entries(files).filter(([path]) => path.startsWith(`${dir}/`) && path.endsWith('.md'))
    .sort(([a], [b]) => a.localeCompare(b)).map(([path, text]) => parseDocument(text, path));
  const byId = new Map(constraints.map((c) => [c.id, c]));
  const maps = documents('map').map((doc) => ({ ...doc, ...parseMapMeta(files[`map/${doc.slug}.md`], `${doc.slug}.md`) }));
  const why = Object.assign({}, ...maps.map((m) => m.why)) as Record<string, string>;
  const next = Object.fromEntries(maps.map((m) => [m.slug.slice(0, 2), m.next]));
  const segments = Object.values(CHAIN_GROUPS).flat().map((id) => ({
    id, title: h2Blocks(registerText).find((b) => b.title.startsWith(`${id} `))?.title ?? '未填',
    map: maps.find((m) => m.slug.startsWith(`${id}-`)) ?? null,
  }));
  const signals = documents('signals').filter((d) => !d.slug.startsWith('_'));
  const ledgers = documents('signals').filter((d) => d.slug.startsWith('_'));
  const newest = (docs: Document[]) => [...docs].sort((a, b) => (b.date ?? '').localeCompare(a.date ?? '') || b.slug.localeCompare(a.slug));
  const allScans = newest(signals.filter((d) => d.date && d.slug.includes('-scan')));
  const scans = allScans.slice(0, 4);
  const latestScan = allScans[0] ?? null;
  const latestScans = allScans.filter((d) => d.date === latestScan?.date).sort((a, b) => a.slug.localeCompare(b.slug));
  const scanItems = scans.flatMap((d) => parseScanItems(files[`signals/${d.slug}.md`], d.date!));
  // The feed is anchored to the latest scan (never the machine clock); the view can further filter it.
  const cutoff = latestScan?.date ? new Date(Date.parse(latestScan.date) - 28 * 86400000).toISOString().slice(0, 10) : null;
  const changeEnd = [latestScan?.date, ...constraints.map((c) => c.updated), ...companies.flatMap((c) => c.changes.map((v) => v.date))]
    .filter((v): v is string => Boolean(v)).sort().at(-1) ?? '';
  const addChanges = (changes: Change[], ids: string[], source: string) => {
    for (const change of changes) if (cutoff && quarterOf(change.date) !== null && change.date >= cutoff && change.date <= changeEnd) {
      for (const cid of ids) {
        const item = scanItem(change.text, change.date, cid, '变更');
        scanItems.push({ ...item, source: item.source === '未填' ? source : item.source });
      }
    }
  };
  constraints.forEach((c) => addChanges(c.changelog, [c.id], `constraints/${c.slug}.md`));
  companies.forEach((c) => addChanges(c.changes, c.constraintIds, `companies/${c.slug}.md`));
  scanItems.sort((a, b) => b.date.localeCompare(a.date) || a.cid.localeCompare(b.cid));
  // A and B cover different research scopes. Never discard one or backfill from an older week.
  const panel = latestScans.flatMap((d) => parsePanel(files[`signals/${d.slug}.md`]))
    .filter((item, index, items) => items.findIndex((other) => other.category === item.category && other.text === item.text) === index);
  const scanSection = (name: string) => latestScans.flatMap((d) => {
    const body = namedSection(files[`signals/${d.slug}.md`], name)?.trim();
    return body ? [latestScans.length > 1 ? `### [${d.title}](/signals/${d.slug}/)\n\n${body}` : body] : [];
  }).join('\n\n');
  const reviews = documents('reviews');
  const referencedReviews = new Set(reviews.flatMap((d) => {
    const intro = files[`reviews/${d.slug}.md`].split(/^##\s/m)[0];
    const previous = intro.match(/上一次[：:]\s*reviews\/([^\s/]+?)\.md/)?.[1];
    return previous && previous !== d.slug ? [previous] : [];
  }));
  // Date takes precedence; within a day, unreferenced chain tails precede older reviews.
  const orderedReviews = [...reviews].sort((a, b) => (b.date ?? '').localeCompare(a.date ?? '')
    || Number(referencedReviews.has(a.slug)) - Number(referencedReviews.has(b.slug))
    || b.slug.localeCompare(a.slug));
  const qualityReview = orderedReviews.find((d) => parseQuality(files[`reviews/${d.slug}.md`]).length) ?? null;
  const rejectedReview = orderedReviews.find((d) => parseRejected(files[`reviews/${d.slug}.md`]).length) ?? null;
  const entries = register.map((r) => ({ ...r, dossier: byId.get(r.id) ?? null,
    supplySegments: byId.get(r.id)?.supply !== '未填' && byId.get(r.id)?.supplySegments.length
      ? byId.get(r.id)!.supplySegments : r.supplySegments.length ? r.supplySegments : byId.get(r.id)?.supplySegments ?? [],
    stage: byId.get(r.id)?.stage ?? normalizeStage(r.hypothesis),
    ...Object.fromEntries(['attribute', 'supply', 'advantage'].map((key) => {
      const value = byId.get(r.id)?.[key as 'attribute' | 'supply' | 'advantage'];
      return [key, value && value !== '未填' ? value : r[key as 'attribute' | 'supply' | 'advantage']];
    })) as Pick<RegisterEntry, 'attribute' | 'supply' | 'advantage'>,
    map: maps.find((m) => m.slug.startsWith(`${r.segmentId}-`)) ?? null }));
  let jobData: Record<string, unknown> = {};
  try { jobData = JSON.parse(files['tasks/jobs.json'] ?? '{}') ?? {}; }
  catch { console.warn('[T8] tasks/jobs.json 非法，已忽略'); }
  const jobs = Object.entries(jobData).map(([name, value]) => {
    const job = (value ?? {}) as Record<string, string>;
    return { name, job: job.job ?? '', status: job.status ?? '', started: job.started ?? '' };
  }).sort((a, b) => b.started.localeCompare(a.started) || a.name.localeCompare(b.name));
  return { research: parseResearch(files['docs/RESEARCH-FRAMEWORK.md']), researchHtml: renderMarkdown(files['docs/RESEARCH-FRAMEWORK.md'] ?? '', 'docs/RESEARCH-FRAMEWORK.md'), register, constraints, entries, maps, segments, demand: parseDemand(registerText), reviews, signals, ledgers, jobs,
    supplyRelations: parseSupplyRelations(files['signals/_supply-dependencies.md'], entries.map(entry => entry.id)),
    markets, why, next, scanItems, candidates: parseCandidates(files['reviews/_candidates.md'] ?? ''), glossary: parseGlossary(files['docs/GLOSSARY.md'] ?? ''),
    brief: parseBrief(files['docs/BRIEF.md'] ?? ''), watchlist: parseWatchlist(files['watchlist.md'] ?? ''),
    currentStatus: parseCurrentStatus(files['signals/_weekly-status.md'] ?? ''),
    indicators: parseIndicators(files['signals/_scan-list.md'] ?? ''), panel, latestScan, latestScans,
    stageCandidates: scanSection('阶段变动候选'), immediateReview: scanSection('立即复核'),
    quality: qualityReview ? parseQuality(files[`reviews/${qualityReview.slug}.md`]) : [], qualityReview,
    rejected: rejectedReview ? parseRejected(files[`reviews/${rejectedReview.slug}.md`]) : [], rejectedReview,
    design: renderMarkdown(files['docs/DESIGN.md'] ?? '', 'docs/DESIGN.md'),
    phaseSections: renderParts(files['docs/DESIGN.md'] ?? '', 'docs/DESIGN.md').sections.filter((s) => /^(4|8)\./.test(s.title)),
    companies,
    hypothesisCount: entries.filter((e) => !e.dossier).length,
    phase: files['docs/PHASE.md']?.split(/\r?\n/)[0].trim() || '未填',
    updated: [registerText.match(/更新[：:]\s*(\d{4}-\d{2}-\d{2})/)?.[1], ...constraints.map((c) => c.updated)]
      .filter((v): v is string => Boolean(v)).sort().at(-1) ?? '未填' };
}
export type KnowledgeBase = ReturnType<typeof parseKnowledgeBase>;
export type Entry = KnowledgeBase['entries'][number];
