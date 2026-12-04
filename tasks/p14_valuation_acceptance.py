"""Audit existing valuation artifacts against the Markdown's per-stage classifications."""
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    artifacts={}
    def read(name):
        path=ROOT/f'tasks/results/{name}.json'
        data=json.loads(path.read_text())
        artifacts[str(path.relative_to(ROOT))]=dict(sha256=sha(path),data=data)
        return data

    operating={}
    for ticker,name in [('BESI-AS','p14-besi-conditional-dcf'),('CDNS','p14-cdns-conditional-dcf')]:
        operating[ticker]=dict(artifact=name,data=read(name))
    for name,aliases in [
        ('p14-priority-conditional-dcf',{'DISCO':'6146-T','GUC':'3443-TW','Lasertec':'6920-T'}),
        ('p14-expanded-conditional-dcf',{'ASML':'ASML','TSMC':'2330-TW','AVGO':'AVGO','SNPS':'SNPS'}),
        ('p14-supplier-conditional-dcf',{'MRVL':'MRVL','ONTO':'ONTO','CAMT':'CAMT'}),
        ('p14-manufacturing-cash',{'267260-KS':'267260-KS','298040-KS':'298040-KS','3661-TW':'3661-TW'}),
    ]:
        data=read(name)
        for key,ticker in aliases.items():
            assert ticker not in operating
            operating[ticker]=dict(artifact=name,data=data['companies'][key])
    power=read('p14-power-cash')['companies']
    projects=read('p14-project-cash')['companies']
    group=artifacts['tasks/results/p14-manufacturing-cash.json']['data']['TBEA']
    expected=set(operating)|set(power)|set(projects)|{'600089-SS'}
    assert len(expected)==22 and len(operating)==15 and len(power)==4 and len(projects)==2
    assert expected=={p.stem for p in (ROOT/'companies').glob('*.md')}

    text=(ROOT/'signals/_valuation-readiness.md').read_text()
    section=text.split('## 22家公司逐项清单',1)[1].split('## 验收结论与继续工作',1)[0]
    rows={}
    for line in section.splitlines():
        match=re.match(r'^\|\s*\[([^]]+)\]\(\.\./companies/([^)]+)\.md\)\s*\|',line)
        if not match:
            continue
        cols=[x.strip() for x in line.strip().strip('|').split('|')]
        assert len(cols)==4,line
        ticker=match[2]
        assert ticker not in rows
        rows[ticker]=dict(cashStatus=cols[1].split('：',1)[0],cashScope=cols[1],
                          valuationStatus=cols[2].split('：',1)[0],valuationScope=cols[2],
                          nextInput=cols[3])
    assert set(rows)==expected
    missing=set(projects)|{'600089-SS'}
    for ticker,row in rows.items():
        assert row['cashStatus'] in ['可计算','缺少事实输入']
        assert row['valuationStatus']==('缺少事实输入' if ticker in missing else '条件估值'),ticker
    assert rows['CAMT']['cashStatus']=='缺少事实输入'
    assert sum(row['cashStatus']=='可计算' for row in rows.values())==21

    checked_paths={}
    for item in artifacts.values():
        data=item['data']
        for field in ['sourceHashes','modelCodeHashes','codeHashes']:
            for filename,digest in data.get(field,{}).items():
                path=ROOT/filename if '/' in filename else ROOT/'tasks'/filename
                assert path.is_file(),path
                assert sha(path)==digest,(path,field)
                checked_paths[str(path.relative_to(ROOT))]=digest

    cases_count=year_count=0
    for ticker,item in operating.items():
        data=item['data'];cases=data['cases']
        assert data['companyComplete'] is False
        containers=[data,data.get('bridge',{}),data.get('equityBridge',{})]
        u=[c['U'] for c in containers if 'U' in c]
        assert u and all(v is None for v in u),ticker
        for case in cases:
            assert len(case['years'])==10
            for year in case['years']:
                assert all(math.isfinite(year[k]) for k in ['fcff','netReinvestment','nopat','presentValue'])
                assert math.isclose(year['fcff']+year['netReinvestment'],year['nopat'],rel_tol=1e-10,abs_tol=1e-7)
                year_count+=1
            reconstructed=sum(y['presentValue'] for y in case['years'])+case['terminalPresentValue']
            assert math.isclose(reconstructed,case['conditionalOperatingValue'],rel_tol=1e-10,abs_tol=1e-7)
            assert case['actualCurrentFairValue'] is None
            cases_count+=1
        rows[ticker].update(method='经营DCF',artifact=item['artifact'],operatingPaths=len(cases),
                             currentPointValue=None,capitalU=None)
    windows=0
    for ticker,data in power.items():
        assert data['currentFairValue'] is None and data['delta'] is None and data['terminalNetValue'] is None
        for window in data['windows']:
            coefficient=sum(y['cashCoefficient'] for y in window['rows'])
            assert math.isclose(coefficient,window['cashCoefficient'],rel_tol=1e-10,abs_tol=1e-7)
            assert math.isclose(window['knownCashTerm'],window['baseCash']*coefficient,rel_tol=1e-10,abs_tol=1e-7)
            assert window['actualCurrentOperatingValue'] is None
            windows+=1
        rows[ticker].update(method='资产现金表达式',artifact='p14-power-cash',
                             expressionWindows=len(data['windows']),currentPointValue=None)
    for ticker,data in projects.items():
        assert data['currentEquityValue'] is None and data['completeContractNetCoverage'] is None
        assert data['actualRentReceipts'] is None
        assert all(w['actualNetProjectValue'] is None and w['tailPaymentPV'] is None for w in data['windows'])
        rows[ticker].update(method='项目现金框架',artifact='p14-project-cash',
                             contractWindows=len(data['windows']),currentPointValue=None)
    assert group['currentFairValue'] is None and group['conditionalOperatingValue'] is None
    rows['600089-SS'].update(method='集团现金预算',artifact='p14-manufacturing-cash',
                            budgetCases=len(group['cases']),currentPointValue=None)
    assert sum(x['valuationStatus']=='条件估值' for x in rows.values())==19
    assert sum(x['valuationStatus']=='缺少事实输入' for x in rows.values())==3
    assert cases_count==79 and year_count==790 and windows==28
    cards=re.split(r'^## ',(ROOT/'signals/_focus-cards.md').read_text(),flags=re.M)[1:]
    fields=['核心判断','指标定义','最后有效读数','缺失证据','下次来源','什么情况推翻论点']
    assert len(cards)==9 and all(all('**'+f+'**' in c for f in fields) for c in cards)
    archive=ROOT/'docs/archive/weekly-status-through-2026-10-19-before-acceptance.md'
    current=(ROOT/'signals/_weekly-status.md').read_text()
    prior=archive.read_text()
    def changes_count(s):
        return len(re.findall(r'^- ',s.split('## 本周变化',1)[1].split('## 本周未变',1)[0],re.M))
    result=dict(date=DATE,scope='Method and per-stage acceptance audit; no new market facts or model values',
                classifications=rows,summary=dict(companies=22,cashFragmentsComputable=21,cashFactsMissing=1,
                    conditionalValuation=19,missingValuationFacts=3,operatingDCF=15,assetCashExpressions=4,
                    groupBudget=1,projectFramework=2,operatingPaths=cases_count,annualRows=year_count,
                    finiteExpressionWindows=windows,actualCurrentPointValues=0,nineCardsWithSixFields=9),
                checkedInputAndCodeFingerprints=checked_paths,
                artifactFingerprints={k:v['sha256'] for k,v in artifacts.items()},
                statusCompression=dict(previousCharacters=len(prior),currentCharacters=len(current),
                    previousChanges=changes_count(prior),currentChanges=changes_count(current),
                    previousStatusArchive=str(archive.relative_to(ROOT)),archiveSHA256=sha(archive)),
                remaining=dict(factual='Actual receipts/cash scope/current capital where required remain unverified',
                    analytical='Normalization, tax-duration assumptions and investment budgets require evidence-based research judgment; not all are waiting for disclosure',
                    nonGating='CDNS current operating lease stock does not enter the selected expense-method bridge; underlying risk gap retained'),
                modelValuesChanged=False,companyComplete=False,goalComplete=False)
    (ROOT/'tasks/results/p14-valuation-acceptance.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f'22 classifications: 19 conditional/3 missing valuation facts; {cases_count} paths/{year_count} annual rows and {windows} cash windows verified; {len(checked_paths)} input/code hashes current')


if __name__=='__main__':main()
