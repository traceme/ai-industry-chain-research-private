import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { KB_ROOT } from './load.ts';
import { parseGuide } from './guide.ts';
type Scenario = { valuePerShare: number; marginToValue: number; cash: number; growth: number; discount: number; terminal: number };
export type CompanyValue = { ticker: string; price: number; priceDate: string; priceSource: string; source: string; proposedEntryRange: number[]; requiredGrowth: number; scenarios: Record<string, Scenario> };
export function loadGuide(root = KB_ROOT) {
  const path = join(root, 'docs/RESEARCH-GUIDE.md');
  const guide = parseGuide(existsSync(path) ? readFileSync(path, 'utf8') : '');
  let values: CompanyValue[] = [];
  if (guide.valuationPath && existsSync(join(root, guide.valuationPath))) {
    const data = JSON.parse(readFileSync(join(root, guide.valuationPath), 'utf8'));
    values = (data.companies ?? []).filter((c: CompanyValue) => guide.companies.some(row => row.ticker === c.ticker)
      && Number.isFinite(c.price) && c.price > 0 && /^\d{4}-\d{2}-\d{2}$/.test(c.priceDate)
      && ['保守', '基准', '积极'].every(label => Number.isFinite(c.scenarios?.[label]?.valuePerShare) && c.scenarios[label].valuePerShare > 0));
  }
  return { ...guide, values: guide.companies.flatMap(row => values.filter(c => c.ticker === row.ticker)),
    priceDates: [...new Set(values.map(c => c.priceDate))] };
}
