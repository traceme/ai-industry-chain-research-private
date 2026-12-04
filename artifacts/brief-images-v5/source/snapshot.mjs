import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { join } from 'node:path';
import { loadKnowledgeBase, readSnapshot, KB_ROOT } from '../../../site/src/lib/load.ts';
import { presentationDeck } from '../../../site/src/lib/slide-deck.ts';
import { targets } from '../../../site/src/lib/views.ts';
const base = fileURLToPath(new URL('./', import.meta.url));
const kb = loadKnowledgeBase();
const deck = presentationDeck(kb);
for (const card of deck.cards) {
  const c = kb.constraints.find(c => c.id === card.id);
  card.audit = c?.audit.current?.matches ? { date: c.audit.current.date, verdict: c.audit.current.verdict } : null;
  card.stageUnconfirmed = Boolean(card.audit?.verdict.includes('历史阶段未确认'));
  card.relations = kb.supplyRelations.filter(r => r.ids.includes(card.id)).map(r => ({ id: r.id, title: r.title }));
}
const snapshot = readSnapshot();
const inputs = Object.fromEntries(Object.entries(snapshot).filter(([p]) => /^(constraints|companies|map|signals|docs|reviews)\//.test(p) || p === 'tasks/review-index.md').map(([p,s]) => [p, createHash('sha256').update(s).digest('hex')]));
const metadata = { version: 5, date: '2026-10-26', sourceCommit: execFileSync('git',['rev-parse','HEAD'],{cwd:KB_ROOT,encoding:'utf8'}).trim(), scanDate:'2026-10-24', subject:'已入库研究与方法吸收；观测期逐卡保留', counts:{ layers:kb.segments.length, constraints:deck.cards.length,filed:deck.cards.filter(c=>c.filed).length,candidates:deck.cards.filter(c=>!c.filed).length, companyProfiles:kb.companies.length, targets:targets(kb).length, companyOccurrences:deck.cards.reduce((n,c)=>n+c.companies.length,0), indicators:kb.indicators.length, matchedAudits:kb.constraints.filter(c=>c.audit.current?.matches).length,relations:kb.supplyRelations.length }, inputs };
writeFileSync(join(base,'deck.json'),JSON.stringify(deck,null,2)+'\n');
writeFileSync(join(base,'relations.json'),JSON.stringify(kb.supplyRelations,null,2)+'\n');
writeFileSync(join(base,'metadata.json'),JSON.stringify(metadata,null,2)+'\n');
writeFileSync(join(base,'display-notes.json'),'{}\n');
console.log(metadata.counts);
console.log(deck.cards.flatMap(c=>c.companies).filter(c=>['X-FAB','Soitec','ABB','Siemens','Prysmian','Siemens Energy'].includes(c.name)).map(c=>`${c.name}: ${c.code} / ${c.market}`));
