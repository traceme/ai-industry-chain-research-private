import test from 'node:test';
import assert from 'node:assert/strict';
import { loadKnowledgeBase } from '../src/lib/load.ts';
import { parseKnowledgeBase } from '../src/lib/kb.ts';
import { presentationDeck, slideCompanies, splitCarriers } from '../src/lib/slide-deck.ts';
import { deckIndex, deckStep, keyStep } from '../src/lib/deck-navigation.mjs';

test('P16：全景后84卡点，17层、60档案和24候选分别保留', () => {
  const kb = loadKnowledgeBase(), deck = presentationDeck(kb);
  assert.equal(deck.ids[0], 'overview');
  assert.deepEqual(deck.cards.map(c => c.id), kb.entries.map(e => e.id));
  assert.equal(new Set(deck.ids).size, 85);
  assert.equal(deck.coverage.layers.length, 17);
  assert.equal(deck.cards.filter(c => c.filed).length, 60);
  assert.equal(deck.cards.filter(c => !c.filed).length, 24);
  assert.equal(deck.cards.filter(c => c.focus).length, 9);
  assert.ok(deck.cards.every(c => c.mechanism !== '未核验'));
});

test('P16：阶段完整原文保留，向S3迁移不自动确认为S3', () => {
  const kb = loadKnowledgeBase(), c = presentationDeck(kb).cards.find(c => c.id === 'C05');
  assert.equal(c.stage, 'S2');
  assert.match(c.stageHeadline, /S2 后段，向 S3 迁移/);
  assert.match(c.stageText, /不能直接确认 S3/);
  assert.equal(c.annotated, kb.entries.find(e => e.id === 'C05').dossier.annotated);
  assert.match(c.scope, /分代同规格缺口未知/);
  assert.equal(presentationDeck(kb).cards.find(c => c.id === 'C77').stageHeadline, 'S1（假设）');
});

test('P16：公司表说明行不当公司，未上市与缺代码的真实公司不丢', () => {
  const deck = presentationDeck(loadKnowledgeBase());
  const c49 = deck.cards.find(c => c.id === 'C49');
  assert.equal(c49.companies.length, 7);
  assert.ok(!c49.companies.some(c => c.name === '相邻环节与名单调整'));
  const c57 = deck.cards.find(c => c.id === 'C57');
  assert.equal(c57.companies.length, 15);
  assert.ok(c57.companies.some(c => c.name === 'Stäubli' && c.code === '私有'));
  assert.equal(c57.companies.find(c => c.name === 'Stäubli').market, '未上市');
  assert.ok(c57.companies.some(c => c.name === '双鸿 Auras' && c.code === '未填'));
  assert.ok(c57.companies.every(c => c.note));
});

test('P16：候选公司不拆括号内市场，原母公司/私有说明留在注释', () => {
  assert.deepEqual(splitCarriers('甲 (A, US)、乙（私有）；丙 (1234.TW)（母公司）'), ['甲 (A, US)', '乙（私有）', '丙 (1234.TW)（母公司）']);
  const deck = presentationDeck(loadKnowledgeBase());
  const c84 = deck.cards.find(c => c.id === 'C84');
  assert.equal(c84.companies.length, 5);
  assert.ok(c84.companies.every(c => c.registered && c.purity === '未填'));
  assert.equal(c84.source, '/ledger/');
  assert.match(c84.scope, /TrendForce 为预测/);
  assert.equal(deck.cards.find(c => c.id === 'C67').companies.length, 0);
  assert.ok(deck.cards.find(c => c.id === 'C70').companies.some(c => c.note.includes('母公司载体')));
});

test('P16：空库和缺字段不伪造公司、阶段或独立验证条件', () => {
  const kb = parseKnowledgeBase({});
  assert.deepEqual(presentationDeck(kb).ids, ['overview']);
  assert.deepEqual(slideCompanies({holders:'未填'}), []);
  kb.entries=[{id:'C99',name:'未知',hypothesis:'待定',stage:'待定',holders:'',segmentId:'99',grade:'C',dossier:null}];
  const card=presentationDeck(kb).cards[0];
  assert.equal(card.stage, '待定');
  assert.equal(card.mechanism, '未核验');
  assert.equal(card.annotated, '未标日期');
  assert.equal(card.conditionScope, '主线条件，非本项实绩');
  assert.deepEqual(card.companies, []);
});

test('P16：编号深链接、非法哈希、首尾翻页和键盘映射', () => {
  const ids=['overview','C01','C84'];
  assert.equal(deckIndex(ids, '#C84'), 2);
  assert.equal(deckIndex(ids, '#%43%30%31'), 1);
  assert.equal(deckIndex(ids, '#%zz'), 0);
  assert.equal(deckIndex(ids, '#missing'), 0);
  assert.equal(deckStep(0,-1,3),0);
  assert.equal(deckStep(2,1,3),2);
  assert.equal(deckStep(0,1,0),0);
  assert.equal(keyStep('ArrowRight'),1);
  assert.equal(keyStep('PageUp'),-1);
  assert.equal(keyStep('Escape'),null);
});
