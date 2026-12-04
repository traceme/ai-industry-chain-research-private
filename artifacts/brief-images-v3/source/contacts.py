#!/usr/bin/env python3
import json,subprocess
from pathlib import Path
b=Path(__file__).resolve().parent.parent
pages=json.loads((b/'source/manifest.json').read_text())['pages']
def run(*args):
 r=subprocess.run(['agent-browser','--session','brief-images-v3',*args],capture_output=True,text=True,timeout=45);r.check_returncode();return r.stdout.strip()
for kind in ['boards','mobile']:
 selected=[p for p in pages if p['mobile']==(kind=='mobile')]
 for i in range(0,len(selected),6):
  name=f'contact-{kind}-{i//6+1:02}'
  cards=[]
  for p in selected[i:i+6]:
   label=f"{p['page']:02}"+(('A' if p['slug'].endswith('-a') else 'B') if p['mobile'] else '')
   cards.append(f'<figure><img src="../{p["image"]}"><figcaption><b>{label}</b><span>{p["title"]}</span></figcaption></figure>')
  html='<!doctype html><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0;background:#0e1827;color:#dce6f5;font-family:Arial,"PingFang SC",sans-serif}main{width:1680px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:10px;gap:12px}figure{margin:0;border:1px solid #2b4766;padding:6px;min-width:0}img{width:100%;height:690px;object-fit:contain;object-position:top}figcaption{font-size:18px;line-height:1.4;margin:6px;overflow-wrap:anywhere;white-space:normal}figcaption b{display:block;color:#91c7f6;margin-bottom:4px}figcaption span{display:block}</style><main>'+''.join(cards)+'</main>'
  p=b/'html'/f'{name}.html';p.write_text(html);run('open',p.as_uri())
  x=json.loads(run('eval','(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));return JSON.stringify({height:Math.ceil(document.querySelector("main").getBoundingClientRect().height),width:document.querySelector("main").scrollWidth,bad:[...document.querySelectorAll("figcaption")].filter(e=>e.scrollWidth>e.clientWidth||e.scrollHeight>e.clientHeight).length})})()'));x=json.loads(x) if isinstance(x,str) else x
  assert x['width']==1680 and x['bad']==0
  run('set','viewport','1680',str(x['height']));run('screenshot',str(b/f'{name}.png'))
print('PASS contact sheets: 4 boards + 8 mobile, labels within bounds.')
