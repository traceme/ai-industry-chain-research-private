import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { parseGuide, familiesFor, companyMatches } from '../src/lib/guide.ts';
import { loadGuide } from '../src/lib/load-guide.ts';
import { loadRevenueMechanisms } from '../src/lib/load-outlook.ts';

test('guide classifies only the 17 evidenced tickers, supports mixed mechanisms and exact matching', () => {
  const guide = loadGuide();
  assert.equal(guide.steps.length, 5);
  assert.equal(guide.families.length, 5);
  assert.deepEqual([...new Set(guide.families.flatMap(f => f.tickers))].sort(), loadRevenueMechanisms().companies.map(c => c.ticker).sort());
  assert.equal(familiesFor(guide, 'MKSI').length, 2);
  assert.equal(familiesFor(guide, 'QCOM').length, 2);
  assert.deepEqual(familiesFor(guide, 'TEL.A'), []);
  assert.deepEqual(familiesFor(guide, 'NVDA'), []);
});
test('guide preserves unknowns and rejects unsafe local source paths', () => {
  assert.deepEqual(parseGuide().families, []);
  assert.equal(parseGuide().valuationPath, null);
  assert.equal(parseGuide('情景来源：sources/archive/../../secret.json').valuationPath, null);
  const guide = parseGuide('## 收费机制分组\n\n| 标识 | 分组 | 下一笔收入 | 优势来源 | 必查风险 | 公司 |\n|---|---|---|---|---|---|\n| parts | 部件 | — | — | — | TEL,TEL,bad |\n| parts | 重复 | — | — | — | APH |\n');
  assert.equal(guide.families.length, 1);
  assert.equal(guide.families[0].driver, '待核验');
  assert.deepEqual(guide.families[0].tickers, ['TEL']);
});
test('missing guide/model or incomplete scenario does not invent a company price', () => {
  const root = mkdtempSync(join(tmpdir(), 'research-guide-'));
  try {
    assert.deepEqual(loadGuide(root).values, []);
    mkdirSync(join(root, 'docs'));
    const input = readFileSync(new URL('../../docs/RESEARCH-GUIDE.md', import.meta.url), 'utf8');
    writeFileSync(join(root, 'docs/RESEARCH-GUIDE.md'), input);
    assert.deepEqual(loadGuide(root).values, []);
    const source = parseGuide(input).valuationPath;
    mkdirSync(join(root, source, '..'), { recursive: true });
    writeFileSync(join(root, source), JSON.stringify({ companies: [{ ticker: 'TEL', price: 10, priceDate: '2026-11-23', scenarios: {} }] }));
    assert.deepEqual(loadGuide(root).values, []);
  } finally { rmSync(root, { recursive: true, force: true }); }
});
test('latest values retain exact archived dates and calculations in authored reading order', () => {
  const guide = loadGuide();
  const data = JSON.parse(readFileSync(new URL(`../../${guide.valuationPath}`, import.meta.url), 'utf8'));
  assert.deepEqual(guide.values.map(c => c.ticker), guide.companies.map(c => c.ticker));
  assert.equal(guide.values.length, 7);
  assert.deepEqual(guide.priceDates, ['2026-11-23']);
  for (const row of guide.values) assert.deepEqual(row, data.companies.find(c => c.ticker === row.ticker));
});
test('company filters intersect and distinguish unclassified from non-recurring', () => {
  const row = { decision: '价格等待', families: ['installed', 'production'], query: 'MKSI 仪器 耗材' };
  assert.ok(companyMatches(row, { family: 'production', decision: '价格等待', query: ' mksi ' }));
  assert.equal(companyMatches(row, { family: 'software' }), false);
  assert.equal(companyMatches(row, { decision: '价值候选' }), false);
  assert.equal(companyMatches(row, { family: 'unknown' }), false);
  assert.ok(companyMatches({ ...row, families: [] }, { family: 'unknown' }));
  assert.ok(companyMatches(row, {}));
});
