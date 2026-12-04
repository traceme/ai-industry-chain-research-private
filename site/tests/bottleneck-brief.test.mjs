import test from 'node:test';
import assert from 'node:assert/strict';
import { parseDocument } from '../src/lib/kb.ts';
import { loadBottleneckBrief } from '../src/lib/load.ts';
import { bottleneckBrief } from '../src/lib/bottleneck-brief.ts';
test('2027摘要保留日期、证据链接和反证，独立于原卡点阶段', () => {
  const deck = bottleneckBrief(loadBottleneckBrief());
  assert.equal(deck.length, 8); assert.equal(deck[0].id, 'verdict-2027');
  assert.ok(deck.every(s => s.date === '2026-11-02' && !/<h2\b/.test(s.html)));
  assert.ok(deck.some(s => /Low-NA EUV/.test(s.html))); assert.ok(deck.some(s => /112.5/.test(s.html)));
  assert.ok(deck.every(s => !Object.hasOwn(s, 'stage')));
});
test('有效内容可增减页，不把八页硬编码到渲染模型', () => {
  const d=parseDocument('# 示例\n\n## topic-2027｜主题\n\n【假设】文字\n', 'docs/2026-11-03-example.md');
  assert.equal(bottleneckBrief(d).length,1); assert.match(bottleneckBrief(d)[0].html,/【假设】文字/);
});
test('缺日期、空文、重复或无效标识明确失败', () => {
  assert.throws(()=>bottleneckBrief({date:null,sections:[]}),/日期或章节/);
  assert.throws(()=>bottleneckBrief({date:'2026-11-02',sections:[]}),/日期或章节/);
  const d=parseDocument('# 示例\n\n## repeat｜一\n\nA\n\n## repeat｜二\n\nB\n','docs/2026-11-02-example.md');
  assert.throws(()=>bottleneckBrief(d),/重复/);
  assert.throws(()=>bottleneckBrief({date:'2026-11-02',sections:[{title:'没有标识',html:'x'}]}),/无效/);
});
