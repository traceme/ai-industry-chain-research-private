/** Authored company-specific mechanisms; no inference from sector, price or ticker similarity. */
export const UNKNOWN_REVENUE = '未知：尚未逐项拆分收入驱动与重复收费机制';
export type RevenueMechanism = { ticker: string; mechanism: string; boundary: string; source: string | null };
const cell = (value?: string) => value && value !== '—' ? value : '';
export function parseRevenueMechanisms(text = '') {
  const date = text.match(/^更新：\s*(\d{4}-\d{2}-\d{2})/m)?.[1] ?? null;
  const body = text.replace(/\r\n/g, '\n').split('## 公司机制\n')[1]?.split(/\n## /)[0] ?? '';
  const companies: RevenueMechanism[] = [];
  for (const line of body.split('\n').filter(line => line.trim().startsWith('|'))) {
    const [ticker, mechanism, boundary, source] = line.trim().split('|').slice(1, -1).map(value => cell(value.trim()));
    if (!/^[A-Z][A-Z0-9.-]*$/.test(ticker ?? '') || companies.some(row => row.ticker === ticker)) continue;
    companies.push({ ticker, mechanism: mechanism || UNKNOWN_REVENUE, boundary: boundary || '证据边界未填',
      source: /^https:\/\/[^\s]+$/.test(source ?? '') || /^\/reviews\/[a-z0-9-]+\/$/.test(source ?? '') ? source : null });
  }
  return { date, companies };
}
export function revenueFor(rows: RevenueMechanism[], ticker: string): RevenueMechanism {
  return rows.find(row => row.ticker === ticker) ?? { ticker, mechanism: UNKNOWN_REVENUE,
    boundary: '未填不表示无重复收入；需逐项核验业务范围、收费单位和持续条件。', source: null };
}
