#!/usr/bin/env python3
"""Render typeset HTML into PNG via an isolated agent-browser session."""
import json, subprocess, hashlib, struct
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent
SESSION='brief-images-v1'
manifest=json.loads((BASE/'source/manifest.json').read_text())

def browser(*args, js=None):
    cmd=['agent-browser','--session',SESSION,*args]
    p=subprocess.run(cmd,input=js,text=True,capture_output=True,timeout=45)
    if p.returncode: raise RuntimeError(p.stderr or p.stdout)
    return p.stdout.strip()

def evaluate(js):
    value=json.loads(browser('eval','--stdin',js=js))
    return json.loads(value) if isinstance(value,str) else value

measure='''(async()=>{await document.fonts.ready;
const sheet=document.querySelector('.sheet');
const bounds=sheet.getBoundingClientRect();
const errors=[];
for(const card of document.querySelectorAll('.card')){
 const cb=card.getBoundingClientRect();
 for(const el of card.querySelectorAll('h2,.status,.summary,.rows,.companies,.callout,.source')){
  const b=el.getBoundingClientRect();
  if(b.right>cb.right+1||b.bottom>cb.bottom+1||b.left<cb.left-1||el.scrollWidth>el.clientWidth+1||el.scrollHeight>el.clientHeight+1) errors.push(el.textContent.slice(0,65));
 }
}
return JSON.stringify({height:Math.ceil(bounds.height),width:bounds.width,overflow:document.documentElement.scrollWidth>1680,errors,
 cards:document.querySelectorAll('.card').length,cids:[...document.querySelectorAll('[data-cid]')].map(e=>e.dataset.cid),
 filed:document.querySelectorAll('[data-filed="true"]').length,companies:document.querySelectorAll('.company').length,
 text:document.querySelector('.sheet').innerText,
 minFont:Math.min(...[...sheet.querySelectorAll('*')].filter(e=>e.textContent.trim()).map(e=>parseFloat(getComputedStyle(e).fontSize))),
 font: getComputedStyle(document.querySelector('.row')).fontFamily,
 pingFangAvailable:document.fonts.check('23px "PingFang SC"')});})()'''
checks=[]
for p in manifest['pages']:
    src=BASE/'html'/f"{p['slug']}.html"
    browser('--allow-file-access','open',src.as_uri())
    browser('set','viewport','1680','2240')
    m=evaluate(measure)
    assert not m['overflow'] and not m['errors'],(p['slug'],m['errors'])
    assert m['cards']==6 and m['cids']==p['ids'],p['slug']
    assert m['height']<2800,(p['slug'],m['height'])
    browser('set','viewport','1680',str(m['height']))
    dest=BASE/'images'/f"{p['slug']}.png"
    browser('screenshot',str(dest))
    raw=dest.read_bytes()
    width,height=struct.unpack('>II',raw[16:24])
    assert width==1680 and height==m['height'],(width,height,m['height'])
    m.update(page=p['page'],slug=p['slug'],pngDimensions=[width,height],pngSha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
    checks.append(m)
    print(f"{p['page']:02} {width}x{height} {len(raw)//1024} KB {p['slug']}",flush=True)
assert sum(x['filed'] for x in checks)==60
assert sum(len(x['cids']) for x in checks)==84
assert sum(x['companies'] for x in checks)==manifest['counts']['companies']
# All exported fields must appear in actual rendered DOM, not just in a source JSON.
deck=json.loads((BASE/'source/deck.json').read_text())
display_notes=json.loads((BASE/'source/display-notes.json').read_text())
normal=lambda s:''.join(s.split())
for c in deck['cards']:
    page=next(x for x in checks if c['id'] in x['cids'])
    rendered=normal(page['text'])
    for key in ['name','stageHeadline','mechanism','trigger','reverse']:
        assert normal(c[key]) in rendered,(c['id'],key)
    for company in c['companies']:
        assert normal(f"{company['name']}（{company['code']} · {display_notes.get(company['name'],{}).get('market',company['market'])}）") in rendered,(c['id'],company)
editorial=json.loads((BASE/'source/editorial.json').read_text())
for p in editorial:
    actual=normal(next(x['text'] for x in checks if x['slug']==p['slug']))
    for card in p['cards']:
        for value in [card['title'],card['summary'],card['callout'],card['source'],*[v for pair in card['rows'] for v in pair]]:
            assert normal(value) in actual,(p['slug'],value)
report={'date':'2026-10-22','pages':22,'constraints':84,'filed':60,'candidates':24,'companyOccurrences':sum(x['companies'] for x in checks),'checks':checks}
(BASE/'source/render-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# Small overview images are rendered from the PNGs, never edits of the user's reference.
for i in range(0,22,6):
    group=manifest['pages'][i:i+6]
    name=f'contact-{i//6+1:02}'
    content=''.join(f'<figure><img src="../images/{p["slug"]}.png"><figcaption>{p["page"]:02} {p["title"]}</figcaption></figure>' for p in group)
    html=f'''<!doctype html><meta charset="utf-8"><style>*{{box-sizing:border-box}}html,body{{margin:0;background:#0e1827;color:#dce6f5;font-family:Arial,"PingFang SC",sans-serif}}main{{width:1680px;padding:14px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}figure{{margin:0;border:1px solid #2b4766;padding:7px}}img{{width:100%;height:650px;object-fit:contain;object-position:top}}figcaption{{font-size:20px;line-height:1.5;margin-top:6px}}</style><main>{content}</main>'''
    (BASE/'html'/f'{name}.html').write_text(html)
    browser('open',(BASE/'html'/f'{name}.html').as_uri())
    h=evaluate('JSON.stringify(Math.ceil(document.querySelector("main").getBoundingClientRect().height))')
    browser('set','viewport','1680',str(h))
    browser('screenshot',str(BASE/f'{name}.png'))
print('PASS: 22 pages, all 84 cards, all 393 company occurrences, no clipping.',flush=True)
