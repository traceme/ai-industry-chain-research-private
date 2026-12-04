"""A source-anchored BESI working earnings base paired with the old B budget.

This is one normalization comparison, not a new growth grid or current fair value.
"""
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pair_budget(path, profit_scale, revenue_scale):
    """Keep the original investment budget per unit of business revenue.

    A lower profit margin reduces after-tax capital productivity, rather than
    automatically reducing physical investment by the same percentage as profit.
    """
    if not all(math.isfinite(x) and x > 0 for x in [profit_scale,revenue_scale]):
        raise ValueError('Positive finite scaling assumptions required')
    a=path['assumptions']; wacc=a['wacc']; growth=a['terminal_growth']
    if wacc<=growth:
        raise ValueError('Invalid terminal spread')
    rows=[]
    for old in path['years']:
        nopat=old['nopat']*profit_scale
        investment=old['netReinvestment']*revenue_scale
        fcff=nopat-investment
        rows.append(dict(year=old['year'],growth=old['growth'],nopat=nopat,
                         netReinvestment=investment,fcff=fcff,
                         impliedIncrementalReturn=old['incrementalReturn']*profit_scale/revenue_scale,
                         presentValue=fcff/(1+wacc)**old['year']))
    terminal_nopat=path['terminalNextNopat']*profit_scale
    terminal_investment=path['terminalNetReinvestment']*revenue_scale
    terminal_fcff=terminal_nopat-terminal_investment
    terminal_value=terminal_fcff/(wacc-growth)
    value=sum(x['presentValue'] for x in rows)+terminal_value/(1+wacc)**10
    return dict(years=rows,terminalNextNopat=terminal_nopat,
                terminalNetReinvestment=terminal_investment,
                terminalValue=terminal_value,terminalPresentValue=terminal_value/(1+wacc)**10,
                impliedTerminalReturn=a['terminal_return']*profit_scale/revenue_scale,
                conditionalOperatingValue=value,currentFairValue=None)


def main():
    import fitz
    annual=Path('/tmp/ai-chain-p14-besi-tax-duration/annual.pdf')
    half=Path('/tmp/ai-chain-p14-besi-normalization/half.pdf')
    q2=Path('/tmp/ai-chain-p14-besi-rd/q2.pdf')
    expected=['b022bfcac53ccb9f6554e8ddf3de353b49f39c5868f9ebf81708044d34398b28',
              '78dc23e51c10a9223c7b56217025907841161fa3cb990ddba2a97383c69da735',
              'c7c177c4ee9bc7d9a49ee582ba0a55fb718e87b1a4ff0799494e463e52f44a44']
    texts={}; checks=[]
    def check(name,condition):
        assert condition,name
        checks.append(name)
    for name,p,checksum in zip(['annual','half','q2'],[annual,half,q2],expected):
        check(name+' official binary matches verified source',sha(p)==checksum)
        texts[name]={i+1:re.sub(r'\s+',' ',page.get_text()) for i,page in enumerate(fitz.open(p))}
    ap=texts['annual'];hp=texts['half'];qp=texts['q2']
    check('five-year revenues', 'Revenue 591.3 607.5 578.9 722.9 749.3' in ap[9])
    check('five-year earnings','Operating income 173.1 195.6 213.4 294.1 317.6' in ap[9])
    check('five-year reported R&D','R&D expenses 81.0 74.3 56.4 53.9 36.4' in ap[9])
    check('sales hedge costs classified in financial result','Costs for hedging sales contracts' in ap[48] and 'financial income (expense), net' in ap[48])
    check('annual hedge cost components','Net cost of hedging (8,551) (6,858)' in ap[233])
    check('quarter hedge costs','Net cost of hedging 3.5 2.5 2.1 2.4 2.3 1.8' in qp[8])
    raw={
        'FY2025':dict(revenue='591.331',grossProfit='374.274',sga='120.243',rd='80.975',ebit='173.056'),
        'FY2024':dict(revenue='607.473',grossProfit='395.944',sga='126.048',rd='74.305',ebit='195.591'),
        'H12026':dict(revenue='434.745',grossProfit='281.443',sga='62.263',rd='46.469',ebit='172.711'),
        'H12025':dict(revenue='292.246',grossProfit='185.413',sga='63.587',rd='39.073',ebit='82.753'),
    }
    labels=dict(revenue='Revenue',grossProfit='Gross profit',sga='Selling, general and administrative expenses',
                rd='Research and development expenses',ebit='Operating income')
    def source_number(s):return f'{int(D(s)*1000):,}'
    for name in labels:
        check('annual '+name,labels[name]+' '+('24, 25 ' if name=='revenue' else '')+source_number(raw['FY2025'][name])+' '+source_number(raw['FY2024'][name]) in ap[196])
        check('half '+name,labels[name]+' '+source_number(raw['H12026'][name])+' '+source_number(raw['H12025'][name]) in hp[10])
    ttm={k:D(raw['FY2025'][k])+D(raw['H12026'][k])-D(raw['H12025'][k]) for k in labels}
    check('TTM profit reconciliation',ttm['grossProfit']-ttm['sga']-ttm['rd']==ttm['ebit'])
    annual_budget={}
    for year,capital,dev,rou,da,wc in [
        ('FY2025','15.795','25.994','1.811','33.723','14.442'),
        ('FY2024','12.039','19.437','1.406','28.601','39.095')]:
        for field,value in [('capital',capital),('development',dev),('DA',da)]:
            check(year+' '+field+' in cash table',source_number(value) in ap[198])
        check(year+' new ROU in asset table',source_number(rou) in ap[220])
        net=D(capital)+D(dev)+D(rou)-D(da)
        annual_budget[year]=dict(cashCapital=capital,cashDevelopment=dev,newROU=rou,da=da,
            workingCapitalInvestment=wc,netFixedInvestment=str(net),totalNetInvestment=str(net+D(wc)))
    check('FY2025 WC components',sum(map(D,['10.814','13.465','-5.250','-0.903','-3.684']))==D('14.442'))
    check('FY2024 WC components',sum(map(D,['28.510','10.413','-3.271','-3.956','7.399']))==D('39.095'))
    # These are explicit research choices, not extra precision in old rounded data.
    chosen=dict(revenue=D('650'),grossMargin=D('.63'),hedgeCostRate=D('.015'))
    chosen['currentSga']=ttm['sga'];chosen['currentReportedRD']=ttm['rd']
    chosen['operatingEbitBeforeHedge']=chosen['revenue']*chosen['grossMargin']-ttm['sga']-ttm['rd']
    chosen['hedgeExpenseBudget']=chosen['revenue']*chosen['hedgeCostRate']
    chosen['workingEbit']=chosen['operatingEbitBeforeHedge']-chosen['hedgeExpenseBudget']
    original_path=ROOT/'tasks/results/p14-besi-conditional-dcf.json'
    original=json.loads(original_path.read_text())
    case=next(c for c in original['cases'] if c['name']=='温和增长')
    profit_scale=float(chosen['workingEbit'])/original['baseEbit']
    revenue_scale=float(chosen['revenue']/ttm['revenue'])
    paired=pair_budget(case,profit_scale,revenue_scale)
    check('paired FCFF accounting',all(math.isclose(x['fcff']+x['netReinvestment'],x['nopat'],abs_tol=1e-8) for x in paired['years']))
    check('terminal investment budget retained',math.isclose(paired['terminalNetReinvestment'],case['terminalNetReinvestment']*revenue_scale,abs_tol=1e-8))
    artifact=dict(reviewDate='2026-10-19',unit='million EUR unless ratios',
        sources=dict(annual=dict(url='https://view.publitas.com/60602/2853139/pdfs/31ed4b55-0aa2-4bf7-ac62-a9d6983b4d99.pdf',sha256=sha(annual),pdfPages=[9,48,195,196,198,220,233],period='FY2021—FY2025'),
                     half=dict(url='https://www.besi.com/fileadmin/data/Investor_Relations/_Semi__Annual_Reports/Half_Year_2026_Report.pdf',sha256=sha(half),pdfPages=[9,10,12],publicationDate='2026-07-23',freshDownload=True),
                     q2=dict(url='https://www.besi.com/fileadmin/user_upload/PR_Q2-2026.pdf',sha256=sha(q2),pdfPages=[8],publicationDate='2026-07-23',freshBinaryDownload=False,freshJinaRead=True)),
        sourceAndCashChecks=checks,checksPassed=len(checks),rawPeriods=raw,
        fiveYearRounded=dict(years=[2025,2024,2023,2022,2021],revenue=['591.3','607.5','578.9','722.9','749.3'],ebit=['173.1','195.6','213.4','294.1','317.6'],reportedRD=['81.0','74.3','56.4','53.9','36.4']),
        historyDiagnostic=dict(meanRevenueRounded='650.0',meanEbitRounded='238.8',
            note='Means from individually rounded five-year figures; not a selected normal margin or current FX-restated forecast'),
        ttm={k:str(v) for k,v in ttm.items()},annualInvestmentBudget=annual_budget,
        hedging=dict(FY2025BookCost='8.551',FY2024BookCost='6.858',TTMBookCostRounded='10.5',
                     TTMBookRoundingBound='0.2',actualHedgeCashSettlement=None,hedgeCashInOtherWC=None,
                     initialDerivativeClaimsOverlap=None),
        chosenWorkingBase={k:str(v) for k,v in chosen.items()},
        originalModelSha256=sha(original_path),originalModelValuesChanged=False,
        sourceCase=case['name'],sourceCaseAssumptions=case['assumptions'],
        scale=dict(profit=profit_scale,revenue=revenue_scale),paired=paired,
        equityBridgeReference=dict(balanceDate=original['equityBridge']['balanceDate'],
            knownNetAssetBridge=original['equityBridge']['knownNetAssetBridge'],
            conditionalEquityBeforeU=paired['conditionalOperatingValue']+original['equityBridge']['knownNetAssetBridge'],
            U=None,actualCurrentEquityValue=None,
            caveat='Historical June bridge only; initial derivatives, future hedge settlement and other U items require matched treatment.'),
        sameRonicDiagnostic=dict(value=case['conditionalOperatingValue']*profit_scale,
            firstInvestment=case['years'][0]['netReinvestment']*profit_scale,
            caveat='Changing EBIT alone retains old after-tax RONIC and implicitly cuts investment per revenue; not the same retained-budget comparison'),
        unknownCapitalU=None,currentFairValue=None,
        workingBaseSelected=True,actualNormalizedEbitVerified=False,
        actualNormalizedOperatingCashTax=None,actualTTMNewROU=None,
        completeCurrentCapitalBridge=None,companyComplete=False,goalComplete=False,
        boundaries=['One original B-path normalization comparison, not five new growth cases.',
                    '25.8% scenario tax retained only for comparability, not a group tax expiry forecast.',
                    'SBC retained; reported development capitalization policy retained, no second development cash deduction.',
                    'Historical OCF cash base is unchanged; book hedge expense is not subtracted a second time from OCF.',
                    'Initial derivative values and future settlements require matched scope to avoid capital/operating double counting.',
                    'Budget-implied RONIC is not measured company ROIC; new investment or costs can invalidate it.'])
    output=ROOT/'tasks/results/p14-besi-normalization.json'
    output.write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
    print(f"{len(checks)} checks; working EBIT {chosen['workingEbit']}; retained-budget value {paired['conditionalOperatingValue']:.3f}; terminal implied return {paired['impliedTerminalReturn']:.2%}")


if __name__=='__main__':main()
