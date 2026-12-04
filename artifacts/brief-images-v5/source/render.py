#!/usr/bin/env python3
import json, subprocess, hashlib, struct
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent
SESSION='brief-images-v5'
manifest=json.loads((BASE/'source/manifest.json').read_text())

def browser(*args,js=None):
 p=subprocess.run(['agent-browser','--session',SESSION,*args],input=js,text=True,capture_output=True,timeout=45)
 if p.returncode: raise RuntimeError(p.stderr or p.stdout)
 return p.stdout.strip()
def evaluate(js):
 x=json.loads(browser('eval','--stdin',js=js));return json.loads(x) if isinstance(x,str) else x
measure='''(async()=>{await document.fonts.ready;await window.layoutReady;
const sheet=document.querySelector('.sheet'), bounds=sheet.getBoundingClientRect();const errors=[];
for(const el of sheet.querySelectorAll('h1,h2,.summary,.status,.rows,.company,.callout,.source,.metric,.band,.footer')){
 const b=el.getBoundingClientRect();if(b.left<bounds.left-1||b.right>bounds.right+1||el.scrollWidth>el.clientWidth+1||el.scrollHeight>el.clientHeight+1)errors.push(el.textContent.slice(0,80));
}
const cards=[...document.querySelectorAll('.card')].map(c=>({order:Number(c.dataset.order),id:c.dataset.cid||null,filed:c.dataset.filed==='true',text:c.innerText,companies:[...c.querySelectorAll('.company')].map(co=>({name:co.querySelector('.company-name').textContent,code:co.querySelector('.company-code').childNodes[0].textContent,market:co.querySelector('.company-market').textContent})),gap:Math.round(c.querySelector('.callout').getBoundingClientRect().top-(c.querySelector('.company-block')||c.querySelector('.rows')).getBoundingClientRect().bottom)})).sort((a,b)=>a.order-b.order);
return JSON.stringify({width:bounds.width,height:Math.ceil(bounds.height),overflow:document.documentElement.scrollWidth>bounds.width,errors,cards,text:sheet.innerText,fonts:{row:parseFloat(getComputedStyle(sheet.querySelector('.row')).fontSize),company:sheet.querySelector('.company-name')?parseFloat(getComputedStyle(sheet.querySelector('.company-name')).fontSize):null}});})()'''
normal=lambda s:''.join(s.split())
deck=json.loads((BASE/'source/deck.json').read_text());lookup={c['id']:c for c in deck['cards']}
editorial=json.loads((BASE/'source/editorial.json').read_text());notes=json.loads((BASE/'source/display-notes.json').read_text())
checks=[]
for p in manifest['pages']:
 browser('--allow-file-access','open',(BASE/p['html']).as_uri())
 browser('set','viewport',str(p['width']),'1500')
 m=evaluate(measure)
 assert not m['errors'] and not m['overflow'],(p['slug'],m['errors'])
 assert [c['order'] for c in m['cards']]==p['orders']
 assert [c['id'] for c in m['cards'] if c['id']]==p['ids']
 assert 500<m['height']<9500,(p['slug'],m['height'])
 for card in m['cards']:
  t=normal(card['text'])
  if card['id']:
   src=lookup[card['id']]
   for k in ['name','stageHeadline','mechanism','trigger','reverse']: assert normal(src[k]) in t,(src['id'],k)
   if src.get('stageUnconfirmed'): assert '历史S标签未获确认' in t
   if src.get('audit'): assert normal(src['audit']['verdict']) in t
   for relation in src.get('relations',[]): assert normal(relation['title']) in t and relation['id'] in t
   assert len(card['companies'])==len(src['companies'])
   for co,sc in zip(card['companies'],src['companies']): assert co=={'name':sc['name'],'code':sc['code'],'market':notes.get(sc['name'],{}).get('market',sc['market'])},(src['id'],co)
  else:
   src=editorial[p['page']-1]['cards'][card['order']]
   for value in [src['title'],src['summary'],src['callout'],src['source'],*[v for row in src['rows'] for v in row]]:assert normal(value) in t,(p['slug'],value)
 if not p['mobile'] and p['kind']=='editorial':
  for row in editorial[p['page']-1].get('metrics',[]):
   for v in row:assert normal(v) in normal(m['text'])
 browser('set','viewport',str(p['width']),str(m['height']))
 dest=BASE/p['image'];browser('screenshot',str(dest));raw=dest.read_bytes()
 assert struct.unpack('>II',raw[16:24])==(p['width'],m['height'])
 m.update(slug=p['slug'],page=p['page'],mobile=p['mobile'],image=p['image'],sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
 checks.append(m)
 if not p['mobile']:print(f"{p['page']:02} 总览 {m['width']}x{m['height']}",flush=True)
for mobile in [False,True]:
 variant=[x for x in checks if x['mobile']==mobile]
 cards=[c for p in variant for c in p['cards'] if c['id']]
 assert len(cards)==84 and len(set(c['id'] for c in cards))==84
 assert sum(c['filed'] for c in cards)==60
 assert sum(len(c['companies']) for c in cards)==manifest['counts']['companyOccurrences']
v1=json.loads((BASE.parent/'brief-images-v2/source/render-checks.json').read_text())
report={'status':'passed','pages':len(checks),'counts':manifest['counts'],'checks':checks,'comparison':{'v2BoardHeightTotal':sum(x['height'] for x in v1['checks'] if not x['mobile']),'v5BoardHeightTotal':sum(x['height'] for x in checks if not x['mobile']),'maxInternalSpacer':max(c['gap'] for x in checks for c in x['cards'])}}
by_slug={x['slug']:x for x in checks}
for page in manifest['pages']:
 page.update({key:by_slug[page['slug']][key] for key in ['height','sha256','bytes']})
(BASE/'source/manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(BASE/'source/render-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
subprocess.run(['python3',str(BASE/'source/contacts.py')],check=True)
print(json.dumps(report['comparison']),flush=True)
print('PASS all boards/mobile; each variant covers 84 cards and '+str(manifest['counts']['companyOccurrences'])+' company occurrences.',flush=True)
