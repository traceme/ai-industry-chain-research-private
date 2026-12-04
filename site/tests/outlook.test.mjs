import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parseOutlook, filterComparisons, impliedGrowth } from '../src/lib/outlook.ts';
const source = readFileSync(new URL('../../docs/RESEARCH-OUTLOOK.md', import.meta.url), 'utf8');
const outlook = parseOutlook(source);
test('quarterly output covers three distinct mechanisms with partial group pricing and explicit delivery gaps', () => {
  assert.equal(outlook.date, '2026-11-25');
  assert.equal(outlook.judgments.length, 3); assert.equal(outlook.comparisons.length, 7);
  assert.equal(new Set(outlook.cases.map(c => c.mechanism)).size, 3);
  for (const sample of outlook.cases) {
    const maturity = outlook.maturity.find(m => m.id === sample.id);
    assert.equal(maturity.layers.length, 6);
    assert.equal(maturity.layers.find(l => l.label === '定价').state, sample.id === 'delivery' ? '未配对' : '部分');
    const text = readFileSync(new URL(`../../reviews/${sample.slug}.md`, import.meta.url),'utf8');
    for (const label of ['卡点','迁移','公司','现金','市场预期','反证']) assert.match(text, new RegExp('## '+label));
  }
  assert.equal(outlook.changes.find(c => c.id === 'monthly').eventDate, '2026-10');
  assert.equal(outlook.changes.find(c => c.id === 'monthly').recordedAt, '2026-11-11');
});
test('absent, incomplete or unsupported fields stay unknown; duplicate IDs cannot inflate coverage', () => {
  const empty = parseOutlook(); assert.equal(empty.date,null); assert.deepEqual(empty.cases,[]);
  const partial = parseOutlook('## 季度裁决\n| A | B |\n|---|---|\n| item | Name | 任意排名 |\n| item | Duplicate | 主研究 |\n');
  assert.equal(partial.judgments.length,1);assert.equal(partial.judgments[0].priority,'未填');assert.equal(partial.judgments[0].support,'未填');assert.equal(partial.judgments[0].sample,null);
  const bad = parseOutlook('## 示范索引\n| a | b |\n|---|---|\n| bad | x | x | x | x | x | x | ../../secret |\n');assert.deepEqual(bad.cases,[]);
  assert.deepEqual(parseOutlook(source.replace(/\n/g,'\r\n')),outlook);
  assert.equal(parseOutlook(source.replace(/\|---[^\n]+\n/g, '')).comparisons[0].id,'logic');
});
test('comparison combines mechanism, priority and case-insensitive query', () => {
  assert.equal(filterComparisons(outlook.comparisons,'合格产出','主研究','c11')[0].id,'logic');
  assert.deepEqual(filterComparisons(outlook.comparisons,'区域交付','','EDA'),[]);
  assert.equal(filterComparisons(outlook.comparisons).length,7);
});
test('reverse DCF matches perpetuity identity and invalid assumptions never produce zero', () => {
  assert.ok(Math.abs(impliedGrowth(1.03/(.10-.03))-.03)<1e-10);
  assert.ok(impliedGrowth(40)>impliedGrowth(25));
  assert.ok(impliedGrowth(25,.12)>impliedGrowth(25,.10));
  assert.equal(impliedGrowth(25,.03,.03),null); assert.equal(impliedGrowth(0),null);
  assert.equal(impliedGrowth(NaN),null);assert.equal(impliedGrowth(25,.1,.03,0),null);
});

test('revenue column preserves old 12-column semantics and participates in comparison search', () => {
  const old = parseOutlook(readFileSync(new URL('../../docs/archive/research-outlook-2026-11-22.md', import.meta.url), 'utf8'));
  assert.equal(old.comparisons.length, 7);
  for (const row of old.comparisons) {
    const current = outlook.comparisons.find(x => x.id === row.id);
    assert.match(row.revenue, /未知/);
    const { revenue: oldRevenue, ...oldFields } = row;
    const { revenue: newRevenue, ...newFields } = current;
    assert.deepEqual(newFields, oldFields);
    assert.match(newRevenue, /机制推断/);
  }
  assert.deepEqual(filterComparisons(outlook.comparisons, '', '', '端口建设').map(x => x.id), ['optics']);
});
