"""Finite asset-cash windows with explicit unknown normalization and residual value."""
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'


def cash_window(base_cash, years, rate, shock=False):
    if not isinstance(years, int) or years < 1 or years > 100:
        raise ValueError('Invalid cash horizon')
    if not all(math.isfinite(x) for x in [base_cash, rate]) or rate < 0:
        raise ValueError('Invalid cash input')
    rows = []
    for year in range(1, years+1):
        multiplier = (.70 if year == 1 else .85 if year == 2 else 1.0) if shock else 1.0
        discount = (1+rate)**-year
        rows.append(dict(year=year, operatingMultiplier=multiplier,
                         cashCoefficient=multiplier*discount,
                         assignmentCoefficient=discount))
    coefficient = sum(r['cashCoefficient'] for r in rows)
    return dict(horizon=years, discountRate=rate, shock=shock, rows=rows,
                cashCoefficient=coefficient, knownCashTerm=base_cash*coefficient,
                valueChangePer100AnnualCash=100*coefficient,
                terminalCoefficient=(1+rate)**-years, baseCash=base_cash,
                normalizedAnnualAdjustments=None, terminalNetValue=None,
                assignedCashSchedule=None, actualCurrentOperatingValue=None)


def evaluate_complete_window(window, deltas, terminal_net_value, assigned_cash):
    """Return no numeric value while any required cash or residual input is unknown."""
    if deltas is None or terminal_net_value is None or assigned_cash is None:
        return None
    n = window['horizon']
    if len(deltas) != n or len(assigned_cash) != n:
        raise ValueError('Cash schedule does not match horizon')
    values = [terminal_net_value]+list(deltas)+list(assigned_cash)
    if any(x is None for x in values):
        return None
    if not all(math.isfinite(x) for x in values):
        raise ValueError('Nonfinite schedule')
    return sum((window['baseCash']+delta)*row['cashCoefficient']
               - assigned*row['assignmentCoefficient']
               for row, delta, assigned in zip(window['rows'], deltas, assigned_cash)) \
        + terminal_net_value*window['terminalCoefficient']


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    names = {'CEG':'p13-fifty-ninth-batch-ceg','NRG':'p13-sixty-second-batch-nrg',
             'TLN':'p13-sixty-first-batch-tln','VST':'p13-sixtieth-batch-vst'}
    archives = {k:json.loads((ROOT/f'tasks/results/{v}.json').read_text()) for k,v in names.items()}
    sources, texts, bindings = {}, {}, {}
    for company, archive in archives.items():
        for key in ['FY25','H126']:
            item = dict(archive['sources'][key]);assert sha(item['path']) == item['sha256']
            item.update(reviewDate=DATE, archiveBodyRetained=True,
                        currentAccess=('Official H1 SEC page opened online; Jina H1 refresh returned HTTP 403'
                                       if key=='H126' else 'Archived annual original rechecked; no fresh annual body claimed'))
            sources[company+':'+key]=item
            texts[company+':'+key]=' '.join(Path(item['path']).read_text().split())
    for company, keys in [('TLN',['ASR']),('VST',['notes','underwriting','redemption'])]:
        for key in keys:
            item=dict(archives[company]['sources'][key]);assert sha(item['path']) == item['sha256']
            item['reviewDate']=DATE;sources[company+':'+key]=item
            texts[company+':'+key]=' '.join(Path(item['path']).read_text().split())
    dividend_archive=json.loads((ROOT/'tasks/results/p13-eighty-fifth-batch-vst.json').read_text())
    item=dict(dividend_archive['sources']['dividend']);assert sha(item['path'])==item['sha256']
    sources['VST:dividend']=item;texts['VST:dividend']=' '.join(Path(item['path']).read_text().split())

    def row(key, label, count, expected_first=None):
        number=r'\(?-?\d[\d,]*(?:\.\d+)?\)?|—'
        found=[];body=texts[key]
        for m in re.finditer(re.escape(label),body,re.I):
            run=re.match(r'[\s$]*((?:(?:'+number+r')[\s$]*){'+str(count)+r'})',body[m.end():])
            if run:
                tokens=re.findall(number,run[1])
                values=[0.0 if t=='—' else float(t.replace(',','').replace('(','-').replace(')','')) for t in tokens]
                if expected_first is None or values[0]==expected_first:
                    found.append((tokens,values,body[max(0,m.start()-35):m.end()+len(run[0])+75]))
        assert found,(key,label)
        tokens,values,excerpt=found[0]
        bindings[key+':'+label]=dict(tokens=tokens,valuesMillionUSD=values,excerpt=excerpt)
        return values

    cash={}
    for ticker in names:
        a=ticker+':FY25';h=ticker+':H126'
        if ticker=='CEG':
            ocf_a=row(a,'Net cash flows provided by (used in) operating activities',3,4237)[0]
            ocf_h=row(h,'Net cash flows provided by (used in) operating activities',2,1553)
            cap_a=-row(a,'Capital expenditures',3,-2949)[0]
            cap_h=[-x for x in row(h,'Capital expenditures',2,-2521)]
        elif ticker=='NRG':
            ocf_a=row(a,'Cash provided by operating activities',3,1913)[0]
            ocf_h=row(h,'Cash provided by operating activities',2,948)
            cap_a=-row(a,'Capital expenditures',3,-1147)[0]
            cap_h=[-x for x in row(h,'Capital expenditures',2,-655)]
        elif ticker=='TLN':
            ocf_a=row(a,'Net cash provided by (used in) operating activities',4,704)[0]
            ocf_h=row(h,'Net cash provided by (used in) operating activities',2,27)
            cap_a=-row(a,'Property, plant and equipment expenditures (Note 7)',4,-98)[0]-row(a,'Nuclear fuel expenditures (Note 7)',4,-108)[0]
            ppe=row(h,'Property, plant and equipment expenditures (Note 7)',2,-181)
            fuel=row(h,'Nuclear fuel expenditures (Note 7)',2,-66)
            cap_h=[-p-f for p,f in zip(ppe,fuel)]
        else:
            ocf_a=row(a,'Cash provided by operating activities',3,4070)[0]
            ocf_h=row(h,'Cash provided by operating activities',2,2222)
            label='Capital expenditures, including nuclear fuel purchases and LTSA prepayments'
            cap_a=-row(a,label,3,-2752)[0]
            cap_h=[-x for x in row(h,label,2,-1572)]
        ocf=ocf_a+ocf_h[0]-ocf_h[1];cap=cap_a+cap_h[0]-cap_h[1]
        environmental=0.0
        if ticker=='NRG':
            env_a=-row(a,'Net purchases of emissions allowances',3,-1)[0]
            purchases=row(h,'Purchases of emissions allowances',2,-41)
            sales=row(h,'Sales of emissions allowances',2,44)
            environmental=env_a+(-purchases[0]-sales[0])-(-purchases[1]-sales[1])
        if ticker=='VST':
            purchases_a=-row(a,'Purchases of environmental allowances',3,-1189)[0]
            sales_a=row(a,'Proceeds from sales of environmental allowances',3,275)[0]
            purchases_h=row(h,'Purchases of environmental allowances',2,-201)
            sales_h=row(h,'Proceeds from sales of environmental allowances',2,128)
            environmental=purchases_a-sales_a+(-purchases_h[0]-sales_h[0])-(-purchases_h[1]-sales_h[1])
        cash[ticker]=dict(annualOCF=ocf_a,currentHalfOCF=ocf_h[0],priorHalfOCF=ocf_h[1],
            annualCapex=cap_a,currentHalfCapex=cap_h[0],priorHalfCapex=cap_h[1],
            ttmOCF=ocf,ttmCapex=cap,ttmEnvironmentalNetCash=environmental,
            knownCashAnchor=ocf-cap-environmental)

    # CEG's SNF liability is outside the borrowings table; fair value is disclosed.
    snf=row('CEG:H126','SNF Obligation(a)',8,1454)
    long_debt=row('CEG:H126','Long-Term Debt, including amounts due within one year',8,19474)
    ceg_balance=archives['CEG']['cash']['H126']
    nr=archives['NRG']['debt']['H126'];tl=archives['TLN']['cash']['H126']
    vs=archives['VST']['debt'];events=archives['VST']['events']
    capital={
        'CEG':dict(intercept=ceg_balance['cash']-ceg_balance['shortDebt']-long_debt[3]-snf[3]-ceg_balance['nciBook'],
            cash=ceg_balance['cash'],shortDebtBook=ceg_balance['shortDebt'],longDebtFair=long_debt[3],
            spentFuelFair=snf[3],spentFuelBook=snf[0],nciBook=ceg_balance['nciBook'],
            formula='equity = asset-cash value - 25852 - U',
            rule='SNF fair value deducted once: matching settlement excluded from annual delta, terminal net value and U. NDT/ARO require separate matched net treatment; restricted funds are not cash.'),
        'NRG':dict(intercept=nr['cash']-nr['bookDebt']-nr['preferred'],cash=nr['cash'],
            debtIncludingFinanceLeases=nr['bookDebt'],preferredPriorityProxy=nr['preferred'],
            formula='equity = asset-cash value - 23744 - U',
            rule='Operating rent retained, matching operating lease debt omitted; finance leases already in debt, investment still requires matching. Preferred fair value and other capital changes remain in U.'),
        'TLN':dict(intercept=tl['cash']-tl['debtBook'],cash=tl['cash'],debtBook=tl['debtBook'],
            formula='equity = post-assignment asset-cash value - 9341 + P - A - U',
            rule='P is actual discounted proceeds; A actual ASR cash; both unknown. Assigned receipts are already deducted inside asset-cash value, not deducted a second time in capital bridge. Operating/penalty duties retained. No automatic addition of nominal 1500.'),
        'VST':dict(juneIntercept=vs['cash']-vs['vendorDebtReproduced']-vs['preferredLiquidation'],
            intercept=vs['cash']+events['proceedsBeforeOtherExpenses']-events['preferredARedemption']
                -vs['vendorDebtReproduced']-events['notesPrincipal']
                -(vs['preferredLiquidation']-events['preferredARedemption']),
            formula='event-only equity = asset-cash value - 22564.066 - U',
            rule='Only known note issue/redemption frozen against June balances; declared dividend, fees, operations and other cash changes remain unresolved. No actual October cash balance inferred.'),
    }
    windows=[('10年·8%',10,.08,False),('20年·8%',20,.08,False),('30年·8%',30,.08,False),
             ('10年·10%',10,.10,False),('20年·10%',20,.10,False),('30年·10%',30,.10,False),
             ('20年·前两年现金压力',20,.10,True)]
    companies={}
    for ticker,anchor in cash.items():
        terms=[]
        for name,n,r,shock in windows:
            value=cash_window(anchor['knownCashAnchor'],n,r,shock)
            value['name']=name
            terms.append(value)
        companies[ticker]=dict(cashBridge=anchor,capital=capital[ticker],windows=terms,
            delta=None,terminalNetValue=None,otherCapitalU=None,currentFairValue=None,companyComplete=False)

    transfer=[dict(year=2,nominalReceipt=750.0),dict(year=3,nominalReceipt=750.0)]
    pricing=.06;required=.10
    proceeds=sum(x['nominalReceipt']/(1+pricing)**x['year'] for x in transfer)
    rights_pv=sum(x['nominalReceipt']/(1+required)**x['year'] for x in transfer)
    tln_examples=[dict(name=name,nominal=1500.0,hypotheticalProceeds=proceeds,
                       assignedReceiptPV=rights_pv,assumedASRCash=asr,
                       preTaxNetCashAndRightsChange=proceeds-rights_pv-asr)
                  for name,asr in [('保留折后资金',0.0),('折后资金并配合ASR',1500.0)]]
    tln_transfer=dict(assumptions='Illustration only: split nominal 1500 equally at years 2/3, pricing rate 6%, valuation rate 10%, before tax/fees/penalties; not actual SOFR, proceeds, receipt dates or equity value.',
        cashSchedule=transfer,examples=tln_examples,actualProceeds=None,actualASRCash=None,
        actualAssignedAfterTaxCashSchedule=None)
    dividend_match=re.search(r'Series A dividend is \$([\d.]+) per preferred share',texts['VST:dividend'])
    redemption_match=re.search(r'redeemed at a price of \$([\d,.]+)',texts['VST:redemption'])
    assert dividend_match and redemption_match
    per_share_dividend=float(dividend_match[1]);redemption_price=float(redemption_match[1].replace(',',''))
    declared_dividend=per_share_dividend*events['preferredARedemption']/redemption_price
    bindings['VST:declaredDividend']=dict(perShareDividend=per_share_dividend,redemptionPricePerShare=redemption_price,
        sharesMillion=events['preferredARedemption']/redemption_price,declaredDividendMillion=declared_dividend,
        dividendExcerpt=dividend_match[0],redemptionExcerpt=redemption_match[0],actualPayment=None)
    vst_events=[]
    for name,declared_paid in [('仅发行与本金赎回',0.0),('再假设已支付宣派股息',declared_dividend)]:
        assumed_cash=vs['cash']+events['proceedsBeforeOtherExpenses']-events['preferredARedemption']-declared_paid
        debt=vs['vendorDebtReproduced']+events['notesPrincipal']
        pref=vs['preferredLiquidation']-events['preferredARedemption']
        vst_events.append(dict(name=name,illustrativeCash=assumed_cash,debt=debt,
            preferredProxy=pref,netClaims=debt+pref-assumed_cash,
            changeFromJune=debt+pref-assumed_cash+capital['VST']['juneIntercept'],
            dividendAssumedPaid=declared_paid,actualCash=None))
    checks={
        **{k+'_cash_anchor':math.isclose(cash[k]['knownCashAnchor'],v) for k,v in {'CEG':309,'NRG':357,'TLN':444,'VST':1635}.items()},
        'CEG_SNF_outside_borrowings':snf[3]==1342 and capital['CEG']['intercept']==-25852,
        'CEG_long_debt_fair_value':long_debt[3]==19636,
        'NRG_preferred_and_lease_match':capital['NRG']['intercept']==-23744,
        'TLN_June_claim_bridge':capital['TLN']['intercept']==-9341,
        'VST_issue_discount_not_free_cash':math.isclose(capital['VST']['intercept']-capital['VST']['juneIntercept'],-15,abs_tol=1e-6),
        'VST_declared_dividend_not_zero':math.isclose(vst_events[1]['netClaims']-vst_events[0]['netClaims'],40,abs_tol=1e-6),
        'TLN_discounted_not_nominal_proceeds':proceeds<1500,
        'TLN_ASR_changes_total_equity_not_per_share_claim':math.isclose(tln_examples[0]['preTaxNetCashAndRightsChange']-tln_examples[1]['preTaxNetCashAndRightsChange'],1500,abs_tol=1e-6),
    }
    for ticker,spec in companies.items():
        terms=spec['windows']
        checks[ticker+'_constant_cash_annuity']=all(math.isclose(w['cashCoefficient'],(1-(1+w['discountRate'])**-w['horizon'])/w['discountRate'],rel_tol=1e-12) for w in terms if not w['shock'])
        checks[ticker+'_stress_retains_assignment_duty']=terms[-1]['cashCoefficient']<terms[4]['cashCoefficient'] and terms[-1]['rows'][0]['assignmentCoefficient']==terms[4]['rows'][0]['assignmentCoefficient']
        checks[ticker+'_missing_inputs_not_zero']=all(evaluate_complete_window(w,None,None,None) is None for w in terms)
    assert all(checks.values()),checks
    result=dict(date=DATE,unit='million USD; rates and coefficients separately labeled',period='TTM ended 2026-06-30; capital events separately dated',
        modelType='finite asset-cash expressions; not selected normalized value or licensed-life forecast',
        sources=sources,bindings=bindings,companies=companies,TLNTransfer=tln_transfer,VSTEvents=vst_events,checks=checks,
        archiveHashes={k:sha(ROOT/f'tasks/results/{v}.json') for k,v in names.items()},codeSha256=sha(Path(__file__)),
        formula='asset value = sum(a_t*(C+delta_t) - d_t*assigned_t) + d_N*T; common equity adds separately matched capital bridge and unknown U',
        conventions=['C is historical OCF minus identified cash investment, not normalized FCFF. Delta covers financing neutralization, operating tax, actual interest received, SBC, maintenance/growth/lease investment, collateral/WC and same-asset scope adjustments.',
            'No automatic addback of contract acquisition cost, stock settlement, NDT balances or tax credits. Match mandatory trust funding with annual cash and terminal net assets; security turnover is not automatically new corporate funding. Taxes already in historical cash are not deducted again.',
            'The common scalar delta in tables is a sensitivity convention; complete cash paths can use annual deltas. Unknown delta, terminal value and assignments never evaluated as zero.',
            'T is net value beyond the finite cash window, including continuation/residual value less matched retirement/cleanup obligations; not assumed zero. Do not double count the same net obligation in U.',
            '10/20/30 years are cash horizons, not actual plant licenses, moat years or PPA terms. Cash stress is 70%/85%/100% of pre-assignment cash, obligations not cut.',
            'No current market quotes or point equity values; group cash not attributed to AI PPAs.'],
        refreshFailures=['All four Jina H1 refresh attempts returned HTTP 403; official SEC pages readable. Archived bodies retained and source hashes checked.'],goalComplete=False)
    (ROOT/'tasks/results/p14-power-cash.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for ticker,s in companies.items():
        print(ticker,'cash anchor',s['cashBridge']['knownCashAnchor'],'capital intercept',s['capital']['intercept'])
        print('20-year 10% known term',round(s['windows'][4]['knownCashTerm'],3),'delta coefficient',round(s['windows'][4]['cashCoefficient'],6))
    print('TLN examples',tln_examples)
    print('VST event bridge',vst_events)
    print(len(checks),'checks passed')


if __name__=='__main__':
    main()
