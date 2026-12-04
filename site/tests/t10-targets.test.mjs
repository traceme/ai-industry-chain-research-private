import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { targets, targetCard } from '../src/lib/views.ts';
import { targetMatches, DEFAULT_TARGET_FILTERS } from '../src/lib/target-filters.ts';
const kb = loadKnowledgeBase();
const cards = targets(kb).map((t) => targetCard(t, kb));

test('P2：筛选 AND、姓名/代码搜索和缺字段退回', () => {
  assert.ok(cards.filter((c) => targetMatches(c.filter, DEFAULT_TARGET_FILTERS)).length >= 90);
  const tsm = cards.find((c) => c.key === 'TSM');
  assert.ok(tsm);
  assert.equal(tsm.admission, '已确认');
  assert.equal(targetMatches(tsm.filter, { ...DEFAULT_TARGET_FILTERS, search: '2330' }), true);
  assert.equal(targetMatches(tsm.filter, { ...DEFAULT_TARGET_FILTERS, search: 'TSM', company: true, market: '日本' }), false);
  assert.equal(targetMatches(tsm.filter, { ...DEFAULT_TARGET_FILTERS, search: 'C11' }), false);
  assert.ok(tsm.records.some((r) => r.label === '准入变更'));
  assert.ok(tsm.records.some((r) => r.label === '阶段变更'));
  assert.ok(tsm.records.some((r) => r.text.includes('watchlist')));
  const bare = { ...tsm, companySlug: null, constraints: [] };
  const view = targetCard(bare, { ...kb, entries: [], watchlist: [] });
  assert.deepEqual(view.records, []);
  assert.equal(view.filter.stage, '待定');
  assert.equal(view.filter.company, false);
});

test('P2：同代码双市场、注册普通股与 OTC 不混淆', () => {
  const asml = cards.find((c) => c.key === 'ASML');
  assert.equal(asml.tickers.filter((t) => t.ticker === 'ASML').length, 2);
  assert.equal(asml.tickers[0].market, '美国');
  assert.equal(asml.tickers[0].vehicle, '本地普通股');
  const besi = cards.find((c) => c.tickers.some((t) => t.ticker === 'BESIY'));
  assert.equal(besi.admission, '待确认');
  assert.equal(besi.companySlug, 'BESI-AS');
});
