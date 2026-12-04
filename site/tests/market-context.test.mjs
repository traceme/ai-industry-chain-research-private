import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseRent } from '../src/lib/kb.ts';
import { presentationDeck } from '../src/lib/slide-deck.ts';
import { targets, usTickers } from '../src/lib/views.ts';
const kb = loadKnowledgeBase();
const cases = [['C32','X-FAB','XFAB'],['C32','Soitec','SOI'],['C51','ABB','ABBN'],['C51','Siemens','SIE'],['C54','Prysmian','PRY'],['C55','Siemens Energy','ENR'],['C58','ABB','ABBN']];
test('原始交易所语境在档案、演示与标的聚合一致保留', () => {
  const deck = presentationDeck(kb), all = targets(kb);
  for (const [id,name,code] of cases) {
    const row = kb.entries.find(e=>e.id===id).dossier.rent.find(r=>r.company===name);
    assert.equal(row.market,'欧洲',`${id}/${code} 档案`);
    assert.equal(deck.cards.find(c=>c.id===id).companies.find(c=>c.name===name).market,'欧洲',`${id}/${code} 演示`);
    const listings = all.flatMap(t=>t.tickers).filter(t=>t.ticker===code);
    assert.ok(listings.length,`${id}/${code} 标的`);
    assert.ok(listings.every(t=>t.market==='欧洲'),`${id}/${code} 标的市场`);
  }
});
test('缺市场的代码不默认美国；明确交易所和双市场载体分别保留', () => {
  const row = value => parseRent(`| 公司 | ticker | 占比 | 纯度 |\n|---|---|---|---|\n| 示例 | ${value} | 未填 | 中 |`,kb.markets)[0];
  assert.equal(row('ZZZZ').market,'未填');
  assert.deepEqual(row('SOI / Euronext Paris').markets,['欧洲']);
  for (const exchange of ['Stockholm','Copenhagen','Helsinki']) {
    const r = row(`TEST / Nasdaq ${exchange}`);
    assert.deepEqual(r.markets,['欧洲']);
    assert.deepEqual(usTickers([r]),[]);
  }
  assert.equal(row('CAMT / TASE').ticker,'CAMT');
  assert.equal(row('CAMT / TASE').market,'范围外');
  assert.deepEqual(row('ASML.AS / ASML / Nasdaq').markets,['欧洲','美国']);
  assert.deepEqual(row('2330.TW；TSM / NYSE ADR').markets,['台湾','美国']);
});
test('同一单元格的分号分隔载体各用自身交易所，不借用另一载体市场', () => {
  const make = value => parseRent(`| 公司 | ticker | 占比 | 纯度 |\n|---|---|---|---|\n| 示例 | ${value} | 未填 | 中 |`,kb.markets)[0];
  const r = make('SOI / Euronext Paris；SOIY / OTC');
  assert.deepEqual(usTickers([r]).map(r=>r.ticker),['SOIY']);
  assert.deepEqual(make('TEST / Nasdaq Stockholm；ABCD / NYSE').markets,['欧洲','美国']);
  assert.deepEqual(usTickers([make('FORM / 纳斯达克')]).map(r=>r.ticker),['FORM']);
});
