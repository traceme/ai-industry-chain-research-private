import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseResearch, themesFor } from '../src/lib/research.ts';
import { targets, targetCard } from '../src/lib/views.ts';
import { targetMatches, DEFAULT_TARGET_FILTERS } from '../src/lib/target-filters.ts';
const kb = loadKnowledgeBase();

test('研究主线完整覆盖登记项且不引用未知编号', () => {
  const covered = kb.research.themes.flatMap((t) => t.ids);
  assert.deepEqual([...new Set(covered)].sort(), kb.entries.map((e) => e.id).sort());
  assert.equal(covered.length, new Set(covered).size, '当前主线每项归属唯一；公司可以跨主线');
  assert.equal(kb.research.themes.length, 7);
  for (const theme of kb.research.themes) {
    assert.ok(theme.question && theme.trigger && theme.refutation);
  }
});

test('光链每步能追溯到已建档卡点，保留 pBN 反证与空芯边界', () => {
  assert.equal(kb.research.optics.length, 7);
  for (const step of kb.research.optics) {
    assert.ok(step.ids.length && step.thesis && step.check);
    for (const id of step.ids) assert.ok(kb.constraints.some((c) => c.id === id), id);
  }
  assert.match(kb.research.optics[0].thesis, /pBN.*否定/);
  assert.match(kb.research.optics.at(-1).thesis, /传统.*空芯.*分开/);
  assert.equal(kb.research.horizons.length, 3);
});

test('缺失或格式不完整的框架不虚构主线和关联', () => {
  assert.deepEqual(parseResearch(), { themes: [], optics: [], horizons: [] });
  assert.deepEqual(parseResearch('## 研究主线\n| 标识 | 名称 |\n|---|---|\n| invalid | incomplete |').themes, []);
  assert.deepEqual(themesFor(['C999'], kb.research.themes), []);
  assert.deepEqual(themesFor([], kb.research.themes), []);
});

test('公司主题来自所有关联卡点，主题与市场及搜索按 AND 匹配', () => {
  const nvidia = targets(kb).map((t) => targetCard(t, kb)).find((t) => t.key === 'NVDA');
  const themes = themesFor(nvidia.constraints.map((c) => c.id), kb.research.themes);
  assert.ok(themes.includes('compute') && themes.includes('optics'));
  const row = { ...nvidia.filter, themes };
  assert.ok(targetMatches(row, { ...DEFAULT_TARGET_FILTERS, theme: 'optics' }));
  assert.equal(targetMatches(row, { ...DEFAULT_TARGET_FILTERS, theme: 'optics', market: '日本' }), false);
  assert.equal(targetMatches(row, { ...DEFAULT_TARGET_FILTERS, theme: 'optics', search: 'does-not-exist' }), false);
  assert.equal(targetMatches(nvidia.filter, { ...DEFAULT_TARGET_FILTERS, theme: 'optics' }), false);
  assert.ok(targetMatches(nvidia.filter, DEFAULT_TARGET_FILTERS));
});


test('子环节示例严格绑定具名美股业务，不从整份 C31 档案泛化', () => {
  const companies = targets(kb).map((t) => targetCard(t, kb));
  assert.deepEqual(kb.research.optics[0].tickers, []);
  assert.deepEqual(kb.research.optics.find((s) => s.id === 'substrate').tickers, ['AXTI']);
  for (const step of kb.research.optics) for (const ticker of step.tickers) {
    const card = companies.find((c) => c.key === ticker);
    assert.ok(card && !card.registerOnly, ticker);
    assert.ok(card.constraints.some((c) => step.ids.includes(c.id)), ticker);
    assert.ok(card.tickers.some((t) => t.ticker === ticker && t.market === '美国' && t.vehicle !== 'OTC'), ticker);
  }
});
