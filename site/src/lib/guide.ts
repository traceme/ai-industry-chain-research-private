/** Curated navigation is authored, never inferred from industry membership. */
function rows(text: string, heading: string) {
  const body = text.replace(/\r\n/g, '\n').split(`## ${heading}\n`)[1]?.split(/\n## /)[0] ?? '';
  return body.split('\n').filter(line => line.trim().startsWith('|')).slice(1)
    .map(line => line.split('|').slice(1, -1).map(cell => cell.trim()));
}
const filled = (value?: string) => value && value !== '—' ? value : '待核验';
export function parseGuide(text = '') {
  const seen = new Set<string>();
  const families = rows(text, '收费机制分组').filter(r => /^[a-z][a-z-]*$/.test(r[0]) && !seen.has(r[0]) && seen.add(r[0]))
    .map(([id, title, driver, moat, risk, tickers]) => ({ id, title: filled(title), driver: filled(driver), moat: filled(moat), risk: filled(risk),
      tickers: [...new Set((tickers ?? '').split(',').map(t => t.trim()).filter(t => /^[A-Z][A-Z0-9.-]*$/.test(t)))] }));
  return {
    date: text.match(/^更新：\s*(\d{4}-\d{2}-\d{2})/m)?.[1] ?? null,
    review: text.match(/^最新复核：\s*(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)$/m)?.[1] ?? null,
    valuationPath: text.match(/^情景来源：\s*(sources\/archive\/\d{4}-\d{2}-\d{2}-[a-z0-9-]+\/valuation-calculations\.json)$/m)?.[1] ?? null,
    steps: rows(text, '五个问题').filter(r => /^[a-z][a-z-]*$/.test(r[0])).map(([id, title, check, trap]) => ({ id, title: filled(title), check: filled(check), trap: filled(trap) })),
    families,
    companies: rows(text, '重点公司阅读顺序').filter(r => /^[A-Z][A-Z0-9.-]*$/.test(r[0])).map(([ticker, status, thesis, reversal]) => ({ ticker, status: filled(status), thesis: filled(thesis), reversal: filled(reversal) })),
  };
}
export type Guide = ReturnType<typeof parseGuide>;
export function familiesFor(guide: Guide, ticker: string) {
  return guide.families.filter(family => family.tickers.includes(ticker));
}
export function companyMatches(row: { decision: string; families: string[]; query: string }, filters: { decision?: string; family?: string; query?: string }) {
  return (!filters.decision || filters.decision === row.decision)
    && (!filters.family || (filters.family === 'unknown' ? row.families.length === 0 : row.families.includes(filters.family)))
    && (!filters.query?.trim() || row.query.toLowerCase().includes(filters.query.trim().toLowerCase()));
}
