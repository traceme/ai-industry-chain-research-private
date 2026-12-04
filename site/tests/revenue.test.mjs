import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parseRevenueMechanisms, revenueFor, UNKNOWN_REVENUE } from '../src/lib/revenue.ts';
const source = readFileSync(new URL('../../docs/REVENUE-MECHANISMS.md', import.meta.url), 'utf8');
const data = parseRevenueMechanisms(source);
test('all valued companies and cases have explicit mechanisms, not sector inheritance', () => {
  assert.equal(data.date, '2026-11-24');
  assert.equal(data.companies.length, 17);
  const values = JSON.parse(readFileSync(new URL('../../sources/archive/2026-11-22-us-review/valuation-calculations.json', import.meta.url), 'utf8'));
  for (const ticker of [...values.companies.map(x => x.ticker), 'APH', 'KLAC', 'ENTG', 'MKSI', 'SNPS', 'IREN']) {
    const row = revenueFor(data.companies, ticker);
    assert.notEqual(row.mechanism, UNKNOWN_REVENUE); assert.ok(row.boundary); assert.ok(row.source);
  }
  assert.match(revenueFor(data.companies, 'LRCX').mechanism, /Reliant/);
  assert.match(revenueFor(data.companies, 'IREN').boundary, /接受.*回款/);
  assert.equal(revenueFor(data.companies, 'TELWY').mechanism, UNKNOWN_REVENUE);
  assert.equal(revenueFor(data.companies, 'tel').mechanism, UNKNOWN_REVENUE);
});
test('missing, partial, duplicate and unsafe source values cannot imply recurring revenue', () => {
  assert.deepEqual(parseRevenueMechanisms(), { date: null, companies: [] });
  const partial = parseRevenueMechanisms('## 公司机制\n| 代码 | 收入 | 边界 | 依据 |\n|---|---|---|---|\n| ABC | — | | javascript:alert(1) |\n| ABC | 后面的重复行 | x | https://example.com |\n| XYZ | 混合 | 待核 | //example.com |\n');
  assert.equal(partial.companies.length, 2);
  assert.equal(revenueFor(partial.companies, 'ABC').mechanism, UNKNOWN_REVENUE);
  assert.equal(revenueFor(partial.companies, 'ABC').source, null);
  assert.equal(revenueFor(partial.companies, 'XYZ').source, null);
  assert.equal(revenueFor(partial.companies, 'MISSING').mechanism, UNKNOWN_REVENUE);
  assert.deepEqual(parseRevenueMechanisms(source.replace(/\n/g, '\r\n')), data);
});
