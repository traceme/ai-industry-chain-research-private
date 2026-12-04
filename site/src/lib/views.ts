import type { Access, Company, Constraint, Entry, KnowledgeBase, MarketRule, Rent, Stage } from './kb.ts';
import { ATTRIBUTES, STAGE_NAMES, NON_TICKERS, extractTickers, tickerContexts, inferMarkets, parseAccess, parseSourceNote, plain, stripEvidence, purityOf, PANEL_CATEGORIES, PANEL_STATUSES, quarterOf, quarterLabel, quarterIndex, typeGroup } from './kb.ts';
export { quarterOf, quarterLabel } from './kb.ts';

export function panelStatus(value: string): string {
  return ({ '部分读数': '部分', '本周未取': '未取' } as Record<string, string>)[value] ?? (PANEL_STATUSES.includes(value) ? value : '未填');
}
export function indicatorSummary(kb: Pick<KnowledgeBase, 'indicators'>) {
  return { total: kb.indicators.length,
    statuses: [...PANEL_STATUSES, '未填'].map((status) => ({ status,
      count: kb.indicators.filter((item) => panelStatus(item.status) === status).length,
    })),
  };
}
export function panelCards(kb: Pick<KnowledgeBase, 'indicators' | 'panel'>) {
  return PANEL_CATEGORIES.map((category) => {
    const rows = kb.indicators.filter((i) => i.panel === category);
    return { category, count: rows.length,
      statuses: [...PANEL_STATUSES, '未填'].map((status) => ({ status, count: rows.filter((r) => panelStatus(r.status) === status).length })),
      text: kb.panel.filter((p) => p.category === category).map((p) => p.text).join('\n') || '未知',
    };
  });
}

export const MARKETS = ['日本', '韩国', '台湾', '美国', '欧洲', 'A股', '香港', '未上市'];
export const MAP_LEVELS = [
  { id: 0, label: '需求与资金', question: '谁在付费，钱到了没', segments: ['11', '17'], indexes: ['14', '15', '16'] },
  { id: 1, label: '算力芯片', question: '算力芯片够不够', segments: ['01', '10'], indexes: [] },
  { id: 2, label: '存储与封装', question: '存储与封装跟不跟得上', segments: ['02', '03'], indexes: [] },
  { id: 3, label: '互联与光', question: '互联与光能否连起来', segments: ['05'], indexes: [] },
  { id: 4, label: '电力、散热、土建', question: '电力、散热、土建装不装得下', segments: ['06', '07', '08', '09'], indexes: [] },
  { id: 5, label: '材料、耗材、设备', question: '材料、耗材、设备供不供得上', segments: ['04'], indexes: [] },
  { id: 6, label: '人才', question: '人手够不够', segments: [], indexes: [] },
];
export const MIGRATION_LAYERS = MAP_LEVELS.slice(1).map((l) => ({ title: l.label, segments: l.segments }));
function inLevel(entry: Entry, id: number): boolean {
  if (entry.id === 'C63') return id === 6;
  const level = MAP_LEVELS.find((l) => l.id === id);
  return level ? [...level.segments, ...level.indexes].includes(entry.segmentId) : ['12', '13'].includes(entry.segmentId);
}
export function migrationLayers(kb: KnowledgeBase) {
  return MIGRATION_LAYERS.map((layer, i) => ({ ...layer,
    entries: (kb.entries ?? []).filter((e) => inLevel(e, i + 1)),
  }));
}
export const TIMELINE_START = 2026 * 4 + 3;
export const TIMELINE_END = 2032 * 4 + 3;
export function reliefWindow(c: Pick<Constraint, 'annotated' | 'reliefQuarters'>, axis: [number, number] = [TIMELINE_START, TIMELINE_END]) {
  const base = quarterOf(c.annotated);
  if (base === null || !c.reliefQuarters) return null;
  const [min, max] = c.reliefQuarters;
  if (min < 0 || max < min) return null;
  const start = base + min, end = base + max;
  const visible = end >= axis[0] && start <= axis[1];
  // Inclusive quarter cells; labels retain the original, unclipped range.
  const left = Math.max(axis[0], start) - axis[0];
  const right = Math.min(axis[1], end) - axis[0];
  return { start, end, label: `${quarterLabel(start)}—${quarterLabel(end)}`, visible,
    column: visible ? left + 1 : 1, span: visible ? right - left + 1 : 0,
    clipped: start < axis[0] || end > axis[1] };
}

export const TIMELINE_AXIS = ['2022Q1', '2032Q4'] as const;
const AXIS_START = quarterIndex(TIMELINE_AXIS[0])!, AXIS_END = quarterIndex(TIMELINE_AXIS[1])!;
export function asOfQuarter(kb: Pick<KnowledgeBase, 'updated'>): number | null { return quarterOf(kb.updated); }
export function currentBinding(kb: KnowledgeBase) {
  return (kb.entries ?? []).filter(isCurrent);
}
/** A separate subsection of currentBinding, never an extra count in the current KPI. */
export function longStay(kb: KnowledgeBase) {
  return currentBinding(kb).filter(({ dossier: c }) => typeGroup(c!.type) === '技术垄断' &&
    (c!.fields?.['阶段']?.includes('长期停留') || c!.next?.stage === '维持'));
}
export function upcoming(kb: KnowledgeBase) {
  const asOf = asOfQuarter(kb);
  const entries = (kb.entries ?? []).filter(({ dossier: c }) => {
    if (!c) return false;
    if (['S0', 'S1'].includes(c.stage)) return true;
    const start = c.next?.window ? quarterIndex(c.next.window[0]) : null;
    return ['S1', 'S2'].includes(c.next?.stage ?? '') && start !== null && asOf !== null && start > asOf && start <= asOf + 6;
  });
  const appendix = (kb.entries ?? []).filter((e) => !e.dossier && e.grade === 'C' && ['S0', 'S1'].includes(e.stage));
  return { entries, appendix };
}
export function expectedRelief(kb: KnowledgeBase) {
  const start = (c: Constraint) => c.next?.window ? quarterIndex(c.next.window[0])! : Infinity;
  return (kb.entries ?? []).filter((e) => e.dossier?.next?.stage === 'S4')
    .sort((a, b) => start(a.dossier!) - start(b.dossier!) || a.id.localeCompare(b.id));
}

/** Keep the original cell's exchange context; a bare European alias is not a US listing. */
export function usTickers(rent: Rent[]) {
  const seen = new Set<string>();
  return rent.flatMap((r) => tickerContexts(r.tickerText ?? r.ticker).flatMap((cell) => {
    // C60 explicitly says Sweden / Nasdaq Stockholm: that is not the US Nasdaq.
    const us = /\b(?:US|USA|NYSE|Nasdaq(?!\s+(?:Stockholm|Copenhagen|Helsinki))|ADR|ADS|OTC)\b|美国|美股|纳斯达克|纽交所|纽约证券交易所/i.test(cell);
    const explicitUs = /\b(?:US|NYSE|Nasdaq(?!\s+(?:Stockholm|Copenhagen|Helsinki)))\b/i.test(cell);
    if (!us) return []; // No exchange evidence is not a verified US listing.
    const purity = r.purity === '未填' ? purityOf(stripEvidence(r.purityText ?? '').replace(/^推断[：:]\s*/, '')) : r.purity;
    return extractTickers(cell).filter((code) => (/^[A-Z]{3,5}$/.test(code) || (explicitUs && /^[A-Z]{2}$/.test(code))) && !NON_TICKERS.has(code)).flatMap((ticker) => {
      if (seen.has(ticker)) return [];
      seen.add(ticker);
      return [{ ticker, company: r.company, purity: ['高', '中', '低'].includes(purity) ? purity : '—' }];
    });
  }));
}

export function importanceOf(c: Pick<Constraint, 'durability' | 'annotated' | 'reliefQuarters'> | null) {
  const relief = c ? reliefWindow(c) : null;
  if (c?.durability != null && c.durability >= 4) return { level: '高', reason: `档案持久性评分为 ${c.durability}/5。` } as const;
  if (relief && relief.start >= quarterIndex('2028Q3')!) return { level: '高', reason: `预计从 ${quarterLabel(relief.start)} 起缓解，不早于 2028 年下半年。` } as const;
  if (c?.durability === 3) return { level: '中', reason: '档案持久性评分为 3/5，预计缓解起点未达到高重要程度条件。' } as const;
  return { level: '待定', reason: c?.durability == null ? '档案尚未填写持久性评分。' : `档案持久性评分为 ${c.durability}/5，现有规则未定义该评分的重要程度。` } as const;
}

export function briefStage(stage: Stage): string { return stage === '待定' ? STAGE_NAMES[stage] : `${stage} ${STAGE_NAMES[stage]}`; }
/** Presentation-only terminology; the source Markdown and other pages stay verbatim. */
export function briefWording(text: string): string {
  return text.replace(/回溯推断/g, '按公开事件倒推').replace(/研究观察窗|观察窗/g, '预计时间窗').replace(/缓解窗口/g, '预计缓解时间').replace(/拿租者/g, '相关公司').replace(/三维状态/g, '供需、优势与定价状态').replace(/涨幅/g, '价格上升幅度');
}
const BRIEF_TYPES = new Map(ATTRIBUTES.map((attribute, i) => [attribute, ['产能不够', '技术或生态垄断', '交付能力'][i] ?? attribute]));
function briefTargets(entry: Entry) {
  const rent = entry.dossier?.rent ?? [], tickers = usTickers(rent);
  const companies = rent.filter((r) => !usTickers([r]).length).slice(0, 2).map((r) => `${r.company}（${r.ticker}）`).join('、');
  return { tickers, noUs: `无美股；主要公司：${rent.length ? companies || '未填' : '未填（档案拿租者表待修复）'}` };
}
export function conclusionRows(kb: KnowledgeBase) {
  const order = { 高: 0, 中: 1, 待定: 2 };
  return currentBinding(kb).map((entry) => {
    const c = entry.dossier!, relief = reliefWindow(c);
    return { entry, type: BRIEF_TYPES.get(entry.attribute) ?? entry.attribute, stage: briefStage(entry.stage),
      supply: entry.supply, importance: importanceOf(c), relief,
      reliefText: relief ? `${relief.label}（推断）` : '未知', ...briefTargets(entry),
      basis: stripEvidence(c.summary?.[0] ?? '').replace(/^阶段与一句依据\s*[：:]\s*/, '')
        .replace(/（来源[：:][^）]*）|\(来源[：:][^)]*\)/g, '').trim() || '未填' };
  }).sort((a, b) => order[a.importance.level] - order[b.importance.level]
    || (b.relief?.start ?? -Infinity) - (a.relief?.start ?? -Infinity) || a.entry.id.localeCompare(b.entry.id));
}
export function upcomingRows(kb: KnowledgeBase) {
  return upcoming(kb).entries.map((entry) => ({ entry, stage: briefStage(entry.stage), ...briefTargets(entry),
    windowText: entry.dossier?.next.window ? `${entry.dossier.next.window.join('—')}（推断）` : '未知' }));
}
/** Inclusive quarter cells. Preserve real endpoints in labels even when clipped. */
export function evolutionRange(start: number, end: number) {
  const visible = start <= end && end >= AXIS_START && start <= AXIS_END;
  return { start, end, visible, column: visible ? Math.max(start, AXIS_START) - AXIS_START + 1 : 1,
    span: visible ? Math.min(end, AXIS_END) - Math.max(start, AXIS_START) + 1 : 0,
    clipped: start < AXIS_START || end > AXIS_END };
}
export function timelineRows(kb: KnowledgeBase) {
  const asOf = asOfQuarter(kb);
  const layers = migrationLayers(kb);
  return kb.entries.map((entry) => {
    const c = entry.dossier, history = c?.history ?? [], last = history.at(-1);
    const layer = layers.find((l) => l.entries.some((e) => e.id === entry.id))?.title ?? '背景与延伸';
    const kind = c ? history.length ? 'history' : 'current-only' : 'register-only';
    const segments = history.slice(0, -1).map((h) => ({
      ...evolutionRange(quarterIndex(h.start) ?? AXIS_START, Math.min(quarterIndex(h.end) ?? asOf ?? AXIS_END, asOf ?? AXIS_END)),
      stage: h.stage, uncertain: h.start === '不详', title: `${h.stage} · ${h.start}—${h.end} · 回溯推断 · ${h.event} · ${h.claim} · ${h.source}`,
    }));
    const start = last ? quarterIndex(last.start) ?? AXIS_START : c ? quarterOf(c.annotated) : asOf;
    const current = start !== null && asOf !== null ? { ...evolutionRange(start, asOf), stage: entry.stage,
      uncertain: last?.start === '不详', title: last ? `${entry.stage} · ${last.start}—${quarterLabel(asOf)}（至今） · 回溯推断 · ${last.event} · ${last.claim} · ${last.source}` :
        `${entry.stage} · ${c ? `标注 ${c.annotated}；历程未填` : '登记假设，未核验'} · 截至 ${quarterLabel(asOf)}` } : null;
    const projection = c?.next.window ? { ...evolutionRange(quarterIndex(c.next.window[0])!, quarterIndex(c.next.window[1])!),
      stage: c.next.stage === '维持' ? c.stage : c.next?.stage ?? '待定',
      title: `${c.next?.stage ?? '待定'} · ${c.next.windowText} · 推断（研究观察窗，待检验假设） · ${c.next.trigger} · ${c.next.claim} · ${c.next.basis}` } : null;
    const relief = c ? reliefWindow(c, [AXIS_START, AXIS_END]) : null;
    const nodes = (c?.nodes ?? []).flatMap((node) => {
      const date = node.date.match(/\b\d{4}-\d{2}-\d{2}\b/)?.[0];
      const quarter = node.date.match(/\b\d{4}Q[1-4]\b/)?.[0];
      const index = date ? quarterOf(date) : quarter ? quarterIndex(quarter) : null;
      return index === null ? [] : [{ ...evolutionRange(index, index), ...node,
        title: `${node.node} · ${node.status} · ${node.date} · ${node.claim} · ${node.source}` }];
    });
    return { entry, layer, kind, segments, current, projection, relief, nodes, asOf };
  }).sort((a, b) => {
    const order = [...MIGRATION_LAYERS.map((l) => l.title), '背景与延伸'];
    return order.indexOf(a.layer) - order.indexOf(b.layer) || a.entry.segmentId.localeCompare(b.entry.segmentId) || a.entry.id.localeCompare(b.entry.id);
  });
}
export type TimelineRow = ReturnType<typeof timelineRows>[number];
export function reviewPassed(verdict = '') { return /^通过(?:$|[，,。；;（(\s])/.test(verdict); }
export function progressStats(kb: KnowledgeBase) {
  return ['A', 'B', 'C', 'D'].map((grade) => {
    const entries = (kb.entries ?? []).filter((e) => e.grade === grade);
    return { grade, total: entries.length, filed: entries.filter((e) => e.dossier).length,
      reviewed: entries.filter((e) => e.dossier?.review).length,
      passed: entries.filter((e) => reviewPassed(e.dossier?.review?.verdict)).length };
  });
}
/** Grade counts describe registered entries, including those without a dossier. */
export function briefKpis(kb: KnowledgeBase): { id: string; label: string; value: number | string }[] {
  return [
    { id: 'register', label: '登记卡点', value: kb.register.length },
    { id: 'dossiers', label: '档案', value: kb.constraints.length },
    ...progressStats(kb).map((s) => ({ id: `grade-${s.grade}`, label: `${s.grade} 级卡点`, value: s.total })),
    { id: 'companies', label: '公司档案', value: kb.companies.length },
    { id: 'watchlist', label: '跟踪清单', value: kb.watchlist.length },
    { id: 'indicators', label: '扫描指标', value: kb.indicators.length },
    { id: 'ledgers', label: '账本', value: kb.ledgers.length },
    { id: 'reviews', label: '复盘', value: kb.reviews.length },
    { id: 'maps', label: '结构层', value: kb.maps.length },
    { id: 'updated', label: '最近更新', value: kb.updated },
  ];
}
export function recentChanges(kb: KnowledgeBase) {
  return kb.constraints.flatMap((c) => c.changelog.map((change) => ({ ...change, id: c.id, title: c.title })))
    .sort((a, b) => b.date.localeCompare(a.date) || a.id.localeCompare(b.id)).slice(0, 30)
    .map((change) => ({ ...change, text: Array.from(change.text).slice(0, 100).join(''), href: `/c/${change.id}/#变更日志` }));
}
export function jobState(status: string) {
  if (/^(completed|success|succeeded|done)$/.test(status)) return { label: '已完成', stage: 'S2' };
  if (/^(started|running|in_progress)$/.test(status)) return { label: '进行中', stage: 'S1' };
  if (/^(failed|error|cancelled|canceled)$/.test(status)) return { label: '失败 / 取消', stage: 'S4' };
  return { label: status || '未填', stage: '待定' };
}


// T8 transforms: clocks, market rules and content are explicit snapshot inputs.
const PURITY_SCORE: Record<string, number> = { 高: 3, 中: 2, 低: 1 };
const IMPORTANCE_SCORE: Record<string, number> = { 高: 3, 中: 2, 待定: 1 };
const purityScore = (value = '') => PURITY_SCORE[value] ?? 0;
const importanceScore = (entry?: Entry) => IMPORTANCE_SCORE[importanceOf(entry?.dossier ?? null).level];
const present = (value?: string | null) => Boolean(value && !['未填', '—', '-'].includes(value));
function isCurrent(entry: Entry): boolean {
  const c = entry.dossier;
  return Boolean(c && ['S2', 'S3'].includes(c.stage) && ['局部紧张', '普遍紧张'].includes(c.supply));
}
const windowStart = (entry: Entry) => quarterIndex(entry.dossier?.next?.window?.[0] ?? '') ?? Infinity;
const byWindow = (a: Entry, b: Entry) => windowStart(a) - windowStart(b) || a.id.localeCompare(b.id);
const levelLabel = (entry: Entry) => MAP_LEVELS.find((l) => inLevel(entry, l.id))?.label ?? '背景与延伸';
function levelNext(kb: KnowledgeBase, id: number): string {
  const level = MAP_LEVELS.find((l) => l.id === id);
  const segments = id === 6 ? (kb.entries ?? []).filter((e) => e.id === 'C63').map((e) => e.segmentId)
    : [...(level?.segments ?? []), ...(level?.indexes ?? [])];
  const first = [...new Set(segments)].sort()[0];
  return kb.next?.[first] || (kb.maps ?? []).find((m) => m.slug.startsWith(first + '-'))?.next || '未填';
}
export function currentCount(kb: KnowledgeBase): number { return currentBinding(kb).length; }
export function ledgerCount(kb: KnowledgeBase): number {
  return (kb.ledgers ?? []).filter((d) => d.slug.startsWith('_') && d.slug !== '_scan-list').length;
}
export function highlightRow(entry: Entry): boolean {
  const segments = entry.supplySegments?.length ? entry.supplySegments :
    [{ state: entry.supply ?? '', note: entry.supply ?? '' }];
  const confirmed = segments.filter((segment) => !/[（(]候选[）)]/.test(segment.note));
  return confirmed.some((segment) => segment.state === '普遍紧张') ||
    (['S2', 'S3'].includes(entry.stage) && confirmed.some((segment) => segment.state === '局部紧张') &&
      entry.grade === 'A' && importanceOf(entry.dossier ?? null).level === '高');
}
export function levelPosition(entries: Entry[], updated = latestDate(entries.flatMap((e) => [e.dossier?.annotated, e.dossier?.updated]))): string {
  const current = entries.filter(isCurrent);
  if (!current.length) return '无当前紧张；接下来 ' + upcoming({ entries, updated } as KnowledgeBase).entries.length + ' 个';
  return current.length + ' 个当前紧张卡点中 ' + current.filter((e) => e.dossier?.stage === 'S3').length + ' 个处于 S3 共识顶';
}
export function layerTightSince(entries: Entry[]): string | null {
  return entries.flatMap((e) => e.dossier?.history ?? []).filter((h) => ['S2', 'S3'].includes(h.stage) && quarterIndex(h.start) !== null)
    .map((h) => h.start).sort()[0] ?? null;
}
export function enteredQuarter(c?: Pick<Constraint, 'history'> | null): string { return c?.history?.at(-1)?.start || '不详'; }

/** Carrier hard rules apply even when the source access cell is blank. */
export function admissionOf(access: Access | string = '', market = '', rules: MarketRule[] = []): Access['admission'] {
  const raw = typeof access === 'string' ? access : access.raw;
  const context = market + ' ' + (typeof access === 'string' ? '' : access.vehicle);
  const policy = parseAccess('载体：' + (context.trim() || '未填') + '；' + (raw || ''), market, rules).admission;
  if (['暂不交易', '范围外', '待确认'].includes(policy)) return policy;
  return parseAccess(raw || '', market, rules).admission;
}
type Listing = { ticker: string; market: string; vehicle: string; access: Access; admission: Access['admission']; primary: boolean };
/** Split legacy multi-carrier prose at carrier boundaries, not currency/access fields. */
function carrierAccess(raw: string, ticker: string): string {
  const normalized = raw.replace(/\b([A-Z0-9]+)-([A-Z]{1,3})\b/g, '$1.$2');
  const vehicle = normalized.match(/载体[：:]([\s\S]*?)(?=[；;]\s*币种[：:]|$)/)?.[1];
  const vehicles = vehicle?.split(/[、，]/) ?? [];
  const ownVehicle = vehicles.find((v) => extractTickers(v).includes(ticker));
  if (vehicles.length > 1 && ownVehicle) {
    const admission = normalized.match(/(?:^|[；;])\s*准入[：:]([\s\S]*)/)?.[1] ?? '';
    const ownAdmission = admission.split(/[，,、]/).find((v) => extractTickers(v).includes(ticker)) ?? admission;
    const currency = normalized.match(/币种[：:]([^；;]*)/)?.[1] ?? '未填';
    const liquidity = normalized.match(/流动性[：:]([^；;]*)/)?.[1] ?? '未核实';
    return `载体：${ownVehicle}；币种：${currency}；流动性：${liquidity}；准入：${ownAdmission}`;
  }
  const parts = raw.split(/[；;]\s*(?=(?:ADR|ADS|本地普通股|本地[：:\s]))/i);
  if (parts.length < 2) return raw;
  return parts.find((part) => extractTickers(part).includes(ticker)) ?? raw;
}
function listing(ticker: string, market: string, raw: string, context: string, rules: MarketRule[]): Listing {
  const scoped = carrierAccess(raw, ticker);
  const vehicleContext = (context + ' ' + scoped).replace(/非\s*ADR/gi, '注册普通股');
  const vehicle = market === '美国' ? (/\bOTC(?:QX|QB)?\b|\bPink\b/i.test(vehicleContext) || /^[A-Z]{4}[YF]$/.test(ticker) ? 'OTC'
    : /\bADR\b|\bADS\b/.test(vehicleContext) ? 'ADR／ADS' : '本地普通股') : '本地';
  const access = parseAccess(scoped, ticker + ' ' + market, rules);
  const admission = admissionOf(scoped, ticker + ' ' + market + ' ' + vehicle, rules);
  return { ticker, market, vehicle, access: { ...access, admission }, admission, primary: false };
}
function rentListings(r: Rent, rules: MarketRule[] = []): Listing[] {
  if (/\bETF\b/i.test([r.company, r.tickerText, r.ticker].join(' '))) return [];
  const raw = (r.tickerText || r.ticker || '').replace(/A\s*股/g, '中国上市');
  const us = new Set(usTickers([r]).map((t) => t.ticker));
  const baseCodes = extractTickers(raw, rules);
  // Legacy rows put additional ADR identities in access rather than the ticker cell.
  const adrs = [...(r.access || '').matchAll(/(?:ADR|ADS)(?:另列|[：:\s／])*([A-Z]{1,5})\b/g)]
    .map((m) => m[1]).filter((code) => !NON_TICKERS.has(code) && !/^(USD|TWD|JPY|KRW|HKD|CNY|RMB|EUR|GBP|CHF|SEK|CAD|AUD|SGD)$/.test(code));
  return [...new Set([...baseCodes, ...adrs])].map((ticker) => {
    const ownContext = tickerContexts(raw).filter(context => extractTickers(context, rules).includes(ticker)).join('；');
    const exchangeContext = baseCodes.reduce((text, code) => text.replaceAll(code, ''), ownContext);
    const exchangeMarket = inferMarkets(exchangeContext, rules).find((m) => m !== '美国');
    const market = ticker.includes('.') ? inferMarkets(ticker, rules)[0] ?? '范围外'
      : adrs.includes(ticker) || us.has(ticker) ? '美国' : exchangeMarket ?? '未填';
    return listing(ticker, market, r.access || '', adrs.includes(ticker) ? 'ADR ' + raw : ownContext, rules);
  });
}
function registerRents(entry: Entry): Rent[] {
  let depth = 0, start = 0;
  const parts: string[] = [], text = entry.holders || '';
  for (let i = 0; i < text.length; i++) {
    if ('（('.includes(text[i])) depth++;
    if ('）)'.includes(text[i])) depth = Math.max(0, depth - 1);
    if (!depth && /[、；;]/.test(text[i])) { parts.push(text.slice(start, i)); start = i + 1; }
  }
  parts.push(text.slice(start));
  return parts.filter((p) => /[（(]/.test(p)).map((part) => ({
    company: part.split(/[（(]/)[0].trim(), ticker: part.match(/[（(]([^）)]*)[）)]/)?.[1] || '', tickerText: part.match(/[（(]([^）)]*)[）)]/)?.[1] || '',
    purity: '未填', purityText: '未填', share: '未填', note: '登记，未核验', access: '', accessPending: false,
    market: '未填', markets: [],
  }));
}
function holderRows(entry: Entry, kb: KnowledgeBase) {
  return (entry.dossier?.rent ?? registerRents(entry)).flatMap((r) => rentListings(r, kb.markets).map((t) => ({
    ...t, company: r.company, purity: r.purity || '未填', registerOnly: !entry.dossier,
  }))).sort((a, b) => Number(b.market === '美国') - Number(a.market === '美国') ||
    purityScore(b.purity) - purityScore(a.purity) || a.ticker.localeCompare(b.ticker));
}
export function leadTickers(entries: Entry[], kb: KnowledgeBase) {
  const current = entries.filter(isCurrent), nextIds = new Set(upcoming(kb).entries.map((e) => e.id));
  const rows = (subset: Entry[]) => subset.flatMap((e) => usTickers(e.dossier?.rent ?? []).map((t) => ({ ...t, entry: e })));
  const candidates = rows(current);
  if (!candidates.length) candidates.push(...rows(entries.filter((e) => nextIds.has(e.id))));
  const counts = new Map<string, number>();
  for (const entry of entries.filter((e) => e.dossier)) {
    for (const t of usTickers(entry.dossier?.rent ?? [])) counts.set(t.ticker, (counts.get(t.ticker) ?? 0) + 1);
  }
  candidates.sort((a, b) => purityScore(b.purity) - purityScore(a.purity) || importanceScore(b.entry) - importanceScore(a.entry) ||
    (counts.get(b.ticker) ?? 0) - (counts.get(a.ticker) ?? 0) || a.ticker.localeCompare(b.ticker));
  const tickers = [...new Set(candidates.map((t) => t.ticker))].slice(0, 2)
    .map((ticker) => { const t = candidates.find((c) => c.ticker === ticker)!;
      return { ticker, company: t.company, purity: t.purity, importance: importanceOf(t.entry.dossier).level, count: counts.get(ticker) ?? 0 }; });
  const fallback = entries.filter((e) => e.dossier).flatMap((e) => holderRows(e, kb)).filter((r) => r.market !== '美国')
    .sort((a, b) => purityScore(b.purity) - purityScore(a.purity) || a.ticker.localeCompare(b.ticker))[0] ?? null;
  return { none: tickers.length === 0, tickers, fallback: tickers.length ? null : fallback };
}
function countsFor(entries: Entry[], kb: KnowledgeBase) {
  const upcomingIds = new Set(upcoming(kb).entries.map((e) => e.id));
  const codes = new Set(entries.flatMap((e) => holderRows(e, kb).map((h) => h.ticker)));
  return { dossier: entries.filter((e) => e.dossier).length, register: entries.length,
    current: entries.filter(isCurrent).length, upcoming: entries.filter((e) => upcomingIds.has(e.id)).length,
    companies: (kb.companies ?? []).filter((c) => (c.tickers ?? []).some((t) => codes.has(t.ticker))).length };
}
export function mapLevels(kb: KnowledgeBase) {
  return MAP_LEVELS.map((level) => {
    const entries = (kb.entries ?? []).filter((e) => inLevel(e, level.id));
    return { ...level, segments: [...level.segments], indexes: [...level.indexes], counts: countsFor(entries, kb),
      leads: leadTickers(entries, kb), next: levelNext(kb, level.id), claim: '推断',
      demandCount: level.id === 0 ? (kb.demand ?? []).length : 0, ledgerCount: level.id === 0 ? ledgerCount(kb) : 0 };
  });
}
/** Original segment groups; row indexes run through the entire level. Background uses levelId='background'. */
export function mapRows(kb: KnowledgeBase, levelId: number | string) {
  const entries = (kb.entries ?? []).filter((e) => inLevel(e, Number(levelId)))
    .sort((a, b) => (a.segmentId ?? '').localeCompare(b.segmentId ?? '') || a.id.localeCompare(b.id));
  const nextIds = new Set(upcoming(kb).entries.map((e) => e.id));
  return [...new Set(entries.map((e) => e.segmentId))].map((id) => ({
    id, label: (kb.segments ?? []).find((s) => s.id === id)?.title ?? entries.find((e) => e.segmentId === id)?.segment ?? '未填',
    rows: entries.filter((e) => e.segmentId === id).map((e) => ({
      index: entries.indexOf(e) + 1, id: e.id, name: e.name || '未填', attribute: e.attribute || '未填', stage: e.stage || '待定',
      annotated: e.dossier?.annotated || '未填', supply: e.supply || '未填', supplySegments: e.supplySegments ?? [],
      holders: holderRows(e, kb).slice(0, 3), why: kb.why?.[e.id] || e.dossier?.summary?.[0] || '未填', claim: '推断',
      relief: e.dossier ? reliefWindow(e.dossier)?.label ?? '未知' : '未知', isCurrent: isCurrent(e),
      isUpcoming: nextIds.has(e.id), highlight: highlightRow(e), registerOnly: !e.dossier,
    })),
  }));
}
export function segmentCounts(kb: KnowledgeBase) {
  return [...(kb.segments ?? [])].sort((a, b) => a.id.localeCompare(b.id))
    .map((s) => ({ id: s.id, label: s.title, ...countsFor((kb.entries ?? []).filter((e) => e.segmentId === s.id), kb) }));
}

type TargetSource = { name: string; listings: Listing[]; company?: Company; entry?: Entry; rent?: Rent; registerOnly: boolean };
const cleanName = (name = '') => stripEvidence(name).replace(/[（(][^）)]*[）)]/g, '').trim();
const sentence = (text = '') => plain(text).match(/^[\s\S]*?[。！？!?]/)?.[0] || plain(text);
function sourceUrls(text = ''): string[] {
  return [...new Set((text.match(/https?:\/\/[^\s<>"，；、（）\[\]]+/g) ?? []).map((u) => u.replace(/[).,;。]+$/, '')))];
}
const dateMillis = (date = '') => quarterOf(date) === null ? null : Date.parse(date + 'T00:00:00Z');
const latestDate = (dates: (string | null | undefined)[]) => dates.filter((d): d is string => dateMillis(d ?? '') !== null).sort().at(-1) ?? '未填';
export function targets(kb: KnowledgeBase) {
  const entries = kb.entries ?? [], sources: TargetSource[] = [];
  for (const company of kb.companies ?? []) {
    if (/\bETF\b/i.test(company.title ?? company.name)) continue;
    const listings = (company.tickers ?? []).map((t) => listing(t.ticker, t.market, company.access?.raw || '', carrierAccess(company.access?.raw || '', t.ticker), kb.markets ?? []));
    if (listings.length) sources.push({ name: company.name, listings, company, registerOnly: false });
  }
  for (const entry of entries) {
    for (const rent of entry.dossier?.rent ?? registerRents(entry)) {
      const listings = rentListings(rent, kb.markets);
      if (listings.length) sources.push({ name: rent.company, listings, entry, rent, registerOnly: !entry.dossier });
    }
  }
  const parents = sources.map((_, i) => i), owner = new Map<string, number>();
  const root = (i: number): number => { while (parents[i] !== i) i = parents[i]; return i; };
  sources.forEach((source, i) => source.listings.forEach(({ ticker }) => {
    const previous = owner.get(ticker);
    if (previous !== undefined) parents[root(i)] = root(previous);
    else owner.set(ticker, i);
  }));
  const groups = new Map<number, TargetSource[]>();
  sources.forEach((s, i) => { const id = root(i); groups.set(id, [...(groups.get(id) ?? []), s]); });
  return [...groups.values()].flatMap((group) => {
    const companies = group.flatMap((s) => s.company ? [s.company] : []), company = companies[0];
    const related = new Map<string, { entry: Entry; purity: string }>();
    for (const source of group) {
      if (source.entry) {
        const old = related.get(source.entry.id), purity = source.rent?.purity || '未填';
        if (!old || purityScore(purity) > purityScore(old.purity)) related.set(source.entry.id, { entry: source.entry, purity });
      }
    }
    // Per-constraint row ratings take precedence; profile links only fill absent rows.
    for (const profile of companies) for (const id of profile.constraintIds ?? []) {
      const entry = entries.find((e) => e.id === id);
      if (entry && !related.has(id)) related.set(id, { entry, purity: profile.purity || '未填' });
    }
    const constraints = [...related.values()].sort((a, b) => purityScore(b.purity) - purityScore(a.purity) ||
      importanceScore(b.entry) - importanceScore(a.entry) || a.entry.id.localeCompare(b.entry.id));
    const main = constraints[0]?.entry;
    // Orphan profiles cannot produce a card with an invented primary constraint.
    if (!main) return [];
    const mainSource = group.filter((s) => s.entry?.id === main.id).sort((a, b) =>
      purityScore(b.rent?.purity) - purityScore(a.rent?.purity))[0];
    const preferred = [...group].sort((a, b) => Number(Boolean(b.company)) - Number(Boolean(a.company)) ||
      Number(b === mainSource) - Number(a === mainSource) || Number(a.registerOnly) - Number(b.registerOnly));
    // A shared symbol can denote separate exchange carriers (ASML Amsterdam / Nasdaq).
    const known = new Set(group.flatMap(s => s.listings.filter(t => t.market !== '未填').map(t => t.ticker)));
    // An unqualified mention adds provenance, not a third security beside known listings.
    const codes = [...new Set(group.flatMap((s) => s.listings.filter(t => t.market !== '未填' || !known.has(t.ticker)).map((t) => t.ticker + '|' + t.market)))];
    const tickers = codes.map((code) => {
      const variants = preferred.flatMap((s) => s.listings.filter((t) => t.ticker + '|' + t.market === code));
      const t = variants[0], withAccess = variants.find((v) => present(v.access.raw));
      return withAccess ? { ...t, access: withAccess.access, admission: withAccess.admission } : { ...t };
    }).sort((a, b) => Number(b.market === '美国') - Number(a.market === '美国') ||
      Number(a.vehicle === 'OTC') - Number(b.vehicle === 'OTC') || a.ticker.localeCompare(b.ticker));
    const primary = tickers[0];
    primary.primary = true;
    const names = [...new Set(group.map((s) => cleanName(s.name)).filter(Boolean))].sort((a, b) => b.length - a.length || a.localeCompare(b));
    const name = company?.name || names[0] || '未填', watch = (kb.watchlist ?? []).find((w) => w.id === main.id);
    const companyChanges = companies.flatMap((c) => c.changes ?? []), updated = latestDate(companyChanges.map((c) => c.date));
    const rentTexts = group.filter((s) => s.rent).map((s) => [s.rent!.tickerText, s.rent!.share, s.rent!.purityText, s.rent!.note, s.rent!.access].join(' '));
    const cutoff = dateMillis(kb.latestScan?.date ?? ''), changes = [...companyChanges, ...constraints.flatMap((c) => c.entry.dossier?.changelog ?? [])];
    const rawThesis = present(company?.thesis) ? company!.thesis : present(mainSource?.rent?.note) ? mainSource!.rent!.note : main.dossier?.summary?.[2] || '未填';
    return [{ key: primary.ticker, name, aliases: names.filter((n) => n !== name), tickers, markets: [...new Set(tickers.map((t) => t.market))],
      constraints: constraints.map(({ entry, purity }) => ({ id: entry.id, name: entry.name, stage: entry.stage, purity })),
      purity: present(company?.purity) ? company!.purity : constraints[0].purity,
      supply: main.supply || '未填', access: primary.access, admission: primary.admission, thesis: sentence(rawThesis), claim: '推断',
      valuation: { date: company?.valuationDate || '未填', wording: company && present(company.valuationDate) && watch ? watch.thesis : '未评估' },
      updated: present(updated) ? updated : main.dossier?.updated || '未填',
      sourceCount: companies.reduce((sum, c) => sum + (c.sourceCount ?? 0), 0) + new Set(rentTexts.flatMap(sourceUrls)).size,
      companySlug: company?.slug ?? null,
      independentCount: [...new Set(rentTexts), ...companies.map((c) => c.html ?? '')].reduce((sum, t) => sum + parseSourceNote(t).independent, 0),
      registerOnly: group.every((s) => s.registerOnly),
      changedRecently: cutoff !== null && changes.some((c) => (dateMillis(c.date) ?? -Infinity) >= cutoff - 14 * 86400000),
      rejected: (kb.rejected ?? []).some((r) => (r.match(/\bC\d{2}\b/g) ?? []).includes(main.id)),
      depth: company ? '公司档案' : constraints.some((c) => c.entry.dossier && c.entry.grade === 'A') ? 'A'
        : constraints.some((c) => c.entry.dossier) ? 'B' : '仅登记',
    }];
  }).sort((a, b) => importanceScore(entries.find((e) => e.id === b.constraints[0].id)) - importanceScore(entries.find((e) => e.id === a.constraints[0].id)) ||
    purityScore(b.purity) - purityScore(a.purity) || a.key.localeCompare(b.key));
}

export type Target = ReturnType<typeof targets>[number];
/** Neutral terminology for excerpts; full source wording remains in the dossiers. */
export function targetText(text = ''): string {
  const replacements: Record<string, string> = { 拿租者: '相关公司', 观察窗: '研究窗口', 买入: '交易操作', 卖出: '退出操作',
    加仓: '增加配置', 减仓: '降低配置', 目标价: '价格预期', 入场: '研究触发', 确信度: '证据强度', 持仓: '配置' };
  return text.replace(/拿租者|观察窗|买入|卖出|加仓|减仓|目标价|入场|确信度|持仓/g, (word) => replacements[word]);
}
export const admissionLabel = (status: Access['admission']) => status === '范围外' ? '待确认' : status;
export function targetCard(target: Target, kb: KnowledgeBase) {
  const company = (kb.companies ?? []).find((c) => c.slug === target.companySlug);
  const entries = target.constraints.flatMap((c) => (kb.entries ?? []).filter((e) => e.id === c.id));
  const main = entries[0];
  const label = (text: string) => /准入|载体/.test(text) ? '准入变更' : /建档/.test(text) ? '建档'
    : /反证|否定/.test(text) ? '反证' : /升[为级]|降[为级]|[ABCD]级/.test(text) ? '升降级'
    : /阶段|S\d.*(?:→|到)/.test(text) ? '阶段变更' : '复核';
  const records: { date: string; label: string; text: string; href: string }[] = [];
  for (const c of company?.changes ?? []) records.push({ ...c, label: label(c.text), href: `/companies/${company!.slug}/` });
  for (const entry of entries) {
    const href = `/c/${entry.id}/`;
    for (const c of entry.dossier?.changelog ?? []) records.push({ ...c, text: `${entry.id} · ${c.text}`, label: label(c.text), href });
    for (const h of entry.dossier?.history ?? []) records.push({ date: h.start, label: '阶段变更', text: `${entry.id} · ${h.stage} · ${h.event}`, href });
    for (const n of entry.dossier?.nodes ?? []) records.push({ date: n.date, label: n.status === '已发生' ? '节点兑现' : '复核', text: `${entry.id} · ${n.node} · ${n.status} · ${n.claim}`, href });
    for (const w of (kb.watchlist ?? []).filter((w) => w.id === entry.id && present(w.verified))) records.push({ date: w.verified, label: '复核', text: `${entry.id} · watchlist 核验`, href });
  }
  records.sort((a, b) => b.date.localeCompare(a.date));
  return { ...target, records, rejectedDate: kb.rejectedReview?.date ?? '未填',
    supplyDetail: main?.supplySegments?.map((s) => `${s.label}：${s.state} ${s.note}`).join('；') || target.supply,
    filter: { markets: target.markets, levels: [...new Set(entries.flatMap((e) => MAP_LEVELS.filter((l) => inLevel(e, l.id)).map((l) => String(l.id))))],
      segments: [...new Set(entries.map((e) => e.segmentId))], purity: target.purity, admission: admissionLabel(target.admission),
      stage: main?.stage ?? '待定', supply: target.supply, company: Boolean(company), registerOnly: target.registerOnly,
      search: [target.name, ...target.aliases, ...target.tickers.map((t) => t.ticker)].join(' ') },
  };
}

export const ROTATION_TRIGGERS = {
  缓解中: '产能短缺型进入 S4 后股价常先于盈利回落；核验新产能排期、同规格价格、交期是否同时出现',
  共识顶: 'S3 触发退出复核，不是交易指令；区分持续工艺租与周期缺货租',
  确认中: '技术垄断型的复核时点是市场错判其持久性时；核心风险是技术替代',
  接下来: 'S0 到 S1 是建仓研究窗口；进入 watchlist 前必答四问',
  候选: '新议题先作候选评估写入 reviews/',
} as const;
function rotationEntry(e: Entry) {
  return { id: e.id, name: e.name || '未填', level: levelLabel(e), stage: e.stage, entered: enteredQuarter(e.dossier),
    tickers: usTickers(e.dossier?.rent ?? []).slice(0, 2), supply: e.supply || '未填',
    window: e.dossier?.next?.window ?? null, windowText: e.dossier?.next?.windowText || '未知',
    trigger: e.dossier?.next?.trigger || '未填', claim: '推断' };
}
export function rotationCards(kb: KnowledgeBase) {
  const current = currentBinding(kb), currentIds = new Set(current.map((e) => e.id));
  const relief = (kb.entries ?? []).filter((e) => !currentIds.has(e.id) &&
    (['S4', 'S5'].includes(e.stage) || ['扩产爬坡', '缓解', '过剩'].includes(e.supply)));
  const reliefIds = new Set(relief.map((e) => e.id));
  // Overlapping future records belong to current / relief before upcoming.
  const next = upcoming(kb), future = next.entries.filter((e) => !currentIds.has(e.id) && !reliefIds.has(e.id)).sort(byWindow);
  const candidates = next.appendix.filter((e) => !reliefIds.has(e.id));
  const long = new Set(longStay(kb).map((e) => e.id)), response = expectedRelief(kb);
  const knownResponse = response.filter((e) => Number.isFinite(windowStart(e)));
  const definitions = [
    { label: '缓解中', members: relief, text: relief.length ? '按档案核验供给响应' : '最早预计进入供给响应的 3 个', next: relief.length ? [] : knownResponse.slice(0, 3) },
    { label: '共识顶', members: current.filter((e) => e.dossier?.stage === 'S3'), text: '预计进入供给响应：按窗口起点前 3；窗口未知只计数', next: knownResponse.slice(0, 3) },
    { label: '确认中', members: current.filter((e) => e.dossier?.stage === 'S2'), text: '列各档案观察窗触发条件前 3', next: current.filter((e) => e.dossier?.stage === 'S2').slice(0, 3) },
    { label: '接下来', members: future, text: '预计进入确认：观察窗起点最近的 3 个', next: future.slice(0, 3) },
    { label: '候选', members: candidates, text: '出现产品级紧缺或持续收费权证据才编号建档', next: [] },
  ] as const;
  return definitions.map((d) => {
    const evaluations = d.label === '候选' ? (kb.candidates ?? []).map((c) => ({ ...c, registered: false,
      href: (c.file ?? '').match(/reviews\/([^/\s]+)\.md/) ? '/reviews/' + c.file.match(/reviews\/([^/\s]+)\.md/)![1] + '/' : null })) : [];
    return { label: d.label, count: d.members.length, members: [...d.members],
      entries: d.label === '候选' ? d.members.map((e) => ({ id: e.id, name: e.name, level: e.grade, layer: levelLabel(e),
        status: '登记，未核验', file: 'constraints/_register.md', href: '/ledger/', registered: true })) : d.members.map(rotationEntry),
      evaluations, evaluationCount: evaluations.length,
      longStay: d.label === '确认中' ? d.members.filter((e) => long.has(e.id)).map(rotationEntry) : [],
      longStayLabel: '技术或生态垄断，可长期停留',
      nextStop: { text: d.text, entries: d.next.map(rotationEntry), unknown: d.label === '共识顶' ? response.length - knownResponse.length : 0, claim: '推断' },
      trigger: ROTATION_TRIGGERS[d.label] };
  });
}
export function levelMatrix(kb: KnowledgeBase) {
  const current = currentBinding(kb), future = upcoming(kb).entries, relief = expectedRelief(kb);
  return MAP_LEVELS.slice(1).map((level) => {
    const entries = (kb.entries ?? []).filter((e) => inLevel(e, level.id)), next = future.filter((e) => inLevel(e, level.id)).sort(byWindow);
    return { level: level.label, position: entries.some(isCurrent) ? levelPosition(entries, kb.updated) : '无当前紧张；接下来 ' + next.length + ' 个',
      current: current.filter((e) => inLevel(e, level.id)).map(rotationEntry), upcoming: next.map(rotationEntry),
      relief: relief.filter((e) => inLevel(e, level.id)).map(rotationEntry), tightSince: layerTightSince(entries),
      next: levelNext(kb, level.id), claim: '推断' };
  });
}
export function changesFeed(kb: KnowledgeBase, days = 28) {
  const anchor = dateMillis(kb.latestScan?.date ?? '');
  if (anchor === null) return [];
  const cutoff = anchor - Math.max(0, days) * 86400000;
  // Include post-scan dossier edits already in the snapshot, matching K1.
  return (kb.scanItems ?? []).filter((i) => (dateMillis(i.date) ?? -Infinity) >= cutoff)
    .map((i) => ({ ...i, category: i.tags?.includes('首次补录') ? '首次补录' : i.tags?.includes('本周未取') ? '本周未取' : i.kind }))
    // Consumers choose their preview size; /panel/ must retain the rest for expansion.
    .sort((a, b) => b.date.localeCompare(a.date) || a.cid.localeCompare(b.cid));
}
export function staleness(kb: KnowledgeBase, today: string) {
  const scan = dateMillis(kb.latestScan?.date ?? ''), now = dateMillis(today);
  const days = scan === null || now === null ? null : Math.max(0, Math.floor((now - scan) / 86400000));
  return { date: kb.latestScan?.date ?? null, days, stale: days !== null && days > 10 };
}
/** Audit source cells, before admissionOf applies the account policy overrides. One cell = one conflict. */
export function carrierConflicts(kb: KnowledgeBase) {
  const cells = [
    ...(kb.constraints ?? []).flatMap((c) => (c.rent ?? []).map((r) => ({
      id: c.id, href: `/c/${c.id}/`, label: r.company, raw: r.access ?? '',
      market: [r.tickerText, r.ticker, r.market, ...(r.markets ?? [])].join(' '),
    }))),
    ...(kb.companies ?? []).map((c) => ({
      id: c.slug, href: `/companies/${c.slug}/`, label: c.name, raw: c.access?.raw ?? '',
      market: (c.tickers ?? []).map((t) => t.ticker + ' ' + t.market).join(' '),
    })),
  ];
  return cells.filter(({ raw, market }) => {
    const context = market + ' ' + raw;
    const localTaiwan = /\.TW(?:O)?\b|台湾本地|台灣本地|台股本地/i.test(context)
      || (/台湾|台灣|台股/.test(market) && !/ADR|ADS/i.test(context));
    if (localTaiwan && !raw.includes('暂不交易')) return true;

    // H3 fields can combine companies. Metadata labels must not become company boundaries.
    const metadata = /^(?:载体与准入|载体|币种|流动性|准入|来源)$/;
    const companies = raw.replace(/([^；;：:（）()\n]+)[：:](?=\s*本地)/g,
      (match, label) => metadata.test(label.trim()) ? match : '；' + match)
      .split(/[；;\n]\s*(?!(?:载体与准入|载体|币种|流动性|准入|来源)\s*[：:])(?=[^；;：:（）()\n]+[：:])/)
      .map((part) => part.trim()).filter(Boolean);
    const restricted = (text: string) => /\bOTC(?:QX|QB)?\b|\.HK\b|港股|香港/i.test(text);
    const splitCarriers = (text: string) => text.split(/[；;]\s*(?=(?:本地|ADR|ADS|A股|港股)\s)/i);
    const carrier = /^(?:本地|ADR|ADS|A股|港股)\s+([A-Z0-9]+(?:\.[A-Z]+)?)/i;
    return companies.some((company) => {
      const admission = /准入[：:]\s*/.exec(company);
      const inventory = admission ? company.slice(0, admission.index) : company;
      const statements = admission ? company.slice(admission.index + admission[0].length) : company;
      const descriptions = splitCarriers(inventory.replace(/^[^；;：:]+[：:]\s*(?=本地)/, ''))
        .flatMap((description) => description.split('、'));
      return splitCarriers(statements).some((part) => {
        const ticker = carrier.exec(part)?.[1];
        // A scoped status inherits only its own carrier's market, never another carrier's.
        const scope = ticker ? part + ' ' + descriptions.filter((description) => carrier.exec(description)?.[1] === ticker).join(' ')
          : company + (companies.length === 1 ? ' ' + market : '');
        const status = part.split(/[；;]\s*(?:币种|流动性|来源)[：:]/)[0];
        const confirmed = /(?:准入[：:]\s*|准入)已确认/.test(part)
          || ((admission || ticker) && /^(?:已确认|(?:本地|ADR|ADS|A股|港股)\s+[^；;]*已确认)/i.test(status));
        const dated = [...part.matchAll(/准入已确认[（(]委托人\s*(\d{4}-\d{2}-\d{2})[）)]/g)]
          .some((match) => quarterOf(match[1]) !== null);
        return restricted(scope) && confirmed && !dated;
      });
    });
  });
}
export function predictionLedger(kb: KnowledgeBase) {
  const asOf = latestDate([kb.updated, kb.latestScan?.date]), quarter = quarterOf(asOf);
  type Record = { id: string; name: string; text: string; expected: string; actual: string; deviation: number | null; claim: string };
  const groups: { label: string; entries: Record[] }[] = ['到期待核对', '阶段变更记录', '观察窗到期未变', '被否定假说', '退出复核条件']
    .map((label) => ({ label, entries: [] }));
  const record = (c: Constraint, text: string, expected = '未填', actual = '未填'): Record => {
    const q = (v: string) => quarterIndex(v) ?? quarterOf(v), from = q(expected), to = q(actual);
    return { id: c.id, name: c.title, text, expected, actual, deviation: from !== null && to !== null ? to - from : null, claim: '推断' };
  };
  for (const c of kb.constraints ?? []) {
    for (const node of c.nodes ?? []) {
      const dates = (node.date ?? '').match(/\d{4}-\d{2}-\d{2}|\d{4}Q[1-4]/g) ?? [];
      const expected = dates[0] ?? '', actual = /实际|→/.test(node.date) ? dates[1] ?? '未填' : '未填';
      const due = quarterIndex(expected), date = dateMillis(expected);
      if (node.status === '排期' && (date !== null ? date < (dateMillis(asOf) ?? -Infinity) : due !== null && quarter !== null && due < quarter)) {
        groups[0].entries.push(record(c, node.node, expected, actual));
      }
    }
    const history = c.history ?? [];
    for (let i = 1; i < history.length; i++) if (history[i].stage !== history[i - 1].stage) {
      groups[1].entries.push(record(c, history[i - 1].stage + ' → ' + history[i].stage + '：' + history[i].event, '未填', history[i].start));
    }
    const end = quarterIndex(c.next?.window?.[1] ?? '');
    if (quarter !== null && end !== null && end < quarter && c.next?.stage && !['维持', '待定', c.stage].includes(c.next.stage)) {
      groups[2].entries.push(record(c, c.next.trigger, c.next.window![1]));
    }
  }
  groups[3].entries = (kb.rejected ?? []).map((text) => ({ id: text.match(/\bC\d{2}\b/)?.[0] ?? '', name: '被否定假说', text,
    expected: '未填', actual: kb.rejectedReview?.date || '未填', deviation: null, claim: '推断' }));
  groups[4].entries = (kb.watchlist ?? []).filter((w) => present(w.exit)).map((w) => ({ id: w.id, name: w.name, text: w.exit,
    expected: '未填', actual: w.verified || '未填', deviation: null, claim: '推断' }));
  return groups;
}
