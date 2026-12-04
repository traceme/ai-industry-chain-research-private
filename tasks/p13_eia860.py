"""Read-only EIA XLSX extraction for P13, using Python standard-library ZIP/XML.

Preserves all generator records, including missing Plant IDs, raw blanks, sheet
classification and source rows. No workbook authoring or formula recalculation.
Numeric summaries use Decimal; missing capacity is counted, never filled with zero.
"""
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
from decimal import Decimal
from collections import Counter,defaultdict
import json,re,csv,hashlib
T=None;NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def extract(p):
 with ZipFile(p) as z:
  strings=[''.join(t.text or '' for t in e.iter('{'+NS['s']+'}t')) for e in E.fromstring(z.read('xl/sharedStrings.xml'))]
  rel={r.attrib['Id']:r.attrib['Target'] for r in E.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
  sheets=E.fromstring(z.read('xl/workbook.xml')).find('s:sheets',NS);out=[];meta=[]
  def cells(row):
   vals={}
   for c in row:
    v=c.find('s:v',NS);v=v.text if v is not None else ''
    if c.get('t')=='s' and v:v=strings[int(v)]
    if c.get('t')=='inlineStr':v=''.join(t.text or '' for t in c.iter('{'+NS['s']+'}t'))
    vals[re.sub(r'\d','',c.attrib['r'])]=(v or '').strip()
   return vals
  for sheet in sheets:
   name=sheet.attrib['name'];target=rel[sheet.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']];xml=E.fromstring(z.read('xl/'+target));rows=xml.find('s:sheetData',NS);title=cells(rows[0]).get('A');header=cells(rows[2]);count=0;skipped=[]
   for row in rows[3:]:
    c=cells(row);raw={header.get(k,k):v for k,v in c.items()}
    if not raw.get('Plant Name') or not raw.get('Generator ID'):
     if any(c.values()):skipped.append(dict(row=int(row.attrib['r']),values=c))
     continue
    raw['sheet']=name;raw['sourceRow']=int(row.attrib['r']);out.append(raw);count+=1
   meta.append(dict(sheet=name,title=title,recordCount=count,skipped=skipped))
  return out,meta
def dec(v):return None if not v else Decimal(v)
def summary(rows,fields):
 out=[];groups=defaultdict(list)
 for x in rows:groups[tuple(x.get(k,'') for k in fields)].append(x)
 for keys,rr in sorted(groups.items()):
  a=dict(zip(fields,keys));a['records']=len(rr)
  for field in ['Nameplate Capacity (MW)','Net Summer Capacity (MW)']:
   vv=[dec(x.get(field,'')) for x in rr];a[field]=str(sum((v for v in vv if v is not None),Decimal(0)).quantize(Decimal('.001')));a[field+' missing']=sum(v is None for v in vv)
  out.append(a)
 return out
def run():
 global T
 import argparse
 parser=argparse.ArgumentParser(description='Read P13 EIA-860M source XLSX files without editing them. Inputs use batch27-eia-{month}[-archive].xlsx names; outputs remain in the supplied directory.')
 parser.add_argument('--input-dir',type=Path,required=True)
 T=parser.parse_args().input_dir
 allmeta={};allsummary={};records={}
 for month in ['june','july','august']:
  p=T/(f'batch27-eia-{month}.xlsx' if month=='august' else f'batch27-eia-{month}-archive.xlsx')
  if not p.exists():continue
  rows,meta=extract(p);records[month]=rows;allmeta[month]=meta
  dup=Counter((r['sheet'],r['Plant ID'],r['Generator ID']) for r in rows if r.get('Plant ID','').isdigit());within=[(k,n) for k,n in dup.items() if n>1]
  cross=defaultdict(list)
  for r in rows:
   if r.get('Plant ID','').isdigit():cross[(r['Plant ID'],r['Generator ID'])].append(r['sheet'])
  cross=[(k,v) for k,v in cross.items() if len(v)>1]
  ng=[r for r in rows if r.get('Energy Source Code')=='NG' and r.get('Prime Mover Code') in ['CT','GT','CA']]
  allsummary[month]=dict(sourceSHA256=hashlib.sha256(p.read_bytes()).hexdigest(),totalRows=len(rows),missingPlantID=[dict(sheet=r['sheet'],sourceRow=r['sourceRow'],plant=r['Plant Name'],generator=r['Generator ID']) for r in rows if not r.get('Plant ID','').isdigit()],withinSheetDuplicates=within,crossSheetKeys=cross,bySheet=summary(rows,['sheet']),byStatus=summary(rows,['sheet','Status']),gasBySheetMover=summary(ng,['sheet','Prime Mover Code']),gasRows=len(ng))
  (T/f'batch27-eia-{month}-rows.json').write_text(json.dumps(rows,ensure_ascii=False))
  print(month,'all',len(rows),'NG target',len(ng),'within duplicates',len(within),'cross sheet',len(cross),'skipped',[(x['sheet'],len(x['skipped'])) for x in meta])
 data=dict(months=allsummary,sheets=allmeta)
 (T/'batch27-eia-analysis.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(allsummary.get('august'),ensure_ascii=False,indent=2)[:9000])
if __name__=='__main__':run()
