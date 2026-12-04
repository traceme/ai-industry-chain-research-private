import test from 'node:test';
import assert from 'node:assert/strict';
import { parseCurrentStatus, parseKnowledgeBase, namedSection } from '../src/lib/kb.ts';
import { readSnapshot } from '../src/lib/load.ts';
import { indicatorSummary } from '../src/lib/views.ts';

test('当前指标统计包含无面板与未知状态，不沿用历史复盘读数', () => {
  const snapshot = { 'reviews/2026-10-16.md': '# 复盘\n## 研究质量指标\n| 指标 | 本期 | 上期 | 备注 |\n|---|---|---|---|\n| 全库指标读数状态 | 有99 | 未统计 | 历史 |',
    'signals/_scan-list.md': '| ID | 卡点 | 指标 | 来源 | 频率 | 规则 | 读数 | 日期 | 面板 | 状态 |\n|---|---|---|---|---|---|---|---|---|---|\n| C01-1 | C01 | 交期 | | 周 | | 4 | 2026-10-18 | 未知面板 | 有读数 |\n| C01-2 | C01 | 价格 | | 周 | | | | | 部分读数 |\n| C01-3 | C01 | 量 | | 周 | | | | | 新状态 |\n| C01-4 | C01 | 验收 | | 周 | | | | | 本周未取 |' };
  const kb = parseKnowledgeBase(snapshot);
  const summary = indicatorSummary(kb);
  assert.equal(summary.total, 4);
  assert.deepEqual(summary.statuses.map((item) => item.count), [1, 1, 1, 0, 0, 1]);
  assert.equal(kb.quality[0].current, '有99');
  assert.equal(indicatorSummary(parseKnowledgeBase({})).total, 0);
});

test('当前状态：缺少正文或分节时显示未知，不推断没有变化', () => {
  const empty = parseCurrentStatus();
  assert.equal(empty.updated, '未填');
  assert.equal(empty.groups.length, 3);
  for (const group of empty.groups) assert.match(group.html, /尚未核验/);
  const partial = parseCurrentStatus('# 状态\n更新：2026-10-18\n## 本周变化\n新证据\n## 附录\n更新：2030-01-01');
  assert.equal(partial.updated, '2026-10-18');
  assert.match(partial.groups[0].html, /新证据/);
  assert.match(partial.groups[1].html, /尚未核验/);
  assert.doesNotMatch(partial.groups[2].html, /2030/);
});

test('当前状态：围栏中的标题不是分节，来源链接使用信号文件位置', () => {
  const data = parseCurrentStatus('# 状态\n更新：2026-10-18\n```md\n## 本周未变\n误导文字\n```\n## 本周变化\n[证据](../reviews/example.md)\n');
  assert.match(data.groups[0].html, /href="\/reviews\/example\/"/);
  assert.doesNotMatch(data.groups[1].html, /误导文字/);
});

test('真实库：共用状态来源、九卡六字段及22家公司清单覆盖一致', () => {
  const files = readSnapshot();
  const kb = parseKnowledgeBase(files);
  assert.deepEqual(kb.currentStatus, parseCurrentStatus(files['signals/_weekly-status.md']));
  const text = files['signals/_focus-cards.md'];
  const headings = [...text.matchAll(/^## (C\d{2}) (.+)$/gm)];
  assert.deepEqual(headings.map((h) => h[1]).sort(), kb.watchlist.map((w) => w.id).sort());
  for (const heading of headings) {
    const body = namedSection(text, `${heading[1]} ${heading[2]}`);
    for (const field of ['核心判断', '指标定义', '最后有效读数', '缺失证据', '下次来源', '什么情况推翻论点']) {
      assert.match(body, new RegExp(`\\*\\*${field}\\*\\*`), `${heading[1]} ${field}`);
    }
    assert.match(body, /https:\/\//);
  }
  const companyTable = namedSection(files['signals/_valuation-readiness.md'], '家公司逐项清单');
  assert.ok(companyTable);
  const slugs = [...companyTable.matchAll(/\]\(\.\.\/companies\/([^/]+)\.md\)/g)].map((m) => m[1]);
  assert.deepEqual(slugs.sort(), kb.companies.map((c) => c.slug).sort());
  assert.equal(new Set(slugs).size, slugs.length);
  assert.match(files['signals/_valuation-readiness.md'], /完整现金流—估值闭环仍未完成/);
});
