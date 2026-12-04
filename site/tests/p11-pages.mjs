import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { parse } from 'parse5';
import { targetUiCheck } from '../scripts/target-ui-check.mjs';
import { all, attr } from '../scripts/check-dist.mjs';
const dist = fileURLToPath(new URL('../dist/', import.meta.url));
const page = (route) => parse(readFileSync(join(dist, route, 'index.html'), 'utf8'));

test('P11：三个入口与新增框架页存在，原有编号不因光链重复', () => {
  for (const route of ['atlas', 'targets', 'rotation']) {
    const doc = page(route);
    const nav = all(doc, (n) => attr(n, 'aria-label') === '三个研究模块')[0];
    assert.equal(all(nav, (n) => n.tagName === 'a').length, 3);
    assert.equal(all(nav, (n) => attr(n, 'aria-current') === 'page').length, 1);
  }
  assert.equal(all(page('atlas'), (n) => attr(n, 'data-optics-step') !== undefined).length, 7);
  assert.equal(all(page('rotation'), (n) => attr(n, 'data-scenario') !== undefined).length, 7);
  assert.ok(existsSync(join(dist, 'framework/index.html')));
});

test('P11：实际构建脚本恢复主题、搜索和市场，未知主题安全退回', () => {
  const run = targetUiCheck(page('targets'), dist);
  const defaults = run();
  const optics = run('?theme=optics');
  assert.ok(optics.keys.includes('LITE'));
  assert.ok(!optics.keys.includes('MU'));
  assert.ok(optics.count < defaults.count);
  assert.deepEqual(run('?theme=does-not-exist').keys, defaults.keys);
  assert.deepEqual(run('?theme=optics&search=LITE').keys, ['LITE']);
  assert.equal(run('?theme=optics&market=日本&search=LITE').count, 0);
  assert.equal(run('?theme=optics&stars=true').count, 0, '存储禁用时关注列表为空');
  const anchor = run('?theme=memory&stars=true&view=table', '#LITE');
  assert.ok(anchor.keys.includes('LITE'));
  assert.equal(anchor.scrolled, 'LITE');
  assert.equal(anchor.view, 'view-cards');
});
