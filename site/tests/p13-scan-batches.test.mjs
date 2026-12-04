import test from 'node:test';
import assert from 'node:assert/strict';
import { parseKnowledgeBase } from '../src/lib/kb.ts';
import { panelCards } from '../src/lib/views.ts';

test('P13：最新同日分批扫描合并面板和复核事项，保留互相矛盾的证据', () => {
  const data = parseKnowledgeBase({
    'signals/2026-10-15-scan-a.md': '# 扫描 A\n## 本周面板\n### 合格产能\nA：认证仍未通过\n### 新增订单质量\n同一份合并结论\n## 阶段变动候选\nC11 待核\n## 立即复核\nC02 订单延期\n',
    'signals/2026-10-15-scan-b.md': '# 扫描 B\n## 本周面板\n### 合格产能\nB：客户称已通过\n### 新增订单质量\n同一份合并结论\n## 阶段变动候选\nC49 待核\n## 立即复核\nC52 合同变更\n',
    'signals/2026-10-09-scan-a.md': '# 旧扫描\n## 本周面板\n### 合格产能\n旧期结论\n',
    'signals/2026-10-16-observation.md': '# 较新单项观察\n## 本周面板\n### 合格产能\n单项观察不是扫描\n',
  });
  assert.equal(data.latestScan.slug, '2026-10-15-scan-b');
  const cards = panelCards(data);
  assert.equal(cards.find((c) => c.category === '合格产能').text, 'A：认证仍未通过\nB：客户称已通过');
  assert.deepEqual(data.latestScans.map((s) => s.slug), ['2026-10-15-scan-a', '2026-10-15-scan-b']);
  assert.equal(cards.find((c) => c.category === '新增订单质量').text, '同一份合并结论');
  assert.match(data.stageCandidates, /C11 待核/);
  assert.match(data.stageCandidates, /C49 待核/);
  assert.match(data.immediateReview, /C02 订单延期/);
  assert.match(data.immediateReview, /C52 合同变更/);
});

test('P13：同日批次不受历史变化流四份上限截断，缺面板不回填旧周', () => {
  const files = Object.fromEntries(['a', 'b', 'c', 'd', 'e'].map((suffix) => [
    `signals/2026-10-15-scan-${suffix}.md`, `# 扫描 ${suffix}\n## 本周面板\n### 合格产能\n证据${suffix}\n`,
  ]));
  assert.equal(parseKnowledgeBase(files).latestScans.length, 5);
  assert.match(panelCards(parseKnowledgeBase(files)).find((c) => c.category === '合格产能').text, /证据a/);
  const missing = parseKnowledgeBase({ ...files, 'signals/2026-10-16-scan-a.md': '# 最新扫描\n尚未提供面板' });
  assert.deepEqual(missing.panel, []);
  assert.equal(panelCards(missing).every((c) => c.text === '未知'), true);
  assert.deepEqual(parseKnowledgeBase({}).latestScans, []);
});
