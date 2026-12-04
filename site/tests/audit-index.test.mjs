import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseKnowledgeBase, sourceLink, renderMarkdown } from '../src/lib/kb.ts';
import { progressStats } from '../src/lib/views.ts';

const index = (source, execution = '—') => `| 卡点 | 整档审核文件 | 原审日期 | 适用范围 | 执行摘要文件 | 关联状态 |
|---|---|---|---|---|---|
| C65 | ${source} | 2026-10-09 | A升级审核，仅代表当时版本 | ${execution} | 已关联原审 |`;
const dossier = { 'constraints/C65-test.md': '# C65 测试\n\n| 字段 | 内容 |\n|---|---|\n| 阶段 | S1 |' };

test('审核索引：专项命名的原始整档审核保留原日期、原文和范围', () => {
  const kb = parseKnowledgeBase({ ...dossier,
    'tasks/review-index.md': index('tasks/results/p4-A-C65.review.md'),
    'tasks/results/p4-A-C65.review.md': '# C65 A升级审核（2026-10-09）\n\n结论：通过。\n\n仅覆盖A升级硬性项。',
  });
  const c = kb.constraints[0];
  assert.equal(c.audit.status, '已关联原审');
  assert.equal(c.audit.sources[0].date, '2026-10-09');
  assert.match(c.audit.scope, /仅代表当时版本/);
  assert.match(c.review.html, /仅覆盖A升级硬性项/);
});

test('审核索引：执行completed和摘要中的通过字样均不授予整档通过', () => {
  const kb = parseKnowledgeBase({ ...dossier,
    'tasks/review-index.md': index('—', 'tasks/results/B-batch-5.md'),
    'tasks/results/B-batch-5.md': '# status=completed\n\nC65 已产出。\n\n结论：通过烟测。',
  });
  const c = kb.constraints[0];
  assert.equal(c.review, null);
  assert.equal(c.audit.status, '待补原审');
  assert.equal(c.audit.sources[0].kind, '执行摘要');
});

test('审核索引：缺文件、越界路径和其他卡点审核不能生成原审', () => {
  for (const source of ['tasks/results/missing.review.md', '../C65.review.md', 'tasks/results/C49.review.md']) {
    const kb = parseKnowledgeBase({ ...dossier,
      'tasks/review-index.md': index(source),
      'tasks/results/C49.review.md': '# C49 审核\n\n结论：通过。',
      '../C65.review.md': '# C65\n\n结论：通过。',
    });
    assert.equal(kb.constraints[0].review, null);
    assert.equal(kb.constraints[0].audit.status, '待补原审');
  }
});

test('审核索引：缺索引时继续读取既有按编号命名的审核，缺记录保持未知', () => {
  const kb = parseKnowledgeBase({ ...dossier, 'tasks/results/C65.review.md': '# C65\n\n结论：退回。' });
  assert.equal(kb.constraints[0].review.verdict, '退回。');
  assert.equal(kb.constraints[0].audit.sources[0].path, 'tasks/results/C65.review.md');
  assert.equal(parseKnowledgeBase(dossier).constraints[0].review, null);
});

test('审核日期：正文资料日期不冒充原审日期，生成索引不默认授予B档通过', async () => {
  const kb = parseKnowledgeBase({ ...dossier,
    'tasks/results/C65.review.md': '# C65 审核\n\n结论：通过。\n资料来源2026-07-31。',
  });
  assert.equal(kb.constraints[0].audit.sources[0].date, '原文未标审核日期');
  const { readFileSync } = await import('node:fs');
  const generated = readFileSync(new URL('../../constraints/_status.md', import.meta.url), 'utf8');
  const rows = generated.split('\n').filter(line => /^\| C\d+ \|/.test(line));
  assert.equal(rows.filter(line => line.includes('待补原审')).length, 26);
  assert.equal(rows.filter(line => line.includes('原审：[')).length, 34);
  assert.doesNotMatch(generated, /简档，硬性项通过/);
  const localEvidence = '../tasks/results/weekly-2026-10-21-row-review.json';
  assert.equal(sourceLink(localEvidence, 'signals/2026-10-21-scan-a.md'), null);
  const html = renderMarkdown(`[逐行证据](${localEvidence})`, 'signals/2026-10-21-scan-a.md');
  assert.doesNotMatch(html, /href=/);
  assert.match(html, /知识库原文：.*row-review\.json/);
  assert.equal(sourceLink('https://example.com/evidence.json'), 'https://example.com/evidence.json');
});

test('真实审核索引：60档显式处置，34份原审与26份待补分别统计', () => {
  const kb = loadKnowledgeBase();
  assert.equal(kb.constraints.length, 60);
  assert.equal(kb.constraints.filter(c => c.audit.status === '已关联原审').length, 34);
  assert.equal(kb.constraints.filter(c => c.audit.status === '待补原审').length, 26);
  assert.equal(progressStats(kb).reduce((n, s) => n + s.reviewed, 0), 34);
  for (const id of ['C65', 'C29', 'C53', 'C83']) {
    const c = kb.constraints.find(c => c.id === id);
    assert.match(c.review.verdict, /^通过/);
    assert.ok(c.audit.sources.some(s => s.kind === '原始审核'));
  }
  const c07 = kb.constraints.find(c => c.id === 'C07');
  assert.equal(c07.review, null);
  assert.ok(c07.audit.sources.some(s => s.path === 'tasks/results/B-batch-1.md'));
});

test('当前补审：哈希匹配、后续变更、错误对象与重复索引不授予历史通过', async () => {
  const { createHash } = await import('node:crypto');
  const body = dossier['constraints/C65-test.md'];
  const digest = createHash('sha256').update(body).digest('hex');
  const row = `| C65 | tasks/results/current-C65.review.md | 2026-10-23 | ${digest} | 文本与证据范围 | 有保留 |`;
  const currentIndex = `\n\n| 对象 | 当前审核文件 | 审核日期 | 档案SHA256 | 本轮范围 | 本轮结论 |\n|---|---|---|---|---|---|\n${row}`;
  const snapshot = { ...dossier, 'tasks/review-index.md': index('—') + currentIndex,
    'tasks/results/current-C65.review.md': `# C65 补审\n\n结论：有保留\n\n版本 ${digest}` };
  const current = parseKnowledgeBase(snapshot).constraints[0];
  assert.equal(current.review, null);
  assert.equal(current.audit.status, '待补原审');
  assert.equal(current.audit.current.matches, true);
  assert.equal(current.audit.sources[0].kind, '当前版本补审');
  const stale = parseKnowledgeBase({ ...snapshot, 'constraints/C65-test.md': body + '\n变更' }).constraints[0];
  assert.equal(stale.audit.current.matches, false);
  assert.equal(stale.audit.sources[0].kind, '旧版本补审');
  assert.equal(parseKnowledgeBase({ ...snapshot, 'tasks/results/current-C65.review.md': `# C49\n结论：通过\n${digest}` }).constraints[0].audit.current, undefined);
  assert.equal(parseKnowledgeBase({ ...snapshot, 'tasks/review-index.md': snapshot['tasks/review-index.md'] + '\n' + row }).constraints[0].audit.current, undefined);
  assert.equal(parseKnowledgeBase({ ...snapshot, 'tasks/results/current-C65.review.md': '# C65\n结论：通过' }).constraints[0].audit.current, undefined);
});

test('当前补审采用6份整改v2及2份阶段v3，26份仍有保留且不授予历史通过', () => {
  const kb = loadKnowledgeBase();
  const current = kb.constraints.filter(c => c.audit.current?.matches);
  assert.equal(current.length, 26);
  assert.equal(current.filter(c => c.audit.current.verdict.startsWith('退回')).length, 0);
  assert.equal(current.filter(c => c.audit.current.verdict.startsWith('有保留')).length, 26);
  const revised = current.filter(c => c.audit.current.date === '2026-10-24');
  assert.deepEqual(revised.map(c => c.id), ['C07', 'C28', 'C32', 'C37', 'C44', 'C46', 'C58', 'C61']);
  for (const c of revised) {
    const stageReview = ['C32', 'C37'].includes(c.id);
    const path = stageReview
      ? `tasks/results/current-2026-10-24-stage-${c.id}.review.md`
      : `tasks/results/current-2026-10-24-${c.id}.review.md`;
    const source = c.audit.sources.find(s => s.kind === '当前版本补审');
    assert.equal(source.path, path);
    if (stageReview) {
      assert.match(c.audit.current.verdict, /阶段证据复审已执行；历史阶段未确认/);
      assert.match(source.html, /既有文字整改结论沿用/);
      assert.match(source.html, /不改变S标签/);
    } else {
      assert.match(c.audit.current.verdict, /整改项已通过/);
    }
  }
  assert.equal(current.filter(c => c.audit.current.date === '2026-10-23').length, 18);
  assert.equal(current.filter(c => c.audit.current.verdict.startsWith('通过')).length, 0);
  assert.equal(current.filter(c => c.review).length, 0);
});
