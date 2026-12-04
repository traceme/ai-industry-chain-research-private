"""Reproduce the narrowly scoped SNPS FY26Q3 tag and numeric comparison."""
from pathlib import Path
from html.parser import HTMLParser
from decimal import Decimal
from collections import Counter
import xml.etree.ElementTree as ET
import hashlib, json, re
import argparse
parser=argparse.ArgumentParser(description='Audit the two saved Reader representations of SNPS FY26Q3; this is not a general XBRL validator.')
parser.add_argument('source_dir',type=Path)
T=parser.parse_args().source_dir
class InlineFacts(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.facts={};self.active=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('ix:nonfraction','ix:nonnumeric'):
   d=dict(attrs);d['kind']=tag;d['text']='';assert d['id'] not in self.facts
   self.facts[d['id']]=d;self.active.append(d)
 def handle_endtag(self,tag):
  if tag in ('ix:nonfraction','ix:nonnumeric'):
   assert self.active and self.active[-1]['kind']==tag;self.active.pop()
 def handle_data(self,data):
  for d in self.active:d['text']+=data
p=InlineFacts();p.feed((T/'snps-q3-inline-html-probe.txt').read_text());assert not p.active
raw=(T/'snps-q3-xbrl-raw-probe.txt').read_text();r=ET.fromstring(raw)
x={e.attrib['id']:e for e in r.iter() if 'contextRef' in e.attrib}
assert set(x)==set(p.facts) and len(x)==1495
ns=dict(re.findall(r'xmlns:([^= ]+)="([^"]+)"',raw[:2000]))
num=0
for fid,a in p.facts.items():
 e=x[fid];prefix,local=a['name'].split(':');assert e.tag=='{'+ns[prefix]+'}'+local.lower()
 assert a['contextref']==e.attrib['contextRef']
 if a['kind']=='ix:nonfraction':
  assert a.get('unitref')==e.attrib.get('unitRef') and a.get('decimals')==e.attrib.get('decimals')
  fmt=a.get('format');s=a['text'].strip()
  if fmt=='ixt:fixed-zero':v=Decimal(0)
  elif fmt=='ixt-sec:numwordsen':assert s=='two';v=Decimal(2)
  else:
   assert fmt in (None,'ixt:num-dot-decimal'),fmt
   v=Decimal(s.replace(',','').replace('\u00a0','').replace(' ',''))
  v*=Decimal(10)**int(a.get('scale','0'))
  if a.get('sign')=='-':v=-v
  assert v==Decimal(e.text),(fid,v,e.text);num+=1
assert num==1373
contexts={e.attrib['id']:e for e in r.iter() if e.tag.endswith('}context')}
units={e.attrib['id']:e for e in r.iter() if e.tag.endswith('}unit')}
assert all(e.attrib['contextRef'] in contexts for e in x.values())
assert all(e.attrib.get('unitRef') in units for e in x.values() if 'unitRef' in e.attrib)
def ctx(cid):return {e.tag.rsplit('}',1)[-1]:e.text for e in contexts[cid].iter() if not len(e)}
assert ctx('c-1')['startdate']=='2025-11-01' and ctx('c-1')['enddate']=='2026-07-31'
assert ctx('c-1')['identifier']=='0000883241'
selected=[]
for fid,a in p.facts.items():
 if a['contextref']=='c-1' and a['name'].lower() in ['dei:documentperiodenddate','us-gaap:interestexpensenonoperating','us-gaap:incometaxexpensebenefit','us-gaap:operatingleasepayments','us-gaap:netcashprovidedbyusedinoperatingactivities']:
  selected.append(dict(id=fid,name=a['name'],context='c-1',unit=x[fid].attrib.get('unitRef'),value=x[fid].text))
names=sorted(set(a['name'] for a in p.facts.values()))
patterns=['interestpaid','incometaxespaid','incometaxpaid','cashinterest','paidinterest','taxespaid']
matches={q:[n for n in names if q in n.lower()] for q in patterns}
assert all(not v for v in matches.values())
def source(name,url,nature):
 f=T/name;return dict(url=url,path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,transport='Jina Reader X-Return-Format: html',nature=nature)
base='https://www.sec.gov/Archives/edgar/data/883241/000088324126000025/'
d=dict(asOf='2026-10-16',period='2025-11-01/2026-07-31',filed='2026-08-26',passed=True,sources=[source('snps-q3-xbrl-raw-probe.txt',base+'snps-20260731_htm.xml','SEC extracted XBRL, Reader HTML representation; not byte-original XML'),source('snps-q3-inline-html-probe.txt',base+'snps-20260731.htm','SEC inline filing, Reader HTML representation')],directXmlHttpStatus=403,uniqueFactIds=len(x),matchedNamesAndContexts=len(x),numericFactsMatched=num,contexts=len(contexts),units=len(units),currentPeriodContext=ctx('c-1'),selectedFacts=selected,queriedTagMatches=matches,allConceptNames=names,independentSources=1,limitations=['两个文件属于同一发行人同一申报，不是两份独立证据。','Reader HTML对元素名小写化并加入HTML结构；不是原始文件逐字节副本。','1495事实项名称/上下文及1373数值相符只覆盖两个读取表示，不证明所有附件、定制语义或未标记正文均不存在实付息税。','未取得FY26九个月实付息税，不能以应计费用、年度值、零或租赁付款替代。'],nextAction='停止重复检查该申报同一标签集合；转查后续完整附注、其他原始实付披露或可证明的现金调节。保留Processor IP结算差及有机续费验证。',companyComplete=False,coreComplete=False,goalComplete=False)
(T/'snps-q3-xbrl-audit-result.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:d[k] for k in ['passed','uniqueFactIds','numericFactsMatched','contexts','units','selectedFacts','queriedTagMatches']},ensure_ascii=False,indent=2))
