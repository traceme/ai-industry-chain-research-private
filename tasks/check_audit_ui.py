#!/usr/bin/env python3
"""Browser regression for audit provenance, scope and sticky-sidebar hit targets. Requires agent-browser."""
import subprocess,json,pathlib,time,os
ROOT=pathlib.Path('/tmp/ai-chain-audit-ui');ROOT.mkdir(exist_ok=True);SESSION='audit-ui-'+str(os.getpid());BASE='http://172.16.22.239:4322'
def call(*args):
 p=subprocess.run(['agent-browser','--session',SESSION,*map(str,args)],capture_output=True,text=True,timeout=30)
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return p.stdout.strip()
def js(script):return json.loads(call('eval',script))
def wait_for(expression):
 deadline=time.monotonic()+8
 while time.monotonic()<deadline:
  value=js(expression)
  if value:return value
  time.sleep(0.1)
 raise AssertionError('Browser state did not settle: '+expression)
checks=[]
call('open',BASE)
for width,height,theme in [(1280,900,'light'),(1280,900,'dark'),(390,844,'light'),(390,844,'dark')]:
 call('set','viewport',width,height);call('set','media',theme)
 js('(()=>{localStorage.removeItem("kb-theme");return true})()')
 for cid,status in [('C07','待补原审'),('C65','已关联原审')]:
  call('open',BASE+'/c/'+cid+'/?auditProof='+str(width)+'-'+theme+'#review')
  geometry=js('(()=>{const s=document.querySelector("#review > summary");s.scrollIntoView({block:"center"});const r=s.getBoundingClientRect(),h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return {hit:h===s||s.contains(h),width:innerWidth,bodyWidth:document.documentElement.scrollWidth}})()')
  assert geometry['hit'],(cid,theme,width,geometry)
  if js('document.querySelector("#review").open'):call('click','#review > summary');wait_for('!document.querySelector("#review").open')
  call('click','#review > summary');wait_for('document.querySelector("#review").open')
  state=js('(()=>{const d=document.querySelector("#review");return {open:d.open,status:d.querySelector("[data-audit-status]").dataset.auditStatus}})()')
  assert state=={'open':True,'status':status},(cid,width,theme,state)
  source=js('(()=>{const s=document.querySelector("#review .audit-source > summary");s.scrollIntoView({block:"center"});const r=s.getBoundingClientRect(),h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return {hit:h===s||s.contains(h),label:s.innerText}})()')
  assert source['hit'],source
  call('click','#review .audit-source > summary');wait_for('document.querySelector("#review .audit-source").open')
  assert js('document.querySelector("#review .audit-source").open') is True
  observed=js('(()=>{const r=document.querySelector("#review");return {sourceText:r.innerText,overflow:document.documentElement.scrollWidth>innerWidth,background:getComputedStyle(document.body).backgroundColor,scheme:matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}})()')
  assert not observed['overflow'],(width,theme,cid)
  assert observed['scheme']==theme
  assert ('执行摘要' if cid=='C07' else 'p4-A-C65.review.md') in observed['sourceText']
  if cid=='C65':assert '2026-10-09' in observed['sourceText'] and 'A升级' in observed['sourceText']
  image=ROOT/f'audit-{cid}-{width}-{theme}.png';call('screenshot',image)
  checks.append({'viewport':[width,height],'theme':theme,'id':cid,'status':status,'summaryHitTest':geometry['hit'],'sourceSummaryHitTest':source['hit'],'nativeOpen':True,'horizontalOverflow':observed['overflow'],'screenshot':str(image)})
  print(json.dumps(checks[-1],ensure_ascii=False),flush=True)
(ROOT/'audit-browser-proof.json').write_text(json.dumps({'checks':checks,'originalRegression':'Sticky TOC covered review summary; disabling only its sticky position restored native clicks','fix':'One scrollable sticky sidebar stack; inner TOC static; mobile normal document flow'},ensure_ascii=False,indent=2)+'\n')
call('close')
print('PASS',len(checks),flush=True)
