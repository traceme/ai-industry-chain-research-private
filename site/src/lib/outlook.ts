/** Current judgments are authored in Markdown. No stage, price or confidence inference. */
export const PRIORITIES = ['主研究', '并行研究', '条件观察', '迁移观察'] as const;
export const MATURITY_LAYERS = ['覆盖', '事实', '机制', '现金', '定价', '反证'] as const;
const STATES = ['已建立', '部分', '可检验', '待验证', '未配对', '已定义'];
const known = (value: string | undefined) => value && value !== '—' ? value : '未填';
function rows(text: string, title: string, width: number): string[][] {
  const body = text.replace(/\r\n/g, '\n').split(`## ${title}\n`)[1]?.split(/\n## /)[0] ?? '';
  return body.split('\n').filter(line => line.trim().startsWith('|')).slice(1)
    .map(line => line.trim().split('|').slice(1, -1).map(x => x.trim()))
    .filter(row => /^[a-z][a-z0-9-]*$/.test(row[0] ?? ''))
    .map(row => Array.from({ length: width }, (_, i) => known(row[i])));
}
const unique = <T extends { id: string }>(values: T[]): T[] => values.filter((v, i) => values.findIndex(x => x.id === v.id) === i);
const caseId = (value: string) => /^[a-z][a-z0-9-]*$/.test(value) ? value : null;
export function parseOutlook(text = '') {
  const date = text.match(/^更新：\s*(\d{4}-\d{2}-\d{2})/m)?.[1] ?? null;
  const cases = unique(rows(text, '示范索引', 8).filter(r => /^[a-z0-9-]+$/.test(r[7])).map(([id, title, mechanism, company, ticker, constraint, conclusion, slug]) => ({ id, title, mechanism, company, ticker, constraint, conclusion, slug })));
  const linkCase = (value: string) => cases.some(c => c.id === caseId(value)) ? value : null;
  return {
    date, quarter: text.match(/^季度：\s*(.+)$/m)?.[1]?.trim() ?? '季度未填',
    judgments: unique(rows(text, '季度裁决', 7).map(([id, title, priority, judgment, support, reversal, sample]) => ({ id, title, priority: (PRIORITIES as readonly string[]).includes(priority) ? priority : '未填', judgment, support, reversal, sample: linkCase(sample) }))),
    comparisons: unique(rows(text, '跨卡点比较', 13).map(([id, title, mechanism, priority, rent, response, cash, expectation, reversal, evidenceDate, constraints, sample, revenue]) => ({ id, title, mechanism, revenue: revenue === '未填' ? '未知：尚未拆分收入驱动与重复收费机制' : revenue, priority: (PRIORITIES as readonly string[]).includes(priority) ? priority : '未填', rent, response, cash, expectation, reversal, evidenceDate, ids: constraints.match(/\bC\d{2,}\b/g) ?? [], sample: linkCase(sample) }))),
    maturity: unique(rows(text, '分层成熟度', 10).map(([id, title, ...cells]) => ({ id, title, layers: MATURITY_LAYERS.map((label, i) => ({ label, state: STATES.includes(cells[i]) ? cells[i] : '未填' })), can: cells[6], cannot: cells[7] }))),
    changes: unique(rows(text, '变化追踪', 8).map(([id, eventDate, recordedAt, kind, subject, change, impact, slug]) => ({ id, eventDate, recordedAt, kind, subject, change, impact, slug: /^[a-z0-9-]+$/.test(slug) ? slug : null }))),
    cases,
  };
}
export type Outlook = ReturnType<typeof parseOutlook>;
export function filterComparisons(rows: Outlook['comparisons'], mechanism = '', priority = '', query = '') {
  const needle = query.trim().toLocaleLowerCase();
  return rows.filter(row => (!mechanism || row.mechanism === mechanism) && (!priority || row.priority === priority) && (!needle || [row.title, row.mechanism, ...row.ids, row.rent, row.revenue, row.cash].join(' ').toLocaleLowerCase().includes(needle)));
}
/** Normalized positive FCFF0=1, explicit ten-year growth followed by perpetual growth. */
export function impliedGrowth(multiple: number, discount = .10, terminal = .03, years = 10): number | null {
  if (![multiple, discount, terminal, years].every(Number.isFinite) || multiple <= 0 || discount <= terminal || discount <= 0 || terminal <= -1 || !Number.isInteger(years) || years < 1 || years > 50) return null;
  const pv = (growth: number) => {
    let value = 0;
    for (let t = 1; t <= years; t++) value += ((1 + growth) / (1 + discount)) ** t;
    return value + ((1 + growth) / (1 + discount)) ** years * (1 + terminal) / (discount - terminal);
  };
  let low = -.5, high = 1;
  if (multiple < pv(low) || multiple > pv(high)) return null;
  for (let i = 0; i < 80; i++) { const middle = (low + high) / 2; if (pv(middle) < multiple) low = middle; else high = middle; }
  return (low + high) / 2;
}
