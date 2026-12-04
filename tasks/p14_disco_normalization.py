"""DISCO: annual cash, capital-use evidence and one normalization comparison."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from p14_besi_normalization import pair_budget
from p14_priority_conditional_dcf import row

ROOT=Path(__file__).resolve().parents[1]


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def remaining_project(total,paid):
    total,paid=D(str(total)),D(str(paid))
    if not all(x.is_finite() for x in [total,paid]) or min(total,paid)<0 or paid>total:
        raise ValueError('Invalid planned project amounts')
    return total-paid


def cash_before_operating_tax(ocf,tax_paid,financial_receipts,subsidies,investment):
    # Taxes are already in OCF. Replace rather than double-deduct them.
    return D(str(ocf))+D(str(tax_paid))-D(str(financial_receipts))-D(str(subsidies))-D(str(investment))


def capital_decomposition(known_bridge,chosen_buffer,residual=None):
    known,buffer=D(str(known_bridge)),D(str(chosen_buffer))
    if not known.is_finite() or not buffer.is_finite() or buffer<0:
        raise ValueError('Invalid capital assumptions')
    intercept=known-buffer
    return dict(knownBridge=str(known),assumedOperatingCashBuffer=str(buffer),
                interceptAfterBuffer=str(intercept),remainingU=residual,
                conditionalNetAssets=None if residual is None else str(intercept-D(str(residual))))


def main():
    import fitz
    archive_file=ROOT/'tasks/results/p13-fifty-fifth-batch-disco.json'
    archive=json.loads(archive_file.read_text())
    sources={}; pages={}; flat={}; checks=[]; bindings={}
    def check(name,condition):
        assert condition,name
        checks.append(name)
    for key in ['fy25','fy23','q126','fs87']:
        s=dict(archive['sources'][key]);p=Path(s['path'])
        check(key+' archived official original fingerprint',sha(p)==s['sha256'])
        sources[key]=s;pages[key]=subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode().split('\f')
        flat[key]={i+1:re.sub(r'\s+',' ',page.get_text()) for i,page in enumerate(fitz.open(p))}
        s.update(reviewDate='2026-10-19',freshBinaryDownload=False)
    def get(key,page,label):
        values,binding=row(pages[key],page,label,columns=2)
        bindings[f'{key}:{page}:{label}']=binding
        return list(map(lambda x:D(str(x)),values))
    raw={}
    labels={'revenue':'Net sales','sga':'Selling, general and administrative expenses','grossProfit':'Gross profit'}
    for k,label in labels.items():
        a=get('fy25',7,label);q=get('q126',4,label)
        raw[k]=dict(FY2024=str(a[0]),FY2025=str(a[1]),H1='not used',Q1Prior=str(q[0]),Q1Current=str(q[1]),TTM=str(a[1]+q[1]-q[0]))
    a=get('fy25',7,'Operating profit');q=get('q126',4,'Operating income')
    raw['ebit']=dict(FY2024=str(a[0]),FY2025=str(a[1]),Q1Prior=str(q[0]),Q1Current=str(q[1]),TTM=str(a[1]+q[1]-q[0]))
    check('reported TTM EBIT, not table-forced profit',D(raw['ebit']['TTM'])==D('199542'))
    check('TTM revenue',D(raw['revenue']['TTM'])==D('461283'))
    check('TTM SG&A retained',D(raw['sga']['TTM'])==D('127216'))
    residual=D(raw['ebit']['TTM'])-(D(raw['grossProfit']['TTM'])-D(raw['sga']['TTM']))
    cash={}
    for k,label in [('ocf','Net cash provided by (used in) operating activities'),('subtotal','Subtotal'),
                    ('subsidies','Subsidies received'),('financialReceipts','Interest and dividends received'),
                    ('taxPaid','Income taxes refund (paid)'),('ppe','Purchase of property, plant and equipment'),
                    ('demolition','Payments for demolition of non-current assets'),('intangibles','Purchase of intangible assets')]:
        v=get('fy25',8,label)[1]
        cash[k]=abs(v) if k in ['taxPaid','ppe','demolition','intangibles'] else v
    check('cash subtotal to OCF',cash['subtotal']+cash['subsidies']+cash['financialReceipts']-cash['taxPaid']==cash['ocf'])
    investment=sum(cash[k] for k in ['ppe','demolition','intangibles'])
    cash['allIdentifiedInvestment']=investment
    cash['afterIdentifiedInvestment']=cash['ocf']-investment
    cash['beforeOperatingTaxAndOtherAdjustment']=cash_before_operating_tax(cash['ocf'],cash['taxPaid'],cash['financialReceipts'],cash['subsidies'],investment)
    check('identified annual cash97.745bn',cash['afterIdentifiedInvestment']==D('97745'))
    check('cash tax replacement basis151.878bn',cash['beforeOperatingTaxAndOtherAdjustment']==D('151878'))
    fp=flat['fs87']
    for name,text,page in [('operating funds','運転資金728億円',31),('expansion funds','設備拡張資金164億円',31),
                           ('technology reserve','技術購入予備費320億円',31),('tax and dividend funds','配当の支払い等349億円',31),
                           ('Haneda plan','12,800 4,515',35),('Gohara plan','35,900 12,873',35),
                           ('business continuity purpose','事業継続の対応力強化',35),('cash/deposit reconciliation','284,575',94),
                           ('term deposits over3months','100,000',94),('annual maturity within1year','284,575',96),
                           ('research costs within SG&A','研究開発費 31,696 34,156',90)]:
        check(name+' original page',text in fp[page])
    check('no legal-lock inference from cash-equivalent boundary','預入期間が３か月を超える定期預金' in fp[94])
    check('one-year maturity column inspected','１年以内' in fp[96])
    check('investment basis not cash acquisition amount','32,708' in fp[34] and '10,312' in fp[34] and '3,632' in fp[34])
    funds=dict(operating=D('72800'),expansion=D('16400'),technology=D('32000'),taxAndDividends=D('34900'))
    total_funds=sum(funds.values())
    projects=[dict(name='Haneda R&D',total=12800,paid=4515,remaining=str(remaining_project(12800,4515)),plannedCompletion='2027-12'),
              dict(name='Gohara factory',total=35900,paid=12873,remaining=str(remaining_project(35900,12873)),plannedCompletion='2028-04')]
    check('planned remaining31.312bn',sum(D(x['remaining']) for x in projects)==D('31312'))
    check('management funding156.1bn',total_funds==D('156100'))
    prior_file=ROOT/'tasks/results/p14-priority-conditional-dcf.json'
    prior=json.loads(prior_file.read_text())['companies']['DISCO']
    case=next(c for c in prior['cases'] if c['name']=='B 持续增长')
    # Current expense level is retained. Rent/R&D/SBC policies are not changed.
    chosen_revenue=D('400000');chosen_margin=D('.70');chosen_sga=D(raw['sga']['TTM'])
    chosen_ebit=chosen_revenue*chosen_margin-chosen_sga
    profit_scale=float(chosen_ebit)/prior['baseEBIT']
    sales_scale=float(chosen_revenue/D(raw['revenue']['TTM']))
    paired=pair_budget(case,profit_scale,sales_scale)
    buffer=D('65000')
    proxy=(D(raw['revenue']['FY2025'])-D(raw['ebit']['FY2025']))/4
    capital=capital_decomposition(prior['bridge']['knownNetAssetBridge'],buffer)
    check('working earnings152.784bn',chosen_ebit==D('152784'))
    check('capital decomposition217.343bn',D(capital['interceptAfterBuffer'])==D('217343'))
    result=dict(date='2026-10-19',unit='million JPY unless rates',sources=sources,bindings=bindings,
        sourceAndAccountingChecks=checks,checksPassed=len(checks),
        acquisition=dict(directDownload='curl exit28; incomplete file not used',jina='curl exit28; empty body not used',
                         fallback='Official PDF opened successfully by web tool; online funding,project and maturity paragraphs match archived original',
                         archivedFingerprintVerified=True,currentOnlinePrimaryTextRead=True,newReportingPeriod=False,newMarketQuote=False),
        rawIncome=raw,sourceIncomeResidualMillion=str(residual),annualCash={k:str(v) for k,v in cash.items()},
        annualCashScope='FY2025 ended2026-03-31; not JuneTTM. Subsidy exclusion is a research convention. Operating tax and other adjustments not fabricated.',
        cashOperatingTax=None,cashOtherAdjustment=None,actualFCFF=None,
        managementFundsAsOf='2026-03-31',managementFunds={k:str(v) for k,v in funds.items()},managementFundsTotal=str(total_funds),
        projectsAsOf='2026-03-31',projects=projects,remainingProjectTotal='31312',projectAnnualPaymentSchedule=None,
        depositsAsOf='2026-03-31',cashAndDepositsMarch='284575',depositsOverThreeMonths='100000',cashEquivalentsMarch='184575',
        annualMaturitySchedule='Cash/deposits284575 shown within1year; term exclusion is not legal restriction',juneDepositSplit=None,
        chosenWorkingBase=dict(revenue=str(chosen_revenue),grossMargin=str(chosen_margin),sga=str(chosen_sga),ebit=str(chosen_ebit)),
        sourceCase=case['name'],sourceCaseAssumptions=case['assumptions'],originalModelSHA256=sha(prior_file),
        scale=dict(profit=profit_scale,revenue=sales_scale),paired=paired,
        capital=dict(**capital,operatingExpenseQuarterProxy=str(proxy),balanceDate=prior['bridge']['balanceDate'],
                     caveat='65bn is a chosen initial liquidity buffer, not a legally restricted or company-declared cash amount. Old U=65000+remainingU. Future buffer growth belongs in investment budget.'),
        conditionalEquityBeforeRemainingU=paired['conditionalOperatingValue']+float(capital['interceptAfterBuffer']),
        originalModelValuesChanged=False,workingBaseSelected=True,actualNormalizedEbitVerified=False,
        currentFairValue=None,companyComplete=False,goalComplete=False,
        codeHashes={str(p.relative_to(ROOT)):sha(p) for p in [Path(__file__),ROOT/'tasks/p14_besi_normalization.py']},
        boundaries=['Management funding uses are not all legal debt or minimum cash.',
                    'Do not deduct projects/tax/dividends both in DCF and again as capital reserves.',
                    'Project plan/paid amounts are March snapshots, not October completion or unconditional commitments.',
                    'Operating rents stay expensed; do not add operating lease commitments as debt without changing cash model.',
                    'Product/tool revenue proportions do not identify independent profit or cash.'])
    (ROOT/'tasks/results/p14-disco-normalization.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(checks)} checks; management funds156.1bn; projects31.312bn; working EBIT{chosen_ebit/1000}bn')
    print(f"Paired operating value {paired['conditionalOperatingValue']/1000:.3f}bn; first investment {paired['years'][0]['netReinvestment']/1000:.3f}bn; FCFF {paired['years'][0]['fcff']/1000:.3f}bn")


if __name__=='__main__':main()
