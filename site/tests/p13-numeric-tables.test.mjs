import test from 'node:test';
import assert from 'node:assert/strict';
import { parseFragment } from 'parse5';
import { renderMarkdown } from '../src/lib/kb.ts';

function cells(markdown) {
  const result = [];
  function walk(node) {
    if (node.tagName === 'td') result.push(node);
    for (const child of node.childNodes ?? []) walk(child);
  }
  walk(parseFragment(renderMarkdown(markdown, 'companies/3661-TW.md')));
  return result;
}

test('现金表完整数值作为不可拆分单元，保留原始符号与精度', () => {
  const values = ['-4,920.970', '−2,502.515', '278,531.630', '0', '53.12%'];
  const table = '| 数值 |\n|---:|\n' + values.map(v => `| ${v} |`).join('\n');
  const rows = cells(table);
  assert.equal(rows.length, values.length);
  rows.forEach((cell, i) => {
    assert.equal(cell.childNodes[0].value, values[i]);
    assert.ok(cell.attrs.some(a => a.name === 'class' && a.value.split(' ').includes('numeric-cell')));
  });
});

test('空项、日期、范围、错误分组与解释文字继续允许换行', () => {
  const values = ['', '—', '2026-06-30', '8%/10%', '1,23.4', '现金 2,502.515', '[来源](https://example.com)'];
  const rows = cells('| 说明 |\n|---|\n' + values.map(v => `| ${v} |`).join('\n'));
  assert.equal(rows.length, values.length);
  for (const cell of rows) assert.ok(!cell.attrs.some(a => a.name === 'class' && a.value.includes('numeric-cell')));
  assert.equal(rows.at(-1).childNodes[0].tagName, 'a');
});
