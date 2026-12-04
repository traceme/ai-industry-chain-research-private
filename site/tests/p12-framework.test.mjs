import test from 'node:test';
import assert from 'node:assert/strict';
import { parse } from 'parse5';
import { renderMarkdown } from '../src/lib/kb.ts';
import { loadKnowledgeBase } from '../src/lib/load.ts';
const all = (node, tag) => [...(node.tagName === tag ? [node] : []), ...(node.childNodes ?? []).flatMap(n => all(n, tag))];
const attr = (node, key) => node.attrs?.find(a => a.name === key)?.value;
const text = node => node.value ?? (node.childNodes ?? []).map(text).join('');

test('框架表格为每个单元格保留对应字段名，多表之间重新映射', () => {
  const tables = all(parse(loadKnowledgeBase().researchHtml), 'table');
  assert.equal(tables.length, 3);
  assert.deepEqual(tables.map(t => all(t, 'th').length), [7, 6, 3]);
  for (const table of tables) {
    const headings = all(table, 'th').map(text);
    for (const row of all(table, 'tbody').flatMap(n => all(n, 'tr'))) {
      assert.deepEqual(all(row, 'td').map(c => attr(c, 'data-label')), headings);
    }
    assert.ok(all(table, 'th').every(c => attr(c, 'scope') === 'col'));
  }
});

test('框架列标签正确转义并保留链接，其他文档不改变表格属性', () => {
  const input = '| 字段 "名称" | 来源 |\n|---|---|\n| A | [证据](https://example.com/) |';
  const page = parse(renderMarkdown(input, 'docs/RESEARCH-FRAMEWORK.md'));
  assert.equal(attr(all(page, 'td')[0], 'data-label'), '字段 "名称"');
  assert.equal(attr(all(page, 'a')[0], 'href'), 'https://example.com/');
  assert.equal(all(page, 'td')[1].childNodes.some(n => n.tagName === 'a'), true);
  assert.equal(renderMarkdown(input, 'constraints/example.md').includes('data-label='), false);
});
