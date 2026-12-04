import test from 'node:test';
import assert from 'node:assert/strict';
import { parse } from 'parse5';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseKnowledgeBase, renderMarkdown, sourceLink } from '../src/lib/kb.ts';
import { industryDistribution } from '../src/lib/industry-brief.ts';

const all = (n, tag) => [...(n.tagName === tag ? [n] : []), ...(n.childNodes ?? []).flatMap(c => all(c, tag))];
const attr = (n, key) => n.attrs?.find(a => a.name === key)?.value;
const text = n => n.value ?? (n.childNodes ?? []).map(text).join('');

test('P15：实际分布覆盖17层84唯一项与60档案，主线没有遗漏', () => {
  const kb = loadKnowledgeBase();
  const d = industryDistribution(kb);
  assert.equal(d.layers.length, 17);
  assert.equal(d.entries.length, 84);
  assert.equal(new Set(d.entries.map(e => e.id)).size, 84);
  assert.equal(d.filed, 60);
  assert.deepEqual(d.withoutLayer, []);
  assert.deepEqual(d.withoutTheme, []);
  assert.equal(d.groups.flatMap(g => g.layers).length, 17);
  assert.ok(kb.brief.sections.every(s => !s.html.includes('**')), '正文强调应正确解析，不能泄露Markdown标记');
});

test('P15：空库只保留结构索引，不伪造文件、条目或来源', () => {
  const d = industryDistribution(parseKnowledgeBase({}));
  assert.deepEqual(d.entries, []);
  assert.equal(d.filed, 0);
  assert.equal(d.themes.length, 0);
  for (const layer of d.layers) {
    assert.equal(layer.href, null);
    assert.equal(layer.filed, 0);
    assert.equal(layer.entries.length, 0);
  }
});

test('P15：缺字段、不认识的层与无档案候选均显式保留', () => {
  const kb = parseKnowledgeBase({});
  kb.entries = [{id:'C99', name:'候选', segmentId:'99', stage:'S2', dossier:null}];
  const d = industryDistribution(kb);
  assert.deepEqual(d.withoutLayer, ['C99']);
  assert.deepEqual(d.withoutTheme, ['C99']);
  assert.equal(d.entries[0].mechanism, '未填');
  assert.equal(d.entries[0].supplyLabel, '未填');
  assert.equal(d.entries[0].href, '/ledger/');
  assert.equal(d.entries[0].evidenceScope, '登记假设，未核验');
});

test('P15：档案缺标签回退登记值，主题重复ID不重复计数', () => {
  const kb = parseKnowledgeBase({});
  kb.entries = [{id:'C99', name:'测试', segmentId:'01', attribute:'新路线观察', supply:'未证实', dossier:{attribute:'未填'}}];
  kb.research.themes = [{id:'test', title:'测试', ids:['C99','C99']}];
  const d = industryDistribution(kb);
  assert.equal(d.entries[0].mechanism, '新路线观察');
  assert.equal(d.entries[0].supplyLabel, '未证实');
  assert.equal(d.entries[0].href, '/c/C99/');
  assert.equal(d.themes[0].entries.length, 1);
  assert.match(d.entries[0].evidenceScope, /证据以原文日期与范围为准/);
});

test('P15：汇报多张表格重置字段标签，保留转义与来源链接', () => {
  const md = '| 字段 "一" | 证据 |\n|---|---|\n| A | [原件](https://example.com/) |\n\n| 日期 |\n|---|\n| 2026-10-19 |';
  const tables = all(parse(renderMarkdown(md, 'docs/BRIEF.md')), 'table');
  for (const t of tables) {
    const headers = all(t, 'th').map(text);
    assert.deepEqual(all(t, 'td').map(c => attr(c, 'data-label')), headers);
  }
  assert.equal(attr(all(tables[0], 'a')[0], 'href'), 'https://example.com/');
  assert.equal(renderMarkdown(md, 'companies/example.md').includes('data-label'), false);
  assert.equal(sourceLink('../docs/BRIEF.md#主要来源与口径', 'signals/_weekly-status.md'), '/brief/#主要来源与口径');
});
