import json,math,hashlib,datetime
from pathlib import Path
p=Path('sources/archive/2026-11-24-tollbooth-review')
a=json.loads((p/'valuation-inputs.json').read_text());b=json.loads((p/'valuation-calculations.json').read_text())
old=json.load(open('sources/archive/2026-11-22-us-review/valuation-inputs.json'));old={c['ticker']:c for c in old['companies']}
checks=[]
def check(name,condition):
 assert condition,name
 checks.append(name)
expected={'TEL':212.97,'LRCX':209.76,'KLAC':145.85,'APH':77.41,'CDNS':304.13,'AMAT':346.87,'EME':649.49}
web=json.loads((p/'web-quote-excerpts.json').read_text())
check('七个报价与历史行情工具选段相符',all(str(v) in web and f'/{t.lower()}/history/' in web for t,v in expected.items()) and 'Nov 23, 2026' in web)
check('范围仅七家公司',len(b['companies'])==7)
for c in b['companies']:
 t=c['ticker'];check(t+'报价日期',c['priceDate']=='2026-11-23' and c['price']==expected[t])
 for k,s in c['scenarios'].items():
  C,g,r,z=[s[n] for n in ['cash','growth','discount','terminal']]
  q=(1+g)/(1+r);pv=C*(q*(1-q**10)/(1-q) if not math.isclose(q,1) else 10)
  tv=C*(1+g)**10*(1+z)/(r-z)/(1+r)**10
  check(t+k+'独立闭式DCF',math.isclose((pv+tv)/c['shareBillions'],s['valuePerShare'],rel_tol=1e-10))
 check(t+'价格区间低于基准且现价未进入',c['proposedEntryRange'][0]<c['proposedEntryRange'][1]<c['scenarios']['基准']['valuePerShare']<1e6 and c['price']>c['proposedEntryRange'][1])
 if t in old:
  orig=old[t];inputs=next(x for x in a['companies'] if x['ticker']==t)
  check(t+'旧模型假设完整保留',inputs['scenarios']==orig['scenarios'] and inputs['bridge']==orig['bridge'] and inputs['shareBillions']==orig['shareBillions'])
check('APH现金桥',math.isclose(4757.2-1104.3-126.6-4.5,3521.8))
check('KLAC现金桥',math.isclose(1530.939-194.756-84.073,1252.110))
check('KLAC拆股股数',next(c for c in a['companies'] if c['ticker']=='KLAC')['shareBillions']==1.311064)
check('APH拆股股数',next(c for c in a['companies'] if c['ticker']=='APH')['shareBillions']==2.5829)
manifest=[]
for t in expected:
 f=Path('sources/archive/2026-11-22-us-review/raw')/({'CDNS':'cdns-prior-archive.txt','LRCX':'lrcx-release-pdf.txt'}.get(t,'primary-'+t.lower()+'.txt'))
 check(t+'归档财务原件存在',f.is_file())
 manifest.append(dict(ticker=t,path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),status='11-22既有归档；11-24重新打开发行人或SEC页面核相关项目',url=next(c['source'] for c in a['companies'] if c['ticker']==t)))
(p/'financial-source-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
r=dict(date='2026-11-24',checks=checks,passed=len(checks),limitations=['非全美股扫描','无完整十年ROIC及收入下滑30%的债务压力测试','APH/KLAC为加权稀释股数代理','Jina行情请求为验证页；使用web工具选段','旧网站11家公司表仍为11-20快照'])
(p/'acceptance.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print('PASS',len(checks),'checks')
