import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { parse } from 'parse5';
import { all, attr, text } from '../scripts/check-dist.mjs';
import { loadOutlook } from '../src/lib/load-outlook.ts';
const page=route=>parse(readFileSync(new URL(`../dist/${route}index.html`,import.meta.url),'utf8'));
const outlook=loadOutlook();
test('four decision routes and three six-step studies are connected to actual evidence',()=>{
  for(const route of ['', 'compare/','changes/','evidence/']){
    const doc=page(route);const nav=all(doc,n=>attr(n,'aria-label')==='四个研究入口')[0];
    assert.equal(all(nav,n=>n.tagName==='a').length,4);
    assert.equal(all(nav,n=>attr(n,'aria-current')==='page').length,1);
    assert.equal(all(doc,n=>n.tagName==='h1').length,1);
  }
  for (const route of ['', 'compare/', 'changes/', 'evidence/', ...outlook.cases.map(c => `research/${c.id}/`)]) {
    for (const anchor of all(page(route), n => n.tagName === 'a')) {
      const href = attr(anchor, 'href') ?? '';
      if (!href.startsWith('/') && !href.startsWith('#')) continue;
      const url = new URL(href, `http://localhost/${route}`);
      const target = page(url.pathname.slice(1));
      if (url.hash) assert.ok(all(target, n => attr(n, 'id') === decodeURIComponent(url.hash.slice(1))).length, `${route} → ${href}`);
    }
  }
  assert.equal(all(page(''),n=>attr(n,'data-judgment')!==undefined).length,3);
  for(const sample of outlook.cases){
    const doc=page(`research/${sample.id}/`);
    const nav=all(doc,n=>attr(n,'aria-label')==='贯通研究六环节')[0];
    assert.equal(all(nav,n=>n.tagName==='a').length,6);
    for(const a of all(nav,n=>n.tagName==='a')) assert.equal(all(doc,n=>attr(n,'id')===attr(a,'href').slice(1)).length,1);
    assert.match(text(doc),/当前|本轮/);
    assert.equal(all(doc,n=>n.tagName==='h1').length,1);
    assert.ok(existsSync(new URL(`../dist/reviews/${sample.slug}/index.html`,import.meta.url)));
  }
});
test('comparison works without script; unknowns and period boundaries remain visible',()=>{
  const doc=page('compare/');const cards=all(doc,n=>attr(n,'data-comparison')!==undefined);
  assert.equal(cards.length,7);assert.ok(cards.every(n=>attr(n,'hidden')===undefined));
  const json=all(doc,n=>attr(n,'id')==='comparison-data')[0];
  assert.equal(JSON.parse(json.childNodes.map(n=>n.value??'').join('')).length,7);
  assert.match(text(page('evidence/')),/未配对/);assert.match(text(page('changes/')),/事件期 2026-10/);
  assert.equal(all(page('research/delivery/'),n=>attr(n,'data-expectation-lab')!==undefined).length,0);
  assert.match(text(page('research/delivery/')),/2026-12-31 23:59:59 America\/Chicago/);
});

test('revenue mechanisms reach seven comparisons, eleven valuation rows, all cards and three cases', async () => {
  const { loadRevenueMechanisms } = await import('../src/lib/load-outlook.ts');
  const { revenueFor, UNKNOWN_REVENUE } = await import('../src/lib/revenue.ts');
  const revenue = loadRevenueMechanisms();
  const us = page('compare/us/');
  const cards = all(us, n => attr(n, 'data-us-company') !== undefined);
  assert.equal(cards.length, 152);
  let unknown = 0;
  for (const card of cards) {
    const ticker = attr(card, 'id').replace('company-', '');
    const field = all(card, n => attr(n, 'data-revenue-mechanism') !== undefined);
    assert.equal(field.length, 1);
    assert.equal(text(field[0]).trim(), revenueFor(revenue.companies, ticker).mechanism);
    if (text(field[0]).trim() === UNKNOWN_REVENUE) unknown++;
  }
  assert.equal(unknown, 135);
  const values = JSON.parse(readFileSync(new URL('../../sources/archive/2026-11-22-us-review/valuation-calculations.json', import.meta.url), 'utf8'));
  const cells = all(us, n => attr(n, 'data-revenue-cell') !== undefined);
  assert.equal(cells.length, values.companies.length);
  cells.forEach((cell, i) => assert.equal(text(cell).trim(), revenueFor(revenue.companies, values.companies[i].ticker).mechanism));
  for (const row of outlook.comparisons) {
    const card = all(page('compare/'), n => attr(n, 'data-comparison') === row.id)[0];
    assert.ok(text(card).includes(row.revenue));
  }
  for (const row of outlook.cases) {
    const field = all(page(`research/${row.id}/`), n => attr(n, 'data-case-revenue') !== undefined)[0];
    assert.ok(text(field).includes(revenueFor(revenue.companies, row.ticker).mechanism));
  }
  assert.match(text(us), /2026-11-20/); assert.match(text(us), /2026-11-24/);
});
