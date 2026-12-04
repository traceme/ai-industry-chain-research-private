import test from 'node:test';
import assert from 'node:assert/strict';
import { scanWords } from '../scripts/check-dist.mjs';
import { renderUiHtml } from '../src/lib/presentation.mjs';
import { respond } from '../scripts/serve.mjs';

test('P5：只有五类全文正文豁免；列表、侧栏、属性与跨标签禁词仍失败', () => {
  const source = '<article data-research-body>买入、拿租者、概率</article><aside title="持仓">观察窗</aside><p>已<span>完成</span></p>';
  for (const prefix of ['reviews', 'signals', 'c', 'map', 'companies']) {
    assert.deepEqual(scanWords(source, `/${prefix}/example/`), { forbidden: ['持仓', '已完成'], internal: ['观察窗'] });
    assert.ok(scanWords(source, `/${prefix}/`).forbidden.includes('买入'));
  }
  assert.ok(scanWords(source, '/targets/').forbidden.includes('概率'));
  assert.deepEqual(scanWords('<p>情景不写概率</p>', '/'), { forbidden: ['概率'], internal: [] });
});
test('P5：展示改词保留数字、限定词、链接与全文，扫描器能独立捕获遗漏', () => {
  const source = '<article data-research-body>【推断】收益率 12%，未核实</article><p title="拿租者">观察窗 2027Q1，未知</p><a href="#观察窗">原文</a>';
  const document = renderUiHtml(source, '/c/C01/');
  assert.match(document, /【推断】收益率 12%，未核实/);
  assert.match(document, /title="相关公司"/);
  assert.match(document, /预计时间窗 2027Q1，未知/);
  assert.match(document, /href="#观察窗"/);
  assert.deepEqual(scanWords(document, '/c/C01/'), { forbidden: [], internal: [] });
  assert.match(renderUiHtml(source, '/'), /回报率 12%，未核实/);
});
test('P5：静态托管真实 301、参数保留、文件 HEAD 与非法路径', async () => {
  async function request(url, method = 'GET') {
    const result = {};
    await respond({ url, method }, { writeHead(status, headers) { result.status = status; result.headers = headers; }, end() {} }, new URL('../src/', import.meta.url).pathname);
    return result;
  }
  assert.deepEqual(await request('/purity/?segment=05'), { status: 301, headers: { Location: '/targets/?view=market&segment=05' } });
  assert.deepEqual(await request('/migration/'), { status: 301, headers: { Location: '/rotation/' } });
  assert.equal((await request('/lib/views.ts', 'HEAD')).status, 200);
  assert.equal((await request('/%ZZ')).status, 400);
  assert.equal((await request('/%2e%2e%2fpackage.json')).status, 404);
  assert.equal((await request('/missing', 'HEAD')).status, 404);
  assert.equal((await request('/', 'POST')).status, 405);
});
