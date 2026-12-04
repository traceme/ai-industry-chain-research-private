import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve, join } from 'node:path';
const base = fileURLToPath(new URL('../', import.meta.url));
const root = resolve(base, '../..');
const deck = JSON.parse(readFileSync(join(base, 'source/deck.json'), 'utf8'));
const editorial = JSON.parse(readFileSync(join(base, 'source/editorial.json'), 'utf8'));
const esc = s => String(s ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const displayNotes = JSON.parse(readFileSync(join(base, 'source/display-notes.json'), 'utf8'));
const companyMarket = co => displayNotes[co.name]?.market || co.market;
const pages = [...editorial.map(p => ({ ...p, kind: 'editorial' }))];
for (let i = 0; i < deck.cards.length; i += 6) {
  const cards = deck.cards.slice(i, i + 6);
  const layers = [...new Set(cards.map(c => c.layerTitle.replace(/^\d+\s*/, '')))];
  pages.push({
    slug: `${String(pages.length + 1).padStart(2, '0')}-constraints-${String(i / 6 + 1).padStart(2, '0')}`,
    kind: 'appendix', title: `卡点速查 ${String(i / 6 + 1).padStart(2, '0')} · ${layers.join(' / ')}`,
    subtitle: `登记顺序 ${i + 1}—${i + cards.length} / ${deck.cards.length}｜知识库快照 2026-10-22｜阶段沿用原文日期`,
    lead: '每项看清：什么在卡、谁承担接口、什么证据改变判断。S标签是原研究周期位置，不是当前短缺认证或估值评级。',
    cards,
    sources: '来源：各卡点原档 /c/C编号/；未建档项见 /ledger/；图中名称与代码按原表保留，未作本日全量重核。',
  });
}
const style = `
:root { color-scheme: dark; --bg:#0e1827; --panel:#132034; --dark:#0b1625; --head:#1b304a; --ink:#dce6f5; --muted:#afbed0; --rule:#2b4766; --blue:#4a98df; --green:#48bd79; --amber:#ecb02f; --orange:#ff7a4d; }
* { box-sizing:border-box; }
html,body { margin:0; padding:0; background:var(--bg); color:var(--ink); font-family:Arial,'PingFang SC','Microsoft YaHei',sans-serif; -webkit-font-smoothing:antialiased; }
a { color:inherit; text-decoration:none; }
.sheet { width:1680px; padding:22px; }
.top { border:2px solid var(--rule); border-radius:10px; background:#15253a; display:grid; grid-template-columns:1fr 160px; }
.top-main { padding:19px 22px 17px; }
h1 { font-size:38px; line-height:1.22; margin:0 0 13px; letter-spacing:.2px; }
.sub { font-size:21px; color:var(--muted); line-height:1.45; }
.folio { border-left:2px solid var(--rule); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; font-size:32px; font-weight:700; }
.folio small {font-size:18px; font-weight:400; color:var(--muted);}
.lead { padding:17px 3px 18px; font-size:24px; line-height:1.5; font-weight:600; }
.grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px; align-items:stretch; }
.card { --accent:var(--blue); background:var(--panel); border:2px solid var(--rule); border-radius:10px; padding:12px; display:flex; flex-direction:column; min-width:0; }
.card.green {--accent:var(--green)} .card.amber {--accent:var(--amber)} .card.orange {--accent:var(--orange)}
.card h2 { margin:0 0 10px; border:2px solid var(--accent); background:var(--head); border-radius:7px; padding:11px 12px; font-size:27px; line-height:1.4; display:flex; gap:10px; align-items:flex-start; }
.dot { background:var(--accent); border-radius:50%; width:20px; height:20px; flex:0 0 20px; margin-top:8px; }
.summary,.status {background:var(--dark); border-radius:6px; padding:12px 13px; font-size:24px; line-height:1.55; margin-bottom:12px;}
.rows { display:grid; gap:12px; margin:0 12px 16px; }
.row {font-size:23px; line-height:1.55; }
.row b {color:var(--muted); font-weight:700; margin-right:8px;}
.callout { margin-top:auto; border:2px solid var(--accent); border-radius:7px; background:var(--dark); padding:12px 13px; font-size:23px; line-height:1.55; }
.source { color:var(--muted); font-size:18px; line-height:1.45; margin:12px 2px 0; }
.band { border:2px solid var(--rule); border-radius:10px; background:var(--panel); margin-top:16px; padding:16px 18px; }
.band h3 {font-size:25px; margin:0 0 9px; color:var(--blue);}
.band p {margin:0; font-size:23px; line-height:1.55;}
.footer { padding:16px 3px 0; font-size:18px; line-height:1.5; color:var(--muted); display:grid; grid-template-columns:1fr auto; gap:20px; }
.appendix .card h2 {font-size:25px; min-height:101px;}
.appendix .status {font-size:21px; line-height:1.45;}
.appendix .status strong {display:block; color:var(--accent); margin-bottom:5px;}
.appendix .row {font-size:22px; line-height:1.5;}
.appendix .rows {gap:12px; margin:0 9px 12px;}
.companies {font-size:20px; line-height:1.55; padding:11px 12px; background:var(--dark); border-radius:6px; margin-bottom:14px; overflow-wrap:anywhere;}
.companies b {color:var(--muted); display:block; margin-bottom:4px;}
.company {display:inline;}
.appendix .callout {font-size:21px; line-height:1.5;}
.appendix .callout .reverse {margin-top:10px; border-top:1px solid var(--rule); padding-top:10px;}
.appendix .callout b {color:var(--accent);}
.appendix .source {font-size:17px;}
@media print { @page{size:1680px 2240px;margin:0} body{-webkit-print-color-adjust:exact;print-color-adjust:exact;} }
`;
const ecard = c => `<article class="card ${esc(c.color)}"><h2><i class="dot"></i><span>${esc(c.title)}</span></h2><div class="summary">${esc(c.summary)}</div><div class="rows">${c.rows.map(([k,v])=>`<div class="row"><b>${esc(k)}</b>${esc(v)}</div>`).join('')}</div><div class="callout">${esc(c.callout)}</div><div class="source">依据：${esc(c.source)}</div></article>`;
const acard = c => `<article class="card ${c.filed ? 'blue' : 'amber'}" data-cid="${c.id}" data-filed="${c.filed}"><h2><i class="dot"></i><span>${c.id} · ${esc(c.name)}</span></h2><div class="status"><strong>${c.filed ? '有档案 · 原研究判断' : '未建档候选 · 登记假设，未核验'}</strong><div>${esc(c.stageHeadline)}</div><div>供需标签：${esc(c.supply)}｜${esc(c.grade)}级</div></div><div class="rows"><div class="row"><b>机制</b>${esc(c.mechanism)}</div></div><div class="companies"><b>关联载体 · 原表代码，上市身份另核</b>${c.companies.length ? c.companies.map(co=>`<span class="company">${esc(co.name)}（${esc(co.code)} · ${esc(companyMarket(co))}）</span>`).join('；') : esc(c.holderText)}</div><div class="callout"><div><b>验证｜${esc(c.conditionScope)}</b><br>${esc(c.trigger)}</div><div class="reverse"><b>反证／复核</b><br>${esc(c.reverse)}</div></div><div class="source">${c.filed ? `阶段标注 ${esc(c.annotated)}｜档案变更 ${esc(c.updated)}` : '原登记口径；主线条件不当作本项实绩'}<br><a href="http://172.16.22.239:4322${c.source}">${esc(c.sourceLabel)}：${esc(c.source)}</a></div></article>`;
mkdirSync(join(base, 'html'), {recursive:true});
writeFileSync(join(base, 'source/style.css'), style);
for (const [i,p] of pages.entries()) {
  const body = `<main class="sheet ${p.kind}"><header class="top"><div class="top-main"><h1>${esc(p.title)}</h1><div class="sub">${esc(p.subtitle)}</div></div><div class="folio">${String(i+1).padStart(2,'0')} / ${pages.length}<small>产业研究 · V1</small></div></header><div class="lead">${esc(p.lead)}</div><section class="grid">${p.cards.map(p.kind==='appendix'? acard:ecard).join('')}</section>${(p.bands || [{title:'阅读边界',text:'本图重新编排已有研究，不代表今天重新取证。阶段、供需与收费权分别判断；具体客户/地区/规格及公司关系见原档。代码与市场未单独核验，有歧义标为待核；候选不当已确认瓶颈。'}]).map(b=>`<section class="band"><h3>${esc(b.title)}</h3><p>${esc(b.text)}</p></section>`).join('')}<footer class="footer"><span>${esc(p.sources)}</span><span>AI产业链研究 · 2026-10-22</span></footer></main>`;
  writeFileSync(join(base,'html',`${p.slug}.html`),`<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>${esc(p.title)}</title><style>${style}</style></head><body>${body}</body></html>`);
}
writeFileSync(join(base,'source/manifest.json'),JSON.stringify({version:1,created:'2026-10-22',sourceCommit:'a753a278cee8ca8860c9277056c8256e260b6089',width:1680,reference:'3d3cb1fa-b7ca-4aba-83d3-f427ad3d1ab2/image-1.png',pages:pages.map((p,i)=>({page:i+1,slug:p.slug,title:p.title,kind:p.kind,ids:p.kind==='appendix'?p.cards.map(c=>c.id):[]})),counts:{editorial:editorial.length,appendix:pages.length-editorial.length,constraints:deck.cards.length,filed:deck.cards.filter(c=>c.filed).length,companies:deck.cards.reduce((s,c)=>s+c.companies.length,0)}},null,2));
// Source index retains the original links; reading the snapshot is not a new internet verification.
const researchFiles = ['docs/BRIEF.md','docs/PROJECT-OVERVIEW.md','docs/ROTATION-METHOD.md','signals/2026-10-22-mh02-childress-baseline.md','reviews/2026-10-22-front-end-process-control.md','reviews/2026-10-22-ultrapure-filtration.md'];
let sources = '# 图卡来源与口径\n\n编排：2026-10-22。沿用既有研究证据与原观测期，本次未重新联网取证。\n\nS01—S11对应BRIEF来源表；CH01＝Childress基线；PC＝前道过程控制专项；UF＝超纯过滤专项。原文文件可在仓库中读取。\n\n';
for(const file of researchFiles){
 const raw=readFileSync(join(root,file),'utf8');
 sources+=`## ${file}\n\n`;
 const seen = new Set();
 for(const m of raw.matchAll(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g)) {
   if(seen.has(m[2])) continue; seen.add(m[2]); sources+=`- [${m[1]}](${m[2]})\n`;
 }
 sources+='\n';
}
sources+='## 84项附录与公司关系\n\n附录机制、原阶段措辞、所有关联载体、验证和反证由现有 presentationDeck 聚合直接生成，无截断。6个名称/代码组合的上市地因原库标签有歧义显示为待核，见 source/display-notes.json；不确认或更改其上市身份。适用范围、原始证据及各公司业务说明保存在 source/deck.json，网页原档入口在每卡底部。\n\n';
for(const c of deck.cards) sources+=`- ${c.id} ${c.name}：[${c.sourceLabel}](http://172.16.22.239:4322${c.source})；${c.filed?'有档案':'登记假设，未核验'}。\n`;
writeFileSync(join(base,'SOURCES.md'),sources);
writeFileSync(join(base,'index.html'),`<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>AI产业链研究 · 图卡第一版</title><style>${style}body{padding:25px;max-width:1400px;margin:auto}h1{margin:20px 0}.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}.gallery a{border:1px solid #2b4766;padding:10px;border-radius:8px}.gallery img{width:100%;height:430px;object-fit:contain;object-position:top}p{line-height:1.7;color:#afbed0}</style><h1>AI产业链研究 · 图卡第一版</h1><p>22张原尺寸PNG。01—08：全景、机制、迁移与最新研究；09—22：全部84项速查。点击图片查看原图。参考样式：深蓝底、无衬线字体、彩色描边卡片。编排日不替代原始数据日期。</p><div class="gallery">${pages.map((p,i)=>`<a href="images/${p.slug}.png"><img src="images/${p.slug}.png" loading="lazy" alt="${esc(p.title)}"><p>${String(i+1).padStart(2,'0')} · ${esc(p.title)}</p></a>`).join('')}</div></html>`);
console.log(JSON.stringify({pages:pages.length, ...JSON.parse(readFileSync(join(base,'source/manifest.json'))).counts}));
