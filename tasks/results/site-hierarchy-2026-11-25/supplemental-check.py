import subprocess,json
from pathlib import Path
out=Path('tasks/results/site-hierarchy-2026-11-25');rows=[]
def call(*args):
 p=subprocess.run(['agent-browser','--session','hierarchy-final','--json',*args],capture_output=True,text=True,check=True);r=json.loads(p.stdout);assert r['success'],r;return r['data']
def js(s):return call('eval',s)['result']
try:
 for width in [320,768,1024]:
  call('set','viewport',str(width),'900')
  for route in ['/','/compare/','/evidence/','/compare/us/']:
   call('open','http://127.0.0.1:4322'+route)
   r=js('({width:innerWidth,scroll:document.documentElement.scrollWidth,header:document.querySelector(".masthead").scrollWidth})')
   assert r['scroll']<=width+1 and r['header']<=width+1,(route,r)
   rows.append({'route':route,**r})
 for width,theme in [(1280,'light'),(390,'dark')]:
  call('set','viewport',str(width),'900');call('open','http://127.0.0.1:4322/compare/')
  js('document.documentElement.dataset.theme='+json.dumps(theme));call('click','a[href="#company-values"]')
  r=js('({hash:location.hash,y:document.querySelector("#company-values").getBoundingClientRect().top,rows:document.querySelectorAll("[data-value]").length})')
  assert r['hash']=='#company-values' and r['y']>=60 and r['rows']==7,r
  rows.append({'pageJump':r,'width':width})
  call('screenshot',str(out/f'values-{width}-{theme}.png'))
 call('open','http://127.0.0.1:4322/framework/');call('press','Tab')
 assert js('document.activeElement.className')=='skip-link'
 call('press','Enter');assert js('location.hash')=='#main';rows.append({'keyboardSkip':'passed'})
 (out/'supplemental-checks.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print('PASS 12 breakpoint cases, 2 valuation jumps and keyboard skip')
finally:call('close')
