import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parseImageBrief } from '../src/lib/image-brief.ts';
import { loadImageBrief } from '../src/lib/load.ts';
const manifest = () => JSON.parse(readFileSync(new URL('../../artifacts/brief-images-v5/source/manifest.json', import.meta.url), 'utf8'));

test('V5图片清单拒绝路径注入、重复、缺字段与不完整手机配对', () => {
  for (const mutate of [d=>d.pages[0].image='../escape.png',d=>d.pages[0].slug='../escape',d=>d.pages.push(d.pages[0]),d=>delete d.pages[0].height,d=>d.pages[0].sha256='unverified',d=>d.pages.splice(1,1),d=>d.counts.boards++,d=>d.pages[1].ids=['C999'],d=>delete d.scanDate,d=>delete d.counts.filed]) {
    const data = manifest(); mutate(data); assert.equal(parseImageBrief(JSON.stringify(data)), null);
  }
  assert.equal(parseImageBrief('invalid'), null);
  assert.equal(parseImageBrief('{}'), null);
});

test('总览与手机完整覆盖84项，与固定版次快照一致', () => {
  const brief = loadImageBrief();
  const source = JSON.parse(readFileSync(new URL('../../artifacts/brief-images-v5/source/deck.json', import.meta.url), 'utf8'));
  assert.equal(brief.pages.length, 66);
  for (const mobile of [false,true]) {
    const ids = brief.pages.filter(p=>p.mobile===mobile).flatMap(p=>p.ids);
    assert.deepEqual(ids,source.cards.map(c=>c.id));
  }
  assert.equal(brief.counts.companyOccurrences,source.cards.reduce((n,c)=>n+c.companies.length,0));
  for (const id of ['C32','C37']) assert.equal(source.cards.find(c=>c.id===id).stageUnconfirmed,true);
  assert.deepEqual(source.cards.find(c=>c.id==='C28').companies.map(c=>c.name), ['VAT Group']);
});

test('V3保留，三个版本不争用阅读页地址', () => {
  const v3=JSON.parse(readFileSync(new URL('../../artifacts/brief-images-v3/source/manifest.json',import.meta.url)));
  const v4=manifest();
  assert.ok(parseImageBrief(JSON.stringify(v3)));
  const archive=loadImageBrief(undefined,4);
  const urls=[...v3.pages,...archive.pages,...v4.pages].map(p=>p.slug);
  assert.equal(new Set(urls).size,urls.length);
});
