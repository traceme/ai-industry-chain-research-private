"""Lasertec earnings, reinvestment and effective-distribution capital mapping.

Working assumptions and partial capital bridge only; never a current fair value.
"""
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_normalization import pair_budget
from p14_guc_normalization import add_funding_investment

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def capital_after_distribution(cash, lease_debt, rights_book_proxy, distribution, *, paid):
    """A fixed effective distribution is deducted once, paid or still payable.

    `paid` is an explicit illustration, not an inference about a real payment.
    Other post-balance flows and claim fair-value differences remain outside it.
    """
    if type(paid) is not bool:
        raise ValueError('Payment state required for the illustration')
    values = [cash, lease_debt, rights_book_proxy, distribution]
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0 for x in values):
        raise ValueError('Known finite nonnegative capital inputs required')
    local_cash = cash-distribution if paid else cash
    payable = 0 if paid else distribution
    return dict(illustrationPaid=paid,cashAfterIllustratedPayment=local_cash,distributionPayable=payable,
                knownBridge=local_cash-lease_debt-rights_book_proxy-payable)


def amounts(body, label, count, page, bindings, key):
    compact = re.sub(r'\s+', ' ', body)
    matches = list(re.finditer(label, compact))
    if len(matches) != 1:
        raise ValueError('Ambiguous source label: '+key)
    tail = compact[matches[0].end():]
    tokens = re.findall(r'\(\s*\d[\d,]*\s*\)|\d[\d,]*|--|−|(?<!\S)-(?!\S)', tail)[:count]
    if len(tokens) != count:
        raise ValueError('Missing source cells: '+key)
    values = [None if token in ['--','−','-'] else D(re.sub(r'\s+','',token).replace(',','').replace('(','-').replace(')','')) for token in tokens]
    bindings[key] = dict(pdfPage=page,labelRegex=label,excerpt=compact[matches[0].start():matches[0].end()+200],tokens=tokens,unit='million JPY')
    return values


def main():
    folder = Path('/tmp/ai-chain-p14-lasertec-normalization')
    archive = json.loads((ROOT/'tasks/results/p13-forty-ninth-batch-lasertec.json').read_text())
    checks, bindings, sources, pages = [], {}, {}, {}
    def check(name,condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
    for key in ['lt-fy','annual','agm']:
        item=dict(archive['sources'][key])
        check(key+' verified original PDF',sha(item['path'])==item['sha256'])
        pages[key]=subprocess.check_output(['pdftotext','-layout',item['path'],'-']).decode().split('\f')
        sources[key]=item
    for label,key in [('financial','lt-fy'),('agm','agm')]:
        p=folder/(label+'-jina.txt')
        text=p.read_text();sources[label+'Reader']=dict(url='https://r.jina.ai/'+sources[key]['url'],sha256=sha(p),path=str(p),accessDate='2026-10-19')
        check(label+' fresh official Reader body',len(text.encode())>2000 and sources[key]['url'] in text)
    reader=(folder/'financial-jina.txt').read_text()
    check('fresh financial current period matches','230,485' in reader and '105,259' in reader and '91,503' in reader)
    check('fresh financial capital and funding captions','Subscription rights to shares' in reader and '21,120' in reader and '31,131' in reader)
    def get(key,page,label,name):
        return amounts(pages[key][page-1],re.escape(label),2,page,bindings,key+':'+name)
    income={}
    for name,label in [('revenue','Net sales'),('cost','Cost of sales'),('grossProfit','Gross profit'),('sga','Selling, general and administrative expenses'),('ebit','Operating income')]:
        vals=get('lt-fy',11,label,name)
        check(name+' original amount columns',all(v is not None for v in vals))
        income[name]=dict(FY2025=str(vals[0]),FY2026=str(vals[1]))
    val=lambda name:D(income[name]['FY2026'])
    check('reported gross profit less SG&A agrees EBIT',val('grossProfit')-val('sga')==val('ebit'))
    check('published sales-cost precision difference retained',val('revenue')-val('cost')-val('grossProfit')==1)
    cash_labels=dict(ocf='Net cash provided by (used in) operating activities',capex='Purchase of property, plant and equipment',
                     intangible='Purchase of intangible assets',da='Depreciation and amortization',tax='Income taxes paid',
                     financeReceived='Interest and dividend income received',interestPaid='Interest paid',subtotal='Sub-total',
                     inventory='Decrease (increase) in inventories',receivables='Decrease (increase) in notes and accounts receivable-trade',
                     payables='Increase (decrease) in accounts payable-trade',advances='Increase (decrease) in advances received',
                     cfi='Net cash provided by (used in) investing activities',cff='Net cash provided by (used in) financing activities',
                     startCash='Cash and cash equivalents at beginning of period',endCash='Cash and cash equivalents at end of period',
                     deltaCash='Net increase (decrease) in cash and cash equivalents',awardChange='Increase (decrease) in provision for share awards',
                     directorAwardChange='Increase (decrease) in provision for share awards for directors')
    cash={}
    for name,label in cash_labels.items():
        # The shorter award label also prefixes the directors' row.
        pattern=re.escape(label)+(r'(?! for directors)' if name=='awardChange' else '')
        values=amounts(pages['lt-fy'][14],pattern,2,15,bindings,'cash:'+name)
        cash[name]=dict(FY2025=str(values[0]) if values[0] is not None else None,FY2026=str(values[1]) if values[1] is not None else None)
    cv=lambda name:D(cash[name]['FY2026'])
    check('interest dash remains unknown',cash['interestPaid']['FY2026'] is None)
    known_residual=cv('ocf')-(cv('subtotal')+cv('financeReceived')+cv('tax'))
    check('OCF known-cell precision residual1 not interest inferred',known_residual==1)
    check('annual cash balance movement',cv('startCash')+cv('deltaCash')==cv('endCash'))
    check('annual total cash bridge with FX1940',cv('ocf')+cv('cfi')+cv('cff')+D('1940')==cv('deltaCash'))
    cash_after_investment=cv('ocf')+cv('capex')+cv('intangible')
    before_tax_other=cash_after_investment-cv('tax')-cv('financeReceived')
    check('cash after fixed and intangible46749',cash_after_investment==D('46749'))
    check('before operating tax and other adjustments89952',before_tax_other==D('89952'))
    check('advance drain21120 remains in historical cash',cv('advances')==D('-21120'))
    balances={}
    for name,page,label in [('cash',9,'Cash and deposits'),('receivables',9,'Notes and accounts receivable-trade, and'),
                            ('wip',9,'Work in process'),('materials',9,'Raw materials and supplies'),
                            ('payables',10,'Accounts payable-trade'),('advances',10,'Advances received'),
                            ('deferredRevenue',10,'Deferred revenue'),('rights',10,'Subscription rights to shares'),
                            ('awards',10,'Provision for share awards'),('directorAwards',10,'Provision for share awards for directors')]:
        pattern=re.escape(label)+(r'(?! for directors)' if name=='awards' else '')
        vals=amounts(pages['lt-fy'][page-1],pattern,2,page,bindings,'balance:'+name)
        balances[name]=dict(FY2025=str(vals[0]) if vals[0] is not None else None,FY2026=str(vals[1]) if vals[1] is not None else None)
    bv=lambda name:D(balances[name]['FY2026'])
    inventory=bv('wip')+bv('materials')
    funding_stock=inventory+bv('receivables')-bv('payables')-bv('advances')-bv('deferredRevenue')
    check('inventory167791 and selected funding stock130142',inventory==D('167791') and funding_stock==D('130142'))
    annual70=re.sub(r'\s+','',pages['annual'][69])
    annual22=re.sub(r'\s+','',pages['annual'][21])
    check('R&D16292 already in SG&A','研究開発費11,67716,292' in annual70 and '研究開発費は全て一般管理費に含まれております' in annual70)
    check('reported equipment investment2361','設備投資金額は2,361百万円' in annual22)
    check('no significant new facility plan at fiscal close','当連結会計年度末現在において重要な設備の新設、除却等の計画はありません' in annual22)
    check('inventory write-down5019 not added back','2,119百万円5,019百万円' in annual70)
    annual73=re.sub(r'\s+','',unicodedata.normalize('NFKC',pages['annual'][72]))
    agm=re.sub(r'\s+','',unicodedata.normalize('NFKC',pages['agm'][0]))
    fresh_agm=re.sub(r'\s+','',unicodedata.normalize('NFKC',(folder/'agm-jina.txt').read_text()))
    check('distribution amount and effective date','17,657' in annual73 and '197' in annual73 and '2026年9月28日' in annual73)
    check('AGM original proposal approved197',all('原案どおり承認可決' in t and '197円' in t for t in [agm,fresh_agm]))
    check('directors RSU cash/share method approved',all('金銭の支給または当社普通株式の交付' in t for t in [agm,fresh_agm]))
    check('rights21 and awards2551 separately tracked',bv('rights')==21 and bv('awards')+bv('directorAwards')==2551)
    original_path=ROOT/'tasks/results/p14-priority-conditional-dcf.json'
    original=json.loads(original_path.read_text())['companies']['Lasertec'];base=original['cases'][1]
    check('consolidated original EBIT105259',original['baseEBIT']==float(val('ebit'))==105259)
    working_revenue,gross_margin=D('250000'),D('.55')
    ebit=working_revenue*gross_margin-val('sga')
    check('working EBIT106280',ebit==D('106280'))
    scale=working_revenue/val('revenue')
    result=pair_budget(base,float(ebit)/original['baseEBIT'],float(scale))
    for row in result['years']:
        row['discountFactor']=1/(1+base['assumptions']['wacc'])**row['year']
    stressed=add_funding_investment(result,{1:float(-cv('advances'))})
    check('funding stress discounted once19200',math.isclose(result['conditionalOperatingValue']-stressed['conditionalOperatingValue'],19200,abs_tol=1e-8))
    first_wc=funding_stock/val('revenue')*working_revenue*D('.10')
    first_da=cv('da')*scale*D('1.10')
    first_gross=D(str(result['years'][0]['netReinvestment']))+first_da
    check('gross and net budget cash identity',abs(D(str(result['years'][0]['nopat']))+first_da-first_gross-D(str(result['years'][0]['fcff'])))<D('.00000001'))
    paid=capital_after_distribution(float(bv('cash')),147,21,17657,paid=True)
    unpaid=capital_after_distribution(float(bv('cash')),147,21,17657,paid=False)
    check('paid and unpaid same partial capital73678',paid['knownBridge']==unpaid['knownBridge']==73678)
    check('capital reclassification from U17678',original['bridge']['knownNetAssetBridge']-paid['knownBridge']==17678)
    artifact=dict(date='2026-10-19',unit='million JPY',sources=sources,bindings=bindings,checks=checks,checksPassed=len(checks),income=income,cash=cash,balances=balances,
        historicalCash=dict(cashAfterFixedIntangible=str(cash_after_investment),cashBeforeOperatingTaxAndOtherAdjustments=str(before_tax_other),actualOperatingCashTax=None,
                            actualFinancingInterestPaid=None,knownReportedCellResidual=str(known_residual),cashCapex='1791',reportedEquipmentInvestment='2361',reportedDA='4674',newFinancingLeaseInvestment=None),
        funding=dict(inventory=str(inventory),selectedBookFundingStock=str(funding_stock),selectedScope='Inventory+gross trade/contract receivables-trade payables-advances-deferred revenue;not full invested capital or actual customer receipts',
                     assumedFirstYearFundingIncrease=str(first_wc),assumedFirstYearDAReplacement=str(first_da),firstYearGrossInvestmentBudget=str(first_gross),otherNetBudgetAfterSelectedWC=str(D(str(result['years'][0]['netReinvestment']))-first_wc)),
        chosenWorkingBase=dict(revenue=str(working_revenue),grossMargin=str(gross_margin),sga=income['sga']['FY2026'],rdAlreadyInSga='16292',workingEBIT=str(ebit)),
        originalCase=base['name'],originalAssumptions=base['assumptions'],revenueScale=float(scale),result=result,
        fundingStress=dict(extraInvestment='21120',year=1,reference='A further mismatch of the same magnitude as FY2026 advance drain,beyond original total budget;not charging past cash twice',result=stressed),
        capital=dict(juneKnownBridge=original['bridge']['knownNetAssetBridge'],optionBookProxy=21,effectiveDistribution=17657,distributionEffectiveDate='2026-09-28',
                     paidIllustration=paid,unpaidIllustration=unpaid,partialKnownBridgeAfterDistribution=73678,oldUIdentity='oldU=17678+newU',
                     actualDistributionPayment=None,actualCurrentCash=None,newU=None,currentFairValue=None,shareAwardProvisionBook='2551',
                     limits='Partial post-distribution bridge only;not latest cash or full EV. Remaining award settlement/dilution,option fair-value differences and all other post-June flows stay in U.'),
        originalModelSHA256=sha(original_path),originalModelsChanged=False,workingBaseSelected=True,actualNormalizedEarningsVerified=False,actualProductCash=None,companyComplete=False,goalComplete=False,
        limits=['R&D and recurring award expense remain in earnings;cash provision movements are not full economic SBC expense.',
                'Replacement equal to scaled D&A and constant selected funding ratios are explicit working assumptions,not actual maintenance needs.',
                'Original total net budget already covers fixed/intangible/qualifying leases,WC and related needs;do not add the same historical cash or commitments again.',
                'Paid/unpaid distribution are equivalent capital illustrations;no bank payment or latest balances inferred.',
                'Rights book proxy and future economic dilution require consistent residual U;share awards not blindly classified as extra debt.',
                'No market quote,date refresh,product acceptance or complete valuation inferred.'])
    (ROOT/'tasks/results/p14-lasertec-normalization.json').write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'tasks/results/p14-lasertec-normalization-source-check.json').write_text(json.dumps(dict(date='2026-10-19',passed=len(checks),checks=checks,sources=sources),ensure_ascii=False,indent=2)+'\n')
    print(len(checks),'source/cash/capital checks passed')
    for title,case in [('paired',result),('funding stress',stressed)]:
        print(title,*[round(v,3) for v in [case['years'][0]['netReinvestment'],case['years'][0]['fcff'],case['conditionalOperatingValue']]])
    print('partial capital after approved effective distribution',paid['knownBridge'])


if __name__ == '__main__':
    main()
