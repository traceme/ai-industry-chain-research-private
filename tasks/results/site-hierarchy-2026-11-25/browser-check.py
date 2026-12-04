import subprocess,json,traceback
from pathlib import Path
out=Path('tasks/results/site-hierarchy-2026-11-25');results=[]
base='http://127.0.0.1:4322'
def call(*args):
 p=subprocess.run(['agent-browser','--session','hierarchy-qa','--json',*args],capture_output=True,text=True,check=True)
 r=json.loads(p.stdout);assert r['success'],r;return r.get('data',{})
def js(s):return call('eval',s)['result']
def record(name,data=None):
 results.append({'check':name,'result':data or 'passed'});print(name,flush=True)
try:
 call('open',base+'/compare/us/?family=parts#company-screen')
 visible=lambda:js('[...document.querySelectorAll("[data-us-company]")].filter(x=>!x.hidden).map(x=>x.id)')
 assert set(visible())=={'company-TEL','company-APH','company-NVT','company-QCOM'}
 record('mechanism URL restores exact four component companies')
 call('fill','[name="query"]','TEL');assert visible()==['company-TEL']
 call('select','[name="decision"]','暂不入选');assert visible()==[]
 assert js('document.querySelector("[data-us-empty]").hidden') is False
 record('mechanism, decision and keyword intersection with empty state')
 call('click','button[type="reset"]');assert len(visible())==152
 call('select','[name="family"]','unknown');assert len(visible())==135
 record('reset 152 and unclassified 135')
 call('open',base+'/compare/us/?family=software#company-TEL');assert 'company-TEL' in visible()
 assert js('document.querySelector("[name=family]").value')==''
 record('company deep link reveals filtered-out target')
 call('open',base+'/compare/us/?family=invalid');assert len(visible())==152
 record('invalid mechanism falls back to full coverage')
 call('open',base+'/compare/');call('fill','[name="query"]','端口建设')
 assert js('[...document.querySelectorAll("[data-comparison]")].filter(x=>!x.hidden).map(x=>x.dataset.comparison)')==['optics']
 call('click','button[type="reset"]');assert js('[...document.querySelectorAll("[data-comparison]")].filter(x=>!x.hidden).length')==7
 record('industry filter remains functional')
 call('open',base+'/framework/')
 anchor=js('document.querySelector("#full-framework h2[id]").id')
 call('open',base+'/framework/#'+anchor)
 assert js('document.querySelector("#full-framework").open')
 record('legacy framework anchor opens full rules',anchor)
 call('open',base+'/#optics-path')
 assert js('location.pathname')=='/atlas/'
 assert js('document.querySelector("#optics-path").closest("details").open')
 record('legacy home optics bookmark redirects and expands')
 call('open',base+'/reviews/');call('fill','[name=query]','yieldstar')
 assert js('document.querySelector("#all-reviews").open')
 assert js('[...document.querySelectorAll("[data-review]")].filter(x=>!x.hidden).length')>0
 call('fill','[name=query]','does-not-exist-928473');assert js('document.querySelector("[data-review-empty]").hidden') is False
 record('archive search opens results and supports empty state')
 routes=['/','/compare/','/compare/us/','/changes/','/evidence/','/framework/','/reviews/','/targets/','/atlas/','/rotation/','/research/ecosystem/','/brief/images/']
 for width in [1280,390]:
  call('set','viewport',str(width),'900')
  for theme in ['light','dark']:
   for route in routes:
    call('open',base+route);js('document.documentElement.dataset.theme='+json.dumps(theme))
    r=js('({width:innerWidth,scroll:document.documentElement.scrollWidth,h1:document.querySelectorAll("h1").length,theme:document.documentElement.dataset.theme,nav:[...document.querySelectorAll(".desktop-nav a")].map(x=>x.textContent)})')
    assert r['scroll']<=width+1,(route,width,theme,r)
    assert r['h1']==1,(route,r)
    assert r['nav']==['全局判断','机会比较','变化追踪','证据下钻'],r
    results.append({'route':route,**r})
    if route in ['/','/compare/','/evidence/','/framework/']:
     slug=route.strip('/').replace('/','-') or 'home';call('screenshot',str(out/f'{slug}-{width}-{theme}.png'))
    if route=='/compare/' and width==390:
     r=js('(()=>{const t=document.querySelector(".value-table");t.scrollLeft=500;return {left:t.scrollLeft,client:t.clientWidth,scroll:t.scrollWidth}})()');assert r['left']>0
     results.append({'localTableScroll':r,'theme':theme})
   print('responsive matrix',width,theme,'passed',flush=True)
 call('open',base+'/');js('localStorage.setItem("kb-theme","light");document.documentElement.dataset.theme="light"')
 call('click','#theme-toggle');call('open',base+'/evidence/');assert js('document.documentElement.dataset.theme')=='dark'
 record('theme preference survives navigation')
 call('open',base+'/search/')
 r=js('(async()=>{const p=await import("/pagefind/pagefind.js");const r=await p.search("认证型关键部件");return {count:r.results.length,urls:await Promise.all(r.results.slice(0,20).map(async x=>(await x.data()).url))};})()')
 assert r['count']>0 and '/compare/' in r['urls'],r
 record('built HTTP Pagefind finds mechanism comparison',r)
 (out/'browser-checks.json').write_text(json.dumps({'status':'passed','responsiveCases':48,'checks':results},ensure_ascii=False,indent=2)+'\n')
 print('PASS all browser checks',flush=True)
except Exception as e:
 (out/'browser-failure.json').write_text(json.dumps({'error':str(e),'trace':traceback.format_exc(),'checks':results},ensure_ascii=False,indent=2)+'\n');raise
finally:call('close')
