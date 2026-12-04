"""Three operating DCFs and a separate TBEA group cash budget, with source bindings."""
import copy
import hashlib
import html
import json
import math
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_conditional_dcf import Case, evaluate

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    archive_names = {
        'HD': 'p13-forty-eighth-batch-hd-electric',
        'HYOSUNG': 'p13-forty-seventh-batch-hyosung',
        'ALCHIP': 'p13-fifty-seventh-batch-alchip',
        'TBEA': 'p13-fifty-eighth-batch-tbea',
    }
    archives = {k:json.loads((ROOT/f'tasks/results/{v}.json').read_text()) for k,v in archive_names.items()}
    sources, texts, bindings = {}, {}, {}

    def load(company, key):
        source = dict(archives[company]['sources'][key])
        assert sha(source['path']) == source['sha256'], (company, key, 'source changed')
        path = Path(source['path'])
        body = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], text=True) if path.suffix == '.pdf' else path.read_text()
        source.update(reviewDate=DATE, textSha256=hashlib.sha256(body.encode()).hexdigest())
        sources[company+':'+key], texts[company+':'+key] = source, body

    for c, keys in [('HD',['annual','h1']), ('HYOSUNG',['annual2','h1-kind','h1-review']),
                    ('ALCHIP',['alchip-fy25-fs','alchip-q2-current-fs']), ('TBEA',['FY25','H126'])]:
        for key in keys:
            load(c,key)

    # Fresh Reader bodies crosscheck the same filing; archived complete originals
    # remain the numeric source, not a new reporting period.
    for c, label, number in [('HYOSUNG','hyosung','416,608,567,951'),('ALCHIP','alchip','3,014,290'),('TBEA','tbea','4,017,961,088.52')]:
        path = Path(f'/tmp/ai-chain-p14-manufacturing/{label}-h1-live.txt')
        body = path.read_text()
        assert number in body, (c, 'fresh crosscheck failed')
        sources[c+':liveReader'] = dict(path=str(path),sha256=sha(path),accessDate=DATE,
            method='agent-reach/Jina Reader; same original issuer filing, not independent evidence',
            url={'HYOSUNG':sources['HYOSUNG:h1-kind']['url'],'ALCHIP':sources['ALCHIP:alchip-q2-current-fs']['url'],'TBEA':sources['TBEA:H126']['url']}[c])

    def korean_profit(key, cells, occurrence):
        matches=[]
        for tr in re.findall(r'<tr\b[^>]*>(.*?)</tr>', texts[key], re.S|re.I):
            row=[' '.join(html.unescape(re.sub('<[^>]*>',' ',s)).split()) for s in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',tr,re.S|re.I)]
            if len(row)==cells+1 and row[0]=='영업이익':
                matches.append(row)
        row=matches[occurrence]
        values=[float(x.replace(',',''))/1e9 for x in row[1:]]
        bindings[key+':consolidatedProfit'] = dict(row=row,valuesBillionKRW=values,
            selectedOccurrence=occurrence,matchingRows=len(matches),scope='consolidated; parent-company summary not spliced')
        return values

    hd_annual=korean_profit('HD:annual',3,0)[0]
    hd_half=korean_profit('HD:h1',4,0)
    hy_annual=korean_profit('HYOSUNG:annual2',3,1)[0]
    hy_half=korean_profit('HYOSUNG:h1-kind',4,0)

    def pdf_row(key,label,count,*,page=None,index=0,scale=1):
        body=texts[key].split('\f')[page-1] if page else texts[key]
        body=' '.join(body.split())
        label_pattern=r'\s*'.join(re.escape(x) for x in label.split())
        matches=list(re.finditer(label_pattern,body));found=[]
        number=r'\(?-?\d[\d,]*(?:\.\d+)?\)?'
        for m in matches:
            run=re.match(r'[\s$]*((?:'+number+r'[\s$]*){'+str(count)+r'})',body[m.end():])
            if run:
                tokens=re.findall(number,run[1])
                values=[float(t.replace(',','').replace('(','-').replace(')',''))/scale for t in tokens]
                found.append((tokens,values,body[max(0,m.start()-30):m.end()+len(run[0])+50]))
        assert len(found)>index,(key,label,'row not found')
        tokens,values,excerpt=found[index]
        bindings[key+':'+label]=dict(page=page,tokens=tokens,values=values,scale=scale,excerpt=excerpt)
        return values

    al_annual=pdf_row('ALCHIP:alchip-fy25-fs','營業淨利',6,page=9,scale=1000)[1]
    al_half=pdf_row('ALCHIP:alchip-q2-current-fs','PROFIT FROM OPERATIONS',8,page=8,scale=1000)
    inventory= -pdf_row('ALCHIP:alchip-q2-current-fs','Inventories',4,page=14,scale=1000)[1]
    a=archives['HD']['balance']; b=archives['HYOSUNG']['balance']; c=archives['ALCHIP']['cashBridge']
    # Keep the units of the original balance fields and archive hashes explicit.
    for company,data,key in [('HD',a,'h1'),('HYOSUNG',b,'h1-kind')]:
        for name,val in data.items():
            if isinstance(val,int) and name in (['cash','shortDebt','longDebt','currentLease','noncurrentLease','nci'] if company=='HD' else ['cash','currentBorrowing','noncurrentBorrowing','nci']):
                token=f'{val:,}';assert token in texts[company+':'+key],(company,name)
                i=texts[company+':'+key].index(token)
                bindings[company+':capital:'+name]=dict(rawKRW=val,excerpt=html.unescape(re.sub('<[^>]*>',' ',texts[company+':'+key][max(0,i-150):i+len(token)+80])))
    specs={
        '267260-KS':dict(name='HD Hyundai Electric',ebit=hd_annual+hd_half[1]-hd_half[3],unit='billion KRW',period='TTM ended 2026-06-30',
            tax=.25,growth=.10,roc=.20,low=.10,terminal=.10,strong=.20,strongRoc=.30,
            bridgeIntercept=(a['cash']-a['shortDebt']-a['longDebt']-a['currentLease']-a['noncurrentLease']-a['nci'])/1e9,
            capitalParts={k:v/1e9 for k,v in a.items() if k in ['cash','shortDebt','longDebt','currentLease','noncurrentLease','nci']},
            unknownU='debt fair-minus-book + NCI fair-minus-book + required/unavailable cash + other obligations - separately valued financial investments + post-balance changes',
            leasePolicy='Debt method: include new lease assets in investment and deduct lease debt; keep depreciation in EBIT, exclude finance cash from FCFF.',
            cashConstraint='Contract advances can reverse; current cash excludes separately classified financial deposits, so restricted deposits are not subtracted again.'),
        '298040-KS':dict(name='Hyosung Heavy Industries',ebit=hy_annual+hy_half[1]-hy_half[3],unit='billion KRW',period='TTM ended 2026-06-30',
            tax=.25,growth=.10,roc=.20,low=.10,terminal=.10,strong=.20,strongRoc=.30,
            bridgeIntercept=(b['cash']-b['restrictedCashMillion']*1e6-b['currentBorrowing']-b['noncurrentBorrowing']-b['leaseMillion']*1e6-b['nci'])/1e9,
            capitalParts=dict(cash=b['cash']/1e9,restrictedCash=b['restrictedCashMillion']/1000,
                borrowing=(b['currentBorrowing']+b['noncurrentBorrowing'])/1e9,leaseBook=b['leaseMillion']/1000,nciBook=b['nci']/1e9),
            unknownU='debt/NCI value adjustment + required cash + contract/guarantee obligations - verified nonoperating asset value + post-balance changes; derivative/firm-contract assets not assumed cash',
            leasePolicy='Debt method; same scope as consolidated operating profit and minority claims.',
            cashConstraint='Only cash less identified restricted cash enters the bridge. Financial assets and firm-contract valuation assets are not automatically liquid money.'),
        '3661-TW':dict(name='Alchip',ebit=al_annual+al_half[4]-al_half[6],unit='million TWD',period='TTM ended 2026-06-30',
            tax=.20,growth=.20,roc=.30,low=.15,terminal=.12,strong=.30,strongRoc=.40,
            bridgeIntercept=c['cash']-c['leaseDebt']-c['minorityBook'],
            capitalParts=dict(cash=c['cash'],leaseBook=c['leaseDebt'],nciBook=c['minorityBook']),
            unknownU='required cash + debt/NCI value adjustments + other obligations - separately valued available deposits/securities + post-balance changes',
            leasePolicy='Debt method; investment includes ROU. Variable rent retained in EBIT; no repeated full lease cash deduction.',
            cashConstraint='Pledged deposits are outside the included cash; no second subtraction. Inventory sensitivity is an explicit future condition, not a recovery forecast.'),
    }
    checks={
        'HD_consolidated_profit':math.isclose(specs['267260-KS']['ebit'],1113.296475355,abs_tol=1e-6),
        'HYOSUNG_consolidated_not_parent_profit':math.isclose(specs['298040-KS']['ebit'],896.928494101,abs_tol=1e-6),
        'ALCHIP_TWD_not_USD_profit':math.isclose(specs['3661-TW']['ebit'],5386.582,abs_tol=1e-6),
        'ALCHIP_cash_inventory_not_balance_delta':math.isclose(inventory,16935.846,abs_tol=1e-6),
    }
    for ticker,s in specs.items():
        cases=[Case('A 温和增长',.05,s['tax'],.10,.15,.10),
               Case('B 持续增长',s['growth'],s['tax'],.10,s['roc'],s['terminal']),
               Case('C 同增长低投入效率',s['growth'],s['tax'],.10,s['low'],s['terminal']),
               Case('D 强扩张投入',s['strong'],s['tax'],.10,s['strongRoc'],s['terminal']),
               Case('E 首年利润收缩',.05,s['tax'],.10,.15,.10,first_growth=-.30)]
        s.update(cases=[evaluate(s['ebit'],case) for case in cases],normalizedEBIT=None,U=None,currentFairValue=None,companyComplete=False)
        checks[ticker+'_budget_identity']=all(math.isclose(y['nopat']-y['netReinvestment'],y['fcff'],abs_tol=1e-7) for r in s['cases'] for y in r['years'])
        checks[ticker+'_lower_efficiency_lower_value']=s['cases'][2]['conditionalOperatingValue']<s['cases'][1]['conditionalOperatingValue']
        checks[ticker+'_terminal_investment']=all(r['terminalNetReinvestment']>0 for r in s['cases'])

    base=specs['3661-TW']['cases'][1]
    stress=[]
    for fraction in [.5,1]:
        floor=inventory*fraction
        r=copy.deepcopy(base)
        y=r['years'][0];extra=max(0,floor-y['netReinvestment'])
        y['netReinvestment']+=extra;y['fcff']-=extra;y['presentValue']-=extra/1.1
        r['conditionalOperatingValue']-=extra/1.1
        r['terminalShare']=r['terminalPresentValue']/r['conditionalOperatingValue']
        r.update(name=f'首年库存资金下限为历史半年占用的{fraction:.0%}',inventoryFraction=fraction,
                 inventoryCashFloor=floor,additionalCashBeyondBase=extra,
                 additionalCashRecoveryAssumed=False,actualCurrentFairValue=None)
        stress.append(r)
    specs['3661-TW']['inventoryStress']=stress
    checks['inventory_floor_replaces_not_adds_full_budget']=all(math.isclose(r['years'][0]['netReinvestment'],max(base['years'][0]['netReinvestment'],r['inventoryCashFloor']),abs_tol=1e-7) for r in stress)
    checks['inventory_stress_PV']=all(math.isclose(base['conditionalOperatingValue']-r['conditionalOperatingValue'],r['additionalCashBeyondBase']/1.1,abs_tol=1e-6) for r in stress)

    # TBEA is kept outside the EBIT DCF engine: consolidated cash includes finance.
    raw=archives['TBEA']['periods']
    for key,source in [('FY25','FY25'),('H126','H126'),('H125','H126')]:
        for name in ['ocf','investment','financingLeaseCash']:
            token=f"{raw[key][name]:,.2f}"
            assert token in texts['TBEA:'+source],(key,name,token)
            i=texts['TBEA:'+source].index(token)
            bindings['TBEA:'+key+':'+name]=dict(valueCNY=raw[key][name],excerpt=texts['TBEA:'+source][max(0,i-140):i+len(token)+90])
    cash={key:raw['FY25'][key]+raw['H126'][key]-raw['H125'][key]
          for key in ['ocf','investment','financingLeaseCash']}
    checks['TBEA_TTM_source_bridge']=all(math.isclose(cash[key],raw['TTM'][key],abs_tol=1e-4) for key in cash)
    ocf=cash['ocf']/1e6;investment=cash['investment']/1e6;lease=cash['financingLeaseCash']/1e6
    budget=[]
    for name,ocf_growth,investment_factor in [('历史规模维持',0,1),('收款增长与投入收敛',.10,.90),('收款下降与投入上升',-.10,1.10)]:
        cumulative=0;rows=[]
        for year in range(1,4):
            # The downside is a first-year reduction held flat thereafter.
            operating=ocf*((1+ocf_growth)**year if ocf_growth>=0 else 1+ocf_growth)
            capex=investment*investment_factor
            net=operating-capex-lease;cumulative+=net
            rows.append(dict(year=year,operatingCash=operating,assetCash=capex,identifiedLeaseCash=lease,
                             netCashBeforeOtherFlows=net,cumulativeCash=cumulative,
                             cumulativeFundingGapBeforeOtherFlows=max(0,-cumulative)))
        budget.append(dict(name=name,ocfGrowth=ocf_growth,investmentFactor=investment_factor,years=rows))
    tbea=dict(ticker='600089-SS',unit='million CNY',basePeriod='TTM ended 2026-06-30',modelType='group cash budget only; not FCFF or DCF',
        baseOperatingCash=ocf,baseAssetCash=investment,baseIdentifiedLeaseCash=lease,
        baseCashAfterIdentifiedFlows=ocf-investment-lease,
        breakEvenOperatingCash=investment+lease,operatingCashUpliftForBreakEven=(investment+lease)/ocf-1,
        assetCashCutForBreakEven=1-(ocf-lease)/investment,cases=budget,
        usableCash=None,debtMaturitySchedule=None,committedNetFinancing=None,reserveRequirement=None,
        actualFinancingNeed=None,conditionalOperatingValue=None,currentFairValue=None,companyComplete=False,
        limitation='Group financial subsidiaries, restricted cash, minority/perpetual capital and industrial/financial cash allocation unresolved. Budget excludes other investment, debt maturities, dividends and new financing; no liquidity runway claim.')
    checks['TBEA_TTM_bridge']=math.isclose(ocf-investment-lease,-13565.1461095,abs_tol=1e-6)
    checks['TBEA_budget_cash_identity']=all(math.isclose(y['operatingCash']-y['assetCash']-y['identifiedLeaseCash'],y['netCashBeforeOtherFlows'],abs_tol=1e-7) for case in budget for y in case['years'])
    checks['TBEA_not_counted_as_DCF']=tbea['conditionalOperatingValue'] is None and tbea['actualFinancingNeed'] is None
    assert all(checks.values()),checks
    result=dict(date=DATE,sources=sources,bindings=bindings,companies=specs,TBEA=tbea,checks=checks,
        archiveHashes={k:sha(ROOT/f'tasks/results/{v}.json') for k,v in archive_names.items()},
        codeHashes={p.name:sha(p) for p in [Path(__file__),ROOT/'tasks/p14_besi_conditional_dcf.py']},
        conventions=['Taxes, growth and return parameters are research assumptions; no current market quote.',
            'Net investment includes growth assets, ROU, working capital and necessary acquisitions less depreciation; current R&D/SBC retained.',
            'Alchip inventory floor replaces the existing first-year net budget where larger; no full duplicate addition, no extra profit or later release assigned.',
            'TBEA group cash budget has no terminal value or current equity output. Its zero-start cumulative gap is not actual financing need.'],
        companyComplete=False,goalComplete=False)
    (ROOT/'tasks/results/p14-manufacturing-cash.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for ticker,s in specs.items():
        print(ticker,'EBIT',round(s['ebit'],6),'capital intercept',round(s['bridgeIntercept'],6))
        for case in s['cases']:
            y=case['years'][0];print(case['name'],round(y['netReinvestment'],3),round(y['fcff'],3),round(case['conditionalOperatingValue'],3),round(case['terminalShare']*100,2))
    print('Alchip inventory stresses',[(r['inventoryFraction'],round(r['years'][0]['fcff'],3),round(r['conditionalOperatingValue'],3)) for r in stress])
    print('TBEA cash budgets',[(r['name'],round(r['years'][0]['netCashBeforeOtherFlows'],3),round(r['years'][-1]['cumulativeFundingGapBeforeOtherFlows'],3)) for r in budget])
    print(len(checks),'checks passed')


if __name__=='__main__':
    main()
