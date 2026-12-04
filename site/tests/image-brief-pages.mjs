import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { parse } from 'parse5';
import { all, attr } from '../scripts/check-dist.mjs';
import { loadImageBrief } from '../src/lib/load.ts';
const brief = loadImageBrief();
const file = path => new URL(`../dist/${path}`,import.meta.url);
const hash = path => createHash('sha256').update(readFileSync(path)).digest('hex');

test('图片目录和66个阅读页均含正确图片、尺寸、下载与配对入口', () => {
  const gallery = parse(readFileSync(file('brief/images/index.html'),'utf8'));
  assert.equal(all(gallery,n=>attr(n,'data-image-card')!==undefined).length,66);
  for (const page of brief.pages) {
    const doc = parse(readFileSync(file(`brief/images/${page.slug}/index.html`),'utf8'));
    const image = all(doc,n=>n.tagName==='img')[0];
    assert.equal(attr(image,'src'),`/brief-assets/v5/${page.image}`);
    assert.equal(Number(attr(image,'width')),page.width);
    assert.equal(Number(attr(image,'height')),page.height);
    assert.ok(all(doc,n=>n.tagName==='a' && attr(n,'download')!==undefined).length);
    assert.equal(hash(file(`brief-assets/v5/${page.image}`)),page.sha256);
    for (const link of all(doc,n=>n.tagName==='a')) {
      const href=attr(link,'href');
      if (href?.startsWith('/brief/images/') && !href.includes('?')) assert.ok(existsSync(file(href.slice(1)+'index.html')),href);
    }
  }
});

test('两份ZIP与核验包逐字节一致，资料目录及汇报页提供新版入口', () => {
  const packages=JSON.parse(readFileSync(new URL('../../artifacts/brief-images-v5/source/package-checks.json',import.meta.url),'utf8'));
  for(const p of packages) assert.equal(hash(file('downloads/'+p.path)),p.sha256);
  for(const route of ['evidence/index.html','brief/index.html']) {
    const doc=parse(readFileSync(file(route),'utf8'));
    assert.ok(all(doc,n=>attr(n,'href')==='/brief/images/').length);
  }
});

test('V3/V4归档目录、原阅读页与图片保留', () => {
 for (const version of [3, 4]) {
  const old=loadImageBrief(undefined,version);
  assert.ok(existsSync(file(`brief/images/v${version}/index.html`)));
  for (const p of old.pages) {
   const doc=parse(readFileSync(file(`brief/images/${p.slug}/index.html`),'utf8'));
   assert.equal(hash(file(`brief-assets/v${version}/${p.image}`)),p.sha256);
   assert.ok(all(doc,n=>n.tagName==='a' && attr(n,'href')===`/brief/images/v${version}/?view=${p.mobile ? 'mobile' : 'boards'}`).length);
  }
 }
});
