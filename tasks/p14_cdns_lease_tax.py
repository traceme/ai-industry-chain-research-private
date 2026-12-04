"""Reconcile CDNS lease/tax flows and disclosed June debt fair values."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD = Path('/tmp/ai-chain-p14-cdns-lease-tax')
DATE = '2026-10-19'


def decimal(value):
    result = D(str(value))
    if not result.is_finite():
        raise ValueError('Nonfinite amount')
    return result


def ttm(annual, current_half, prior_half):
    return decimal(annual)+decimal(current_half)-decimal(prior_half)


def known_capital_intercept(cash, debt, lease_method='expense', total_lease=None):
    if cash is None or debt is None:
        return None
    result=decimal(cash)-decimal(debt)
    if lease_method=='expense':
        return result
    if lease_method!='debt':
        raise ValueError('Unknown lease convention')
    return None if total_lease is None else result-decimal(total_lease)


def complete_equity_value(operating_value, known_intercept, unresolved_u):
    if any(x is None for x in (operating_value,known_intercept,unresolved_u)):
        return None
    return decimal(operating_value)+decimal(known_intercept)-decimal(unresolved_u)


def replace_lease_adjustment(base, observed, normalized):
    # Observed combined ROU/liability adjustment is ALREADY in OCF. Replace, never add twice.
    if any(x is None for x in (base,observed,normalized)):
        return None
    return decimal(base)-decimal(observed)+decimal(normalized)


def tax_diagnostic(provision, deferred, paid):
    p,d,c=map(decimal,(provision,deferred,paid))
    current=p-d
    return dict(provision=p,deferred=d,provisionLessDeferredAdjustment=current,cashPaid=c,
                provisionLessCash=p-c,cashLessProvisionMinusDeferred=c-current,
                inferredCurrentTaxExpense=None, normalizedOperatingCashTax=None)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    sources={}
    for key,period,published,url in [
        ('annual','2025-12-31','2026-02-19','https://www.sec.gov/Archives/edgar/data/813672/000081367226000016/cdns-20251231.htm'),
        ('half','2026-06-30','2026-07-29','https://www.sec.gov/Archives/edgar/data/813672/000081367226000092/cdns-20260630.htm'),
    ]:
        path=DOWNLOAD/f'{key}.txt'
        sources[key]=dict(url=url,path=str(path),sha256=sha(path),periodEnd=period,
                          publicationDate=published,reviewDate=DATE,
                          method='Fresh agent-reach/Jina HTTP200; official SEC page crosscheck',
                          independence='发行人一手；跨期/镜像不计独立来源')
    texts={k:' '.join(Path(v['path']).read_text().split()) for k,v in sources.items()}
    checks,bindings=[],{}

    def check(label,condition):
        assert condition,label
        checks.append(label)

    token=r'\(?-?\d[\d,]*(?:\.\d+)?\)?|—'
    def row(key,label,count,expected_first=None):
        found=[]
        for m in re.finditer(re.escape(label),texts[key],re.I):
            match=re.match(r'[\s$]*((?:(?:'+token+r')[\s$]*){'+str(count)+r'})',texts[key][m.end():])
            if match:
                tokens=re.findall(token,match[1])
                values=[D(0) if v=='—' else D(v.replace(',','').replace('(','-').replace(')',''))/1000 for v in tokens]
                if expected_first is None or values[0]==decimal(expected_first):
                    found.append((tokens,values))
        assert found,(key,label)
        tokens,values=found[0]
        bindings[key+':'+label]=dict(label=label,sourceTokens=tokens,values=values)
        return values

    labels={
        'netIncome':'Net income', 'da':'Depreciation and amortization',
        'sbc':'Stock-based compensation', 'investmentGain':'Gain on divestitures and investments, net',
        'deferredTax':'Deferred income taxes',
        'leaseAdjustment':'ROU asset amortization and change in operating lease liabilities',
        'otherNoncash':'Other non-cash items', 'ocf':'Net cash provided by operating activities',
        'cashInterest':'Cash paid for interest',
    }
    annual_first={'netIncome':'1108.888','da':'227.828','sbc':'455.175',
                  'investmentGain':'-69.089','deferredTax':'66.048','leaseAdjustment':'6.016',
                  'otherNoncash':'7.166','ocf':'1728.781','cashInterest':'111.951'}
    raw={}
    for field,label in labels.items():
        a=row('annual',label,3,annual_first[field])
        h=row('half',label,2, '702.736' if field=='netIncome' else None)
        raw[field]=[a[0],h[1],h[0],ttm(a[0],h[0],h[1])]
    wc_labels=['Receivables','Inventories','Prepaid expenses and other','Other assets',
               'Accounts payable and accrued liabilities','Deferred revenue','Other long-term liabilities']
    # These labels also occur in stock tables; restrict to the cash-flow statement for extraction.
    original_texts=dict(texts)
    for key in texts:
        starts=[m.start() for m in re.finditer('STATEMENTS OF CASH FLOWS',texts[key])]
        chosen=next(pos for pos in starts if 'Net cash provided by operating activities' in texts[key][pos:pos+9000])
        texts[key]=texts[key][chosen:chosen+9000]
    working=[]
    for label in wc_labels:
        a=row('annual',label,3)[0];h=row('half',label,2)
        working.append([a,h[1],h[0],ttm(a,h[0],h[1])])
    raw['workingCash']=[sum(x[i] for x in working) for i in range(4)]
    texts=original_texts
    for i,name in enumerate(['FY2025','H12025','H12026','TTM202606']):
        actual=sum(raw[k][i] for k in ['netIncome','da','sbc','investmentGain','deferredTax',
                                      'leaseAdjustment','otherNoncash','workingCash'])
        check(name+' complete OCF bridge', actual==raw['ocf'][i])
    cash=json.loads((ROOT/'tasks/results/p14-cdns-capital-cash.json').read_text())
    check('TTM OCF matches original capital-cash bridge', raw['ocf'][3]==decimal(cash['ttm']['ocf']))
    check('TTM paid interest matches prior source',raw['cashInterest'][3]==decimal(cash['ttm']['cashInterest']))
    check('TTM lease adjustment',raw['leaseAdjustment'][3]==D('4.459'))
    cash_tax_half=row('half','Cash paid for income taxes, net',2)
    # Bind total within the explicit ASU 2023-09 cash-tax table, not an unrelated Total row.
    tax_section=texts['annual'].split('Cash Taxes Paid',1)[1][:1300]
    tax_match=re.search(r'Total\s*\$?\s*([\d,]+)',tax_section)
    assert tax_match
    a_tax=[decimal(tax_match[1].replace(',',''))/1000]
    check('FY2025 cash tax source total',a_tax[0]==D('247.367'))
    bindings['annual:cashTax']=dict(section='Cash Taxes Paid',sourceTokens=[tax_match[1]],values=a_tax)
    raw['cashTax']=[a_tax[0],cash_tax_half[1],cash_tax_half[0],ttm(a_tax[0],cash_tax_half[0],cash_tax_half[1])]
    annual_provision=row('annual','Total provision for income taxes',3,'413.155')[0]
    h_provision=row('half','Provision for income taxes',4,'143.158')
    raw['taxProvision']=[annual_provision,h_provision[3],h_provision[2],ttm(annual_provision,h_provision[2],h_provision[3])]
    tax=tax_diagnostic(raw['taxProvision'][3],raw['deferredTax'][3],raw['cashTax'][3])
    check('TTM cash tax matches prior source',tax['cashPaid']==decimal(cash['ttm']['cashTax']))
    check('Tax provision/deferred/payment diagnostic',tax['provisionLessDeferredAdjustment']==D('307.091') and tax['cashLessProvisionMinusDeferred']==D('119.213'))
    lease_history={}
    for key,label in [('expense','Operating lease expense'),('liabilityMeasurementCash','Cash paid for amounts included in the measurement of operating lease liabilities'),('newROU','ROU assets obtained in exchange for operating lease obligations')]:
        lease_history[key]=row('annual',label,3)
    check('Lease cost vs measurement payment scope differs',lease_history['expense'][0]==D('70.846') and lease_history['liabilityMeasurementCash'][0]==D('55.244'))
    debt=[]
    for year,principal,book in [(2027,500,'498.512'),(2029,1000,'993.244'),(2034,1000,'990.444')]:
        pattern=rf'As of June 30, 2026, the fair value of the {year} Notes was \$?\s*([\d.]+)\s*million'
        match=re.search(pattern,texts['half']);assert match,year
        fair=decimal(match[1])
        table=row('half',f'{year} Notes',6,principal)
        check(str(year)+' book debt source',table[2]==decimal(book))
        debt.append(dict(year=year,principal=decimal(principal),book=decimal(book),fair=fair,
                         fairLessPrincipal=fair-decimal(principal)))
    fair=sum(x['fair'] for x in debt);principal=sum(x['principal'] for x in debt)
    book=sum(x['book'] for x in debt)
    check('Three fair values source sum',fair==D('2468.0'))
    check('Debt book value independent source sum',book==D('2482.200'))
    cash_balance=decimal('1440.443')
    check('Cash balance source',row('half','Cash and cash equivalents',2,'1440.443')[0]==cash_balance)
    known=known_capital_intercept(cash_balance,fair)
    old=known_capital_intercept(cash_balance,principal)
    check('Fair debt replaces principal once',known-old==D('32.000'))
    check('Unknown current lease does not gate expense convention',known_capital_intercept(cash_balance,fair,'expense',None)==known)
    check('Debt convention still needs total lease',known_capital_intercept(cash_balance,fair,'debt',None) is None)
    check('Unknown U still prevents point equity value',complete_equity_value(10000,known,None) is None)
    base=decimal(cash['conditionalCashBridge']['pretaxBeforeInterestReceipts'])
    check('Observed lease net adjustment already in base',replace_lease_adjustment(base,D('4.459'),D('4.459'))==base)
    check('Unknown normal lease cash adjustment remains unknown',replace_lease_adjustment(base,D('4.459'),None) is None)
    half_tax_guidance=bool(re.search(r'fiscal 2026 effective tax rate will be approximately 26%',texts['half']))
    check('Book ETR guidance source distinguished',half_tax_guidance)
    result=dict(date=DATE,period='TTM ended 2026-06-30; capital at June 30',unit='million USD',
                sources=sources,bindings=bindings,raw=raw,workingRows=working,
                leaseHistory=lease_history,taxDiagnostic=tax,debt=debt,
                capital=dict(balanceDate='2026-06-30',cash=cash_balance,principal=principal,
                             book=book,debtFairValueRounded=fair,fairRoundingTolerance=D('.15'),
                             previousPrincipalIntercept=old,knownFairDebtIntercept=known,
                             changeFromPrincipal=known-old,leaseConvention='expense',U=None,currentEquityValue=None,
                             unknownU='required/unavailable cash + other claims - nonoperating assets + all post-June changes, including later debt fair-value changes'),
                conditionalCash=dict(existingBase=base,observedLeaseAdjustment=D('4.459'),
                                     normalizedLeaseAdjustment=None,actualCashInterestReceived=None,
                                     normalOperatingTax=None,normalFCFF=None),
                guidance=dict(asOf='2026-07-29 disclosure',reportedFY2026ETRPercent=26,
                              normalizedOperatingCashTaxRate=None),
                checks=checks,companyComplete=False,coreComplete=False,goalComplete=False)
    (ROOT/'tasks/results/p14-cdns-lease-tax.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,
        default=lambda v:str(v) if isinstance(v,D) else v)+'\n')
    print(f'{len(checks)} source/cash/capital checks; lease net 4.459; June debt fair 2468.0; capital bridge improves32, U remains unknown')


if __name__=='__main__':main()
