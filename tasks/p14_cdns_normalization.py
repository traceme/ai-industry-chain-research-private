"""CDNS normalization on a cash-consistent acquired-amortization basis."""
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def numbers_after(text,label,count):
    matches=[line for line in text.splitlines() if line.strip().startswith(label)]
    if len(matches)!=1:raise ValueError(f'Ambiguous source label:{label}')
    tokens=re.findall(r'\(\d[\d,]*(?:\.\d+)?\)|\d[\d,]*(?:\.\d+)?|—',matches[0].strip()[len(label):])
    if len(tokens)!=count:raise ValueError(f'Wrong source columns:{label}:{tokens}')
    values=[None if x=='—' else D(x.replace(',','').replace('(','-').replace(')',''))/1000 for x in tokens]
    return values,dict(label=label,rawLine=matches[0],tokens=tokens)


def cash_presentation(ebita,book_amort,other_da,gross_input,tax_base,tax_rate):
    values=[ebita,book_amort,other_da,gross_input,tax_base,tax_rate]
    if not all(math.isfinite(x) for x in values) or not 0<=tax_rate<1:
        raise ValueError('Invalid cash presentation')
    return (ebita-book_amort)-tax_base*tax_rate+(other_da+book_amort)-gross_input


def cash_budget(path,original_ebit,original_acquired_amort,working_ebita,revenue_scale,assumed_tax_amort_deduction=0):
    vals=[original_ebit,original_acquired_amort,working_ebita,revenue_scale,assumed_tax_amort_deduction]
    if not all(math.isfinite(x) for x in vals) or min(original_ebit,working_ebita,revenue_scale)<=0 or min(original_acquired_amort,assumed_tax_amort_deduction)<0:
        raise ValueError('Invalid normalization inputs')
    a=path['assumptions'];tax=a['tax'];wacc=a['wacc'];g=a['terminal_growth']
    if not all(math.isfinite(x) for x in [tax,wacc,g]) or not 0<=tax<1 or wacc<=g:
        raise ValueError('Invalid tax or terminal spread')
    original_nopat=original_ebit*(1-tax)
    rows=[]
    for old in path['years']:
        factor=old['nopat']/original_nopat
        ebita=working_ebita*factor
        taxable=ebita-assumed_tax_amort_deduction*factor
        if taxable<0:raise ValueError('Unsupported negative tax base')
        tax_budget=taxable*tax
        growth_budget=old['netReinvestment']*revenue_scale
        amort_bridge=original_acquired_amort*factor*revenue_scale
        cash=ebita-tax_budget-growth_budget-amort_bridge
        rows.append(dict(year=old['year'],growth=old['growth'],businessScale=factor,
                         ebita=ebita,assumedTaxBase=taxable,taxBudget=tax_budget,
                         originalNetInvestmentScaled=growth_budget,
                         acquiredAmortBudgetBridge=amort_bridge,
                         fcff=cash,presentValue=cash/(1+wacc)**old['year']))
    factor=path['terminalNextNopat']/original_nopat
    ebita=working_ebita*factor
    tax_budget=(ebita-assumed_tax_amort_deduction*factor)*tax
    net=path['terminalNetReinvestment']*revenue_scale
    bridge=original_acquired_amort*factor*revenue_scale
    terminal_cash=ebita-tax_budget-net-bridge
    terminal_value=terminal_cash/(wacc-g)
    value=sum(y['presentValue'] for y in rows)+terminal_value/(1+wacc)**10
    return dict(years=rows,terminalEBITA=ebita,terminalTaxBudget=tax_budget,
                terminalNetInvestmentScaled=net,terminalAcquiredAmortBudgetBridge=bridge,
                terminalFCFF=terminal_cash,terminalValue=terminal_value,
                terminalPresentValue=terminal_value/(1+wacc)**10,
                conditionalOperatingValue=value,currentFairValue=None)


def main():
    annual=Path('/tmp/ai-chain-p14-cdns-annual-recheck.txt')
    half=Path('/tmp/ai-chain-p14-cdns-normalization/half.txt')
    annual_text=annual.read_text();half_text=half.read_text()
    checks=[];bindings={}
    def check(name,ok):
        assert ok,name
        checks.append(name)
    check('annual verified original',sha(annual)=='3060736330276bdaacf379e11359ea811870502978f187b5e24d4fd462b21172')
    check('fresh official half matches verified original',sha(half)=='8fcc83e9255b33188a08b84aae9933117d5fbf4a61012545935a1392c8de9fda')
    start=next(i for i,line in enumerate(annual_text.splitlines()) if line.startswith('Total revenue') and '5,296,759' in line)
    annual_statement='\n'.join(annual_text.splitlines()[start:start+24])
    start=half_text.index('Revenue:')
    end=half_text.index('Interest expense',start)
    half_statement=half_text[start:end]
    income={}
    for key,label in [('revenue','Total revenue'),('productCost','Cost of product and maintenance'),('serviceCost','Cost of services'),
                      ('marketing','Marketing and sales'),('rd','Research and development'),('ga','General and administrative'),
                      ('separateAmort','Amortization of acquired intangibles'),('restructuring','Restructuring'),('ebit','Income from operations')]:
        av,ab=numbers_after(annual_statement,label,3);hv,hb=numbers_after(half_statement,label,4)
        bindings[key]=dict(annual=ab,half=hb)
        check(key+' source periods',av[0] is not None and hv[2] is not None and hv[3] is not None)
        income[key]=dict(FY2025=str(av[0]),Q22026=str(hv[0]),H12026=str(hv[2]),H12025=str(hv[3]),TTM=str(av[0]+hv[2]-hv[3]))
    annual_note=annual_text.split('Amortization expense from existing technology is included',1)[1].split('NOTE 8. INCOME TAXES',1)[0]
    half_note=half_text.split('NOTE 6. GOODWILL AND ACQUIRED INTANGIBLES',1)[1].split('NOTE 7. STOCK-BASED COMPENSATION',1)[0]
    amort={}
    for key,label in [('technology','Cost of product and maintenance'),('separate','Amortization of acquired intangibles'),('total','Total amortization of acquired intangibles')]:
        av,ab=numbers_after(annual_note,label,3);hv,hb=numbers_after(half_note,label,4)
        bindings['amort:'+key]=dict(annual=ab,half=hb)
        amort[key]=dict(FY2025=str(av[0]),H12026=str(hv[2]),H12025=str(hv[3]),TTM=str(av[0]+hv[2]-hv[3]))
    check('two captions sum to total TTM amort',D(amort['technology']['TTM'])+D(amort['separate']['TTM'])==D(amort['total']['TTM']))
    check('all acquired amort187.084',D(amort['total']['TTM'])==D('187.084'))
    schedule={}
    for label in ['2026 - remaining period','2027','2028','2029','2030','2031','Thereafter','Total estimated amortization expense']:
        vals,binding=numbers_after(half_note,label,1);schedule[label]=str(vals[0]);bindings['schedule:'+label]=binding
    check('amort schedule sums to carrying value',sum(D(v) for k,v in schedule.items() if k!='Total estimated amortization expense')==D('1874.455'))
    check('future accounting amort294.805',D(schedule['2027'])==D('294.805'))
    check('future schedule not cash obligation','estimated amortization expense' in half_note)
    check('D&E acquisition date','On February 23, 2026' in half_text)
    check('pro forma not future results','not indicative of the results of operations' in half_text)
    check('equity consideration is economic cost','902.2 million' in half_text and '3.2 million shares' in half_text)
    check('cash penalty and charge are different periods','140.6 million during the fiscal quarter ended September 30, 2025' in half_text and '128.5 million' in half_text)
    check('continuing compliance obligations retained','ongoing audit, compliance and other obligations' in half_text)
    revenue=D('6000');margin=D('.88')
    annualized={k:D(income[k]['Q22026'])*4 for k in ['marketing','rd','ga']}
    recurring_restructuring=D(income['restructuring']['TTM'])
    working_ebita=revenue*margin-sum(annualized.values())-recurring_restructuring
    gaap_reference=working_ebita-D(schedule['2027'])
    check('work EBITA1807.681',working_ebita==D('1807.681'))
    check('GAAP presentation1512.876',gaap_reference==D('1512.876'))
    old_path=ROOT/'tasks/results/p14-cdns-conditional-dcf.json'
    old=json.loads(old_path.read_text());case=next(c for c in old['cases'] if c['name']=='B 旧共识增长切片')
    check('original EBIT agrees TTM within floating precision',abs(D(str(old['baseEBIT']))-D(income['ebit']['TTM']))<D('.000000001'))
    legal,legal_binding=numbers_after(half_statement,'Loss related to contingent liability (Note 14)',4)
    bindings['halfLegal']=legal_binding
    check('settlement expense already outside TTM',bool(re.search(r'Loss related to contingent liability\s+128,545',annual_statement)) and legal[2] is None and legal[3]==D('128.545'))
    check('full TTM operating cost bridge',D(income['revenue']['TTM'])-sum(D(income[k]['TTM']) for k in ['productCost','serviceCost','marketing','rd','ga','separateAmort','restructuring'])==D(income['ebit']['TTM']))
    revenue_scale=float(revenue/D(income['revenue']['TTM']))
    result=cash_budget(case,old['baseEBIT'],float(D(amort['total']['TTM'])),float(working_ebita),revenue_scale)
    buffer=D('1100')
    quarter_proxy=D('1134.136')-D('79.922')
    check('quarter expense proxy source','1,134,136' in half_statement and '79,922' in half_note)
    check('quarter expense proxy1054.214',quarter_proxy==D('1054.214'))
    known_bridge=D(str(old['equityBridge']['knownNetAssetBridge']))
    cash_source=json.loads((ROOT/'tasks/results/p14-cdns-capital-cash.json').read_text())
    out=dict(date='2026-10-19',unit='million USD',sources=dict(annual=dict(url='https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm',sha256=sha(annual),period='FY2025',freshDownload=False),
        half=dict(url='https://www.sec.gov/Archives/edgar/data/813672/000081367226000092/cdns-20260630.htm',sha256=sha(half),period='H12026/H12025',freshJinaDownload=True,publicationDate='2026-07-29')),
        sourceAndAccountingChecks=checks,checksPassed=len(checks),bindings=bindings,income=income,amortization=amort,remainingBookSchedule=schedule,
        chosenWorkingBase=dict(revenue=str(revenue),grossMarginBeforeAcquiredAmort=str(margin),annualizedQuarterExpenses={k:str(v) for k,v in annualized.items()},restructuringAllowance=str(recurring_restructuring),ebita=str(working_ebita),gaapEbitReference=str(gaap_reference)),
        formula='cash = EBITA - assumed cash tax - scaled original net investment - scaled reference acquired amort; preserve original gross-budget equivalence',
        taxPolicy=dict(rate=case['assumptions']['tax'],assumedBase='EBITA before acquired amort; no pre-claimed book-amort cash deduction',assumedAcquiredAmortTaxDeduction=0,actualOperatingCashTax=None,actualTaxDeductibility=None),
        acquiredAmortBudgetPolicy='Reference amort is a gross/net budget bridge already implicit in the original model, not new actual maintenance cash or a new acquisition bill. Actual incremental maintenance beyond expensed R&D is unverified.',
        sourceCase=case['name'],sourceCaseAssumptions=case['assumptions'],revenueScale=revenue_scale,result=result,
        capital=dict(balanceDate='2026-06-30',knownNetAssetBridge=str(known_bridge),quarterExpenseProxy=str(quarter_proxy),assumedCashBuffer=str(buffer),interceptAfterBuffer=str(known_bridge-buffer),remainingU=None,currentFairValue=None,
                     identity='Old U=1100+remainingU; buffer is a research assumption, not reported legal restriction or minimum cash'),
        originalModelSHA256=sha(old_path),originalModelsChanged=False,workingBaseSelected=True,actualNormalizedEarningsVerified=False,
        historicalCashAcquisitions=cash_source['ttm']['acquisitions'],historicalCashAcquisitionDoubleDeduction=False,
        historicalPenaltyCash='140.6',TTMSettlementChargeDatedOutsideWindow=True,settlementChargeAddedBackToTTM=False,
        currentFairValue=None,companyComplete=False,goalComplete=False,
        limits=['Do not call quarterly expense annualization a disclosed full post-acquisition pro forma.',
                'SBC, expensed R&D and operating rent remain expenses; only acquired amort is reclassified.',
                '2027 book amortization is a reference presentation, not a maintenance-cash forecast.',
                'Historical acquisitions and stock consideration are not charged again after already entering balances/shares.',
                'Future acquisitions and any cash maintenance must fit the total budget; repeated historical deal size would require new funding.'])
    (ROOT/'tasks/results/p14-cdns-normalization.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    first=result['years'][0]
    print(f"{len(checks)} checks; TTM acquired amort187.084; work EBITA{working_ebita}; reference EBIT{gaap_reference}")
    print(f"First FCFF {first['fcff']:.3f}; operating value {result['conditionalOperatingValue']:.3f}; original paths unchanged")


if __name__=='__main__':main()
