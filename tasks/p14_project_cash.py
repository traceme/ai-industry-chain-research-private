"""Project rent timing and funded sponsor cash budgets; never a point equity value."""
import calendar
from datetime import date
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'
DOWNLOAD = Path('/tmp/ai-chain-p14-projects')


def finite(value, nonnegative=False):
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError('Nonfinite cash input')
    if nonnegative and value < 0:
        raise ValueError('Negative amount not permitted here')
    return value


def add_months(day, months):
    if not isinstance(months, int) or months < 0:
        raise ValueError('Delay must be a nonnegative number of calendar months')
    total = day.year*12+day.month-1+months
    year, month0 = divmod(total, 12)
    return date(year, month0+1, min(day.day, calendar.monthrange(year, month0+1)[1]))


def payment_window(as_of, payments, rate, delay_months=0):
    """Research timing: each published bucket placed at its fiscal/calendar year end."""
    finite(rate, True)
    start = date.fromisoformat(as_of)
    rows = []
    for due, amount in payments:
        shifted = add_months(date.fromisoformat(due), delay_months)
        if shifted <= start:
            raise ValueError('Payment must follow observation date')
        finite(amount, True)
        years = (shifted-start).days/365  # Explicit ACT/365 convention, not contract day count.
        coefficient = (1+rate)**-years
        rows.append(dict(bucketEnd=due, assumedReceiptDate=shifted.isoformat(),
                         amount=amount, years=years, discountCoefficient=coefficient,
                         discountedContractPayment=amount*coefficient))
    if not rows:
        raise ValueError('Empty payment window')
    return dict(discountRate=rate, delayMonths=delay_months, asOf=as_of, rows=rows,
                nominalSelectedBuckets=sum(r['amount'] for r in rows),
                selectedContractPaymentPV=sum(r['discountedContractPayment'] for r in rows),
                tailPaymentPV=None, actualNetProjectValue=None)


REQUIRED = ('rent', 'otherReceipts', 'debtDraw', 'sponsorContribution', 'operatingCosts',
            'construction', 'tax', 'debtService', 'reserveAddition', 'preferredCash',
            'sponsorDistributionCap')


def cash_budget(opening_cash, periods, inject_shortfalls=False):
    """Explicit cash sweep under a research policy; missing costs do not become zero.

    Optional gap funding is a labelled sponsor-equity assumption, not actual financing.
    An unfunded deficit is carried only to measure cumulative unmet cash requirements;
    distributions stop after the first deficit. That branch is not an executable plan.
    """
    if opening_cash is None or any(p.get(k) is None for p in periods for k in REQUIRED):
        return None
    finite(opening_cash, True)
    if not periods:
        raise ValueError('Empty cash budget')
    cash, feasible, peak_gap, injected, sponsor_net = opening_cash, True, 0.0, 0.0, 0.0
    rows = []
    for index, p in enumerate(periods, 1):
        for k in REQUIRED:
            finite(p[k], True)
        before = cash
        receipts = p['rent']+p['otherReceipts']+p['debtDraw']+p['sponsorContribution']
        uses = sum(p[k] for k in ('operatingCosts', 'construction', 'tax', 'debtService',
                                  'reserveAddition', 'preferredCash'))
        available = before+receipts-uses
        gap = max(0.0, -available)
        peak_gap = max(peak_gap, gap)
        assumed_equity = gap if inject_shortfalls else 0.0
        if gap and not inject_shortfalls:
            feasible = False
        available += assumed_equity
        distribution = min(max(available, 0.0), p['sponsorDistributionCap']) if feasible else 0.0
        cash = available-distribution
        net = distribution-p['sponsorContribution']-assumed_equity
        injected += assumed_equity
        sponsor_net += net
        rows.append(dict(period=index, openingCash=before, **p,
                         preFundingCash=available-assumed_equity, unfundedNeed=gap,
                         assumedAdditionalSponsorEquity=assumed_equity,
                         sponsorDistribution=distribution, sponsorNetCash=net, closingCash=cash))
    return dict(rows=rows, assumedAdditionalSponsorEquity=injected,
                peakPreInjectionDeficit=peak_gap,
                fundingSatisfied=feasible,
                sponsorNetCashOverBudget=sponsor_net if feasible else None,
                closingCash=cash, terminalAssetsAndLiabilities=None, equityValue=None)


def semiannual_component(principal, annual_rate, half_years):
    """Only the base-rate accrual component, excluding redemption floors/common units."""
    finite(principal, True)
    finite(annual_rate, True)
    if not isinstance(half_years, int) or half_years < 0:
        raise ValueError('Whole semiannual periods required')
    return principal*(1+annual_rate/2)**half_years


def normalized_periods(delay_quarters):
    # A six-quarter, per-100 annual rent experiment; no company inputs or taxes inferred.
    rent = ([0, 0]+[25]*4)
    rent = [0]*delay_quarters+rent[:6-delay_quarters]
    rows = []
    for i in range(6):
        rows.append(dict(rent=rent[i], otherReceipts=0, debtDraw=60 if i == 0 else 0,
                         sponsorContribution=0, operatingCosts=5 if i >= 2 else 0,
                         construction=40 if i < 2 else 0, tax=0,
                         debtService=4 if i >= 2 else 0, reserveAddition=2 if i == 2 else 0,
                         preferredCash=2 if i >= 2 else 0,
                         sponsorDistributionCap=100 if i >= 2 else 0))
    return rows


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    sources, texts, bindings, checks = {}, {}, {}, []
    fresh = {
        'WULF': ('2026-06-30', '2026-08-05',
                 'https://investors.terawulf.com/sec-filings/all-sec-filings/content/0001083301-26-000166/wulf-20260630.htm'),
        'APLD': ('2026-08-31', '2026-10-07',
                 'https://ir.applieddigital.com/sec-filings/all-sec-filings/content/0001144879-26-000059/apld-20260831.htm'),
    }
    for ticker, (end, published, url) in fresh.items():
        path = DOWNLOAD/f'{ticker}-jina.txt'
        text = ' '.join(path.read_text().split())
        assert len(text) > 100000 and 'Condensed Consolidated' in text
        sources[ticker] = dict(url=url, periodEnd=end, publicationDate=published,
                               reviewDate=DATE, path=str(path), sha256=sha(path),
                               method='Fresh agent-reach/Jina body; official web page crosscheck',
                               independence='发行人一手；同源跨期/镜像不作独立客户证明')
        texts[ticker] = text
    archived = {
        'WULF-budget': ('p13-eighty-first-batch-wulf', 'q2'),
        'APLD-annual': ('p13-sixty-third-batch-apld', 'FY26'),
        'APLD-PF2-contract': ('p13-eighty-sixth-batch-apld', 'indenture'),
    }
    for name, (record, key) in archived.items():
        source = dict(json.loads((ROOT/f'tasks/results/{record}.json').read_text())['sources'][key])
        assert sha(source['path']) == source['sha256']
        if 'imagePath' in source:
            assert sha(source['imagePath']) == source['imageSha256']
        if 'textPath' in source:
            assert sha(source['textPath']) == source['textSha256']
        source.update(reviewDate=DATE, archivedBody=True,
                      currentAccess=('Annual official page opened; archived body retained'
                                     if name=='APLD-annual' else 'Archived original rechecked; not a fresh download'))
        sources[name] = source
        if name=='APLD-annual':
            texts[name] = ' '.join(Path(source['path']).read_text().split())

    def check(label, condition):
        assert condition, label
        checks.append(label)

    def rent_table(ticker, anchor, labels, expected):
        text = texts[ticker]
        start = text.index(anchor)
        block = text[start:start+1500]
        values = []
        for label in labels:
            match = re.search(re.escape(label)+r'\s*\$?\s*([\d,]+)', block)
            assert match, (ticker, label)
            values.append(int(match[1].replace(',', ''))/1000)
        check(ticker+' source rent buckets', values == expected)
        check(ticker+' rent total', math.isclose(sum(values[:6]), values[6], abs_tol=1e-9))
        bindings[ticker+':rent'] = dict(section='Lessor accounting', labels=labels,
                                        rawThousands=[round(v*1000) for v in values])
        return values

    # WULF's total is unlabelled, so bind its six buckets and total in one regex.
    block = texts['WULF'].split('commenced minimum operating lease payments', 1)[1][:950]
    labels = ['Remainder of 2026', '2027', '2028', '2029', '2030', 'Thereafter']
    w = [int(re.search(re.escape(label)+r'\s*\$?\s*([\d,]+)', block)[1].replace(',', ''))/1000
         for label in labels]
    check('WULF source rent buckets', w == [40.233,92.464,129.972,141.925,146.183,906.481])
    check('WULF source total', bool(re.search(r'1,457,258', block)) and math.isclose(sum(w),1457.258))
    bindings['WULF:rent'] = dict(section='Lessor accounting', labels=labels, rawThousands=[round(v*1000) for v in w])
    a = rent_table('APLD', 'Minimum Contracted Payments',
                   ['FY27','FY28','FY29','FY30','FY31','Thereafter','Total'],
                   [467.961,1579.517,2360.558,2371.420,2371.420,26580.159,35731.035])[:6]
    check('WULF commencement scope', 'commenced minimum operating lease payments' in texts['WULF'])
    check('APLD includes future building', 'expected delivery in the first half of calendar year 2028' in texts['APLD'])
    check('WULF prepaid rent credit rule', '50% of each month' in texts['WULF'])
    check('APLD fixed preferred rate', '12.75% per annum' in texts['APLD-annual'])
    check('APLD preferred compounds semiannually', 'accrue daily and compound semi-annually' in texts['APLD-annual'])
    check('APLD minimum capital multiple', '1.80x' in texts['APLD-annual'])
    check('APLD common units included in minimum', 'inclusive of the value of the common units' in texts['APLD-annual'])
    companies = {}
    for ticker, amounts, dates in [
        ('WULF', w, [f'{y}-12-31' for y in range(2026,2031)]),
        ('APLD', a, [f'{y}-05-31' for y in range(2027,2032)]),
    ]:
        windows = []
        for rate in [.08,.10]:
            baseline = None
            for delay in [0,6,12]:
                result = payment_window(fresh[ticker][0], list(zip(dates,amounts[:5])), rate, delay)
                if baseline is None:
                    baseline = result['selectedContractPaymentPV']
                result.update(changeFromNoDelay=result['selectedContractPaymentPV']-baseline,
                              name=f'{ticker} {rate:.0%} / 延后{delay}月')
                windows.append(result)
        companies[ticker] = dict(asOf=fresh[ticker][0], selectedNominal=sum(amounts[:5]),
                                  thereafterUndiscounted=amounts[5], totalContractPayments=sum(amounts),
                                  tailShare=amounts[5]/sum(amounts), windows=windows,
                                  actualRentReceipts=None, completeRemainingConstruction=None,
                                  actualDistributableSponsorCash=None, currentEquityValue=None,
                                  completeContractNetCoverage=None)
        check(ticker+' delayed contract cash PV decreases', all(windows[i]['selectedContractPaymentPV'] > windows[i+1]['selectedContractPaymentPV'] for i in [0,1,3,4]))
        check(ticker+' tail not valued as zero', all(x['tailPaymentPV'] is None for x in windows))
    budget = [dict(overrun=shock, adjustedCash=1500, scopedRemainingBudget=1700*(1+shock),
                   simpleBudgetMinusCash=1700*(1+shock)-1500, actualGroupFinancingGap=None)
              for shock in [0,.10,.20]]
    bindings['WULF:scopedBudget'] = dict(section='Q2 slide 20', visualReviewDate=DATE,
        imageSha256=sources['WULF-budget']['imageSha256'], amountPrecision='One decimal billion USD',
        adjustedCashMillion=1500, remainingBudgetMillion=1700,
        scope='WULF Compute only; excludes parent tenant fit-out; not group free cash')
    check('WULF baseline scoped budget difference', budget[0]['simpleBudgetMinusCash']==200)
    check('WULF 20 percent budget stress', budget[2]['simpleBudgetMinusCash']==540)
    normalized = []
    for delay in [0,1,2]:
        for funded in ([True] if delay==0 else [False,True]):
            result = cash_budget(20, normalized_periods(delay), funded)
            result.update(delayQuarters=delay, assumesGapEquity=funded,
                          name=f'延期{delay}季 / '+('假设缺口注资' if funded else '无追加融资'))
            normalized.append(result)
    check('Unit budget baseline sponsor cash', normalized[0]['sponsorNetCashOverBudget']==54)
    check('Unit budget unfunded not equity cash', normalized[1]['sponsorNetCashOverBudget'] is None)
    check('Unit budget one-quarter equity', normalized[2]['assumedAdditionalSponsorEquity']==13)
    check('Unit budget one-quarter net sponsor cash', normalized[2]['sponsorNetCashOverBudget']==29)
    check('Unit budget two-quarter equity', normalized[4]['assumedAdditionalSponsorEquity']==24)
    check('Unit budget two-quarter net sponsor cash', normalized[4]['sponsorNetCashOverBudget']==4)
    accrual = [dict(months=6*n, baseIndex=100, component=semiannual_component(100,.1275,n),
                    actualRedemptionClaim=None) for n in [1,2,4]]
    data = dict(date=DATE, scope='Project cash timing; conditional research tools, not verified equity values',
                unit='百万美元；normalized budgets and preferred index are research units',
                sources=sources, sourceBindings=bindings, companies=companies,
                WULFScopedBudget=budget, APLDPreferredComponent=accrual,
                normalizedCashBudgets=normalized, checks=checks,
                currentCoverage=dict(operatingDCF=15, assetCash=4, groupBudget=1, projectCashFramework=2,
                                     completeCurrentValuations=0, totalCompanies=22),
                previousGoalTurn='Project review: no authoritative research change; not a blocker streak',
                companyComplete=False, coreComplete=False, goalComplete=False)
    out = ROOT/'tasks/results/p14-project-cash.json'
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    print(f'{len(checks)} source/model checks; 12 contract windows; 5 cash budgets; current equity values unknown')


if __name__ == '__main__':
    main()
