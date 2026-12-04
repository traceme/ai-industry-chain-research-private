"""GUC required-cash budget and dated operating-payment/commitment matching.

Licence payables remain operating uses inside the forecast, not a second debt
deduction. USD millions use a dated NTD/USD rate; credit is not net cash.
"""
from decimal import Decimal as D
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tasks'))
from p14_lasertec_awards import compact, number, sha
from p14_lasertec_liquidity import fixed_cost_stress, reserve_capital
from p14_disco_liquidity import allocate_retention


def usd_million_to_ntd_million(usd, ntd_per_usd):
    foreign, rate = number(usd), number(ntd_per_usd)
    if foreign is None or rate is None:
        return None
    if rate <= 0:
        raise ValueError('Positive NTD per USD rate required')
    return foreign * rate


def allocate_gross(net, depreciation, retained_cash, new_rou, licence_payment,
                   deposit, minimum_agreement, construction, *, licence_deducted_in_capital):
    if licence_deducted_in_capital is not False:
        raise ValueError('Operating licence payments cannot also be fully deducted in capital')
    values = [number(v) for v in [net, depreciation, retained_cash, new_rou,
              licence_payment, deposit, minimum_agreement, construction]]
    if any(v is None for v in values):
        return None
    net, da, cash, rou, licence, deposit, minimum, construction = values
    gross = net + da
    other = gross - cash - rou - licence - deposit - minimum - construction
    if other < 0:
        raise ValueError('Known/assumed payments exceed the original gross budget')
    return dict(totalNetInvestment=net, depreciationProxy=da, totalGrossFunding=gross,
        retainedCashIncrease=cash, newROUBudget=rou, licencePayment=licence,
        packagingDepositPayment=deposit, minimumAgreementPayment=minimum,
        constructionPayment=construction, otherGrossCashInvestment=other,
        actualPaymentSchedule=None)


def interrupted_receipts_budget(revenue, fcff, new_rou, new_lease_cash, old_lease_cash,
                               concentrated_cash, customer_gap, *, fraction):
    values = [number(v, signed=(i == 1)) for i,v in enumerate([revenue, fcff, new_rou,
        new_lease_cash, old_lease_cash, concentrated_cash, customer_gap, fraction])]
    if any(v is None for v in values):
        return None
    sales, fcff, rou, new_cash, old_cash, lump, gap, part = values
    if sales <= 0 or not D(0) < part <= D(1):
        raise ValueError('Positive sales and valid fraction required')
    annual = sales - fcff - rou + new_cash + old_cash
    if annual < 0 or lump > annual:
        raise ValueError('Invalid concentration in annual funding envelope')
    # The average period already contains its fraction of the same payments.
    premium = lump * (1 - part)
    return dict(rawAnnualFunding=sales - fcff, cashPlanningAnnualFunding=annual,
        averageQuarter=annual * part, concentratedAnnualPayments=lump,
        concentrationPremium=premium, extraCustomerFundingGap=gap,
        requiredResearchEnvelope=annual * part + premium + gap,
        actualCashSpendVerified=False)


def stress_lease_cash(operating_flow, new_rou, new_lease_cash, old_lease_cash,
                      customer_gap, reserve):
    values = [number(v, signed=(i == 0)) for i,v in enumerate([operating_flow,
        new_rou, new_lease_cash, old_lease_cash, customer_gap, reserve])]
    if any(v is None for v in values):
        return None
    flow, rou, new_cash, old_cash, gap, cash = values
    change = flow + rou - new_cash - old_cash - gap
    return dict(operatingFundingFlow=flow, noncashNewRouRemoved=rou,
        newLeaseCashBudget=new_cash, oldLeaseCashBudget=old_cash, customerFundingShock=gap,
        cashChange=change, endingReserve=cash + change, actualSolvencyVerified=False)


def main():
    checks, bindings = [], {}
    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)
    path = ROOT / 'tasks/results/p14-guc-normalization.json'
    prior = json.loads(path.read_text())
    audit = json.loads((ROOT / 'tasks/results/p14-guc-normalization-audit.json').read_text())
    check('prior normalization JSON preserved', sha(path) == audit['evidenceHashes'][path.name])
    check('prior normalization code preserved', sha(ROOT / 'tasks/p14_guc_normalization.py') == audit['hashes']['tasks/p14_guc_normalization.py'])
    source = dict(prior['sources']['q2'])
    check('official archived half PDF fingerprint', sha(source['path']) == source['sha256'])
    pages = subprocess.check_output(['pdftotext', '-layout', source['path'], '-']).decode().split('\f')
    fresh = Path('/tmp/ai-chain-p14-guc-liquidity/half-jina.txt')
    reader_body = fresh.read_text(); reader = compact(reader_body).replace('$', '')
    check('fresh official Jina complete body', source['url'] in reader_body and fresh.stat().st_size > 40000)
    def bind(label, page, pattern):
        body = compact(pages[page - 1]).replace('$', '')
        match = re.search(pattern, body)
        check(label, match is not None)
        bindings[label] = dict(pdfPage=page, pattern=pattern, matchedText=match.group(0))
    for label,page,pattern in [
        ('cash and ordinary deposits separate',29,r'Cashandcashequivalents10,034,1466,649,6966,695,439'),
        ('ordinary term deposits337520',29,r'morethan3months337,520250,000950,000'),
        ('pledged deposits separate53219',29,r'Pledgedtimedeposits53,21922,20022,200'),
        ('recognized licence payable402792',29,r'Payableforlicensefees402,792493,104657,822'),
        ('dated unused credit1600m',31,r'unusedfinancingfacilities.*?1,600,000thousand,2,300,000thousandand1,600,000thousand'),
        ('licence contractual periods',31,r'Payableforlicensefees213,408189,384-402,792'),
        ('lease undiscounted first-year89227',31,r'Leaseliabilities89,227149,01153,820292,058'),
        ('lease book current84121',15,r'Current84,12179,25452,588'),
        ('lease book long187460',15,r'Non-current187,460190,417105,266'),
        ('half-year depreciation and amortization',7,r'Depreciation180,326131,264Amortization224,757199,757'),
        ('half contract-funding increment',7,r'Contractliabilities5,875,8351,645,191'),
        ('half ROU new50310',14,r'Additions-50,310-50,310'),
        ('USD packaging37500 paid12500',36,r'US37,500thousand.*?US12,500thousandasofJune30,2026'),
        ('conditional deposit refund',36,r'securitydepositswillnotberefunded'),
        ('construction263000 paid184100',36,r'totalpayableamountof263,000thousand.*?paid184,100thousandasofJune30,2026'),
        ('future USD minimum2100 date range',36,r'US2,100thousand.*?December2026toDecember2029'),
        ('legacy USD1500 not unconditionally unpaid',36,r'US1,500thousand.*?June2022'),
        ('dated USD NTD rate31.85',36,r'USD349,85231\.8511,144,465'),
    ]:
        bind(label,page,pattern)
    for label,tokens in [
        ('reader monetary balances', ['10,034,146','337,520','53,219','402,792']),
        ('reader commitment and FX values', ['US37,500','US12,500','US2,100','December2026toDecember2029','31.85']),
        ('reader licence/lease payment columns', ['213,408','189,384','89,227']),
    ]:
        check(label, all(v in reader for v in tokens))

    fx = D('31.85'); deposit = usd_million_to_ntd_million(25, fx)
    minimum = usd_million_to_ntd_million('2.1', fx); construction = D('78.900')
    check('million USD conversion not thousand-fold', deposit == D('796.250') and minimum == D('66.885'))
    reserve = D(20000); base = D(prior['chosenWorkingBase']['revenue'])
    annualized_sales = D(prior['income']['revenue']['H12026']) * 2
    annualized_da = (D(prior['halfCash']['depreciation'][0]) + D(prior['halfCash']['amortization'][0])) * 2
    annualized_rou = D(prior['funding']['newROU']) * 2
    rows, previous = [], base
    for original in prior['result']['years']:
        sales = previous * (1 + D(str(original['growth'])))
        retention = allocate_retention(previous, sales, original['netReinvestment'], reserve, base)
        year = original['year']
        licence = D('213.408') if year == 1 else D('189.384') if year == 2 else D(0)
        row = allocate_gross(original['netReinvestment'], annualized_da * sales / annualized_sales,
            retention['retainedCashIncrease'], annualized_rou * sales / annualized_sales,
            licence, deposit if year == 1 else 0, minimum if year == 1 else 0,
            construction if year == 1 else 0, licence_deducted_in_capital=False)
        row.update(year=year,revenue=sales,nopat=original['nopat'],fcff=original['fcff'])
        uses = sum(row[k] for k in ['retainedCashIncrease','newROUBudget','licencePayment',
            'packagingDepositPayment','minimumAgreementPayment','constructionPayment','otherGrossCashInvestment'])
        check('year'+str(year)+' gross budget allocation', abs(uses-row['totalGrossFunding']) < D('1e-18'))
        check('year'+str(year)+' unchanged original FCFF', abs(D(str(row['nopat']))+row['depreciationProxy']-uses-D(str(row['fcff']))) < D('1e-8'))
        rows.append(row);previous=sales
    terminal_growth = D(str(prior['originalAssumptions']['terminal_growth']))
    terminal_sales = previous * (1 + terminal_growth)
    retention = allocate_retention(previous,terminal_sales,prior['result']['terminalNetReinvestment'],reserve,base)
    terminal = allocate_gross(prior['result']['terminalNetReinvestment'],annualized_da*terminal_sales/annualized_sales,
        retention['retainedCashIncrease'],annualized_rou*terminal_sales/annualized_sales,0,0,0,0,licence_deducted_in_capital=False)
    check('terminal original total retained', terminal['otherGrossCashInvestment'] >= 0 and abs(D(str(prior['result']['terminalNextNopat']))-terminal['totalNetInvestment']-D(str(prior['result']['terminalValue']))*(D(str(prior['originalAssumptions']['wacc']))-terminal_growth)) < D('1e-8'))
    check('licence schedule402.792 inside operating budget', sum(r['licencePayment'] for r in rows) == D('402.792'))
    first = rows[0]; shock = D(prior['fundingStress']['extraInvestment']); old_lease_cash = D('89.227')
    overlap = allocate_gross(first['totalNetInvestment'],first['depreciationProxy'],first['retainedCashIncrease'],
        first['newROUBudget'],first['licencePayment'],first['packagingDepositPayment'],0,first['constructionPayment'],
        licence_deducted_in_capital=False)
    check('if minimum agreement already embedded release same reserve not FCFF',
          abs(overlap['otherGrossCashInvestment']-first['otherGrossCashInvestment']-minimum) < D('1e-18'))
    new_lease_cash = first['newROUBudget']  # Explicit full-value first-year cash stress proxy.
    concentrated = sum(first[k] for k in ['licencePayment','packagingDepositPayment','minimumAgreementPayment','constructionPayment']) + old_lease_cash + new_lease_cash
    envelope = interrupted_receipts_budget(first['revenue'],first['fcff'],first['newROUBudget'],new_lease_cash,
        old_lease_cash,concentrated,shock,fraction='.25')
    check('selected20bn covers concentrated payment envelope', reserve >= envelope['requiredResearchEnvelope'])
    check('same payments only concentration remainder added', envelope['concentrationPremium'] == concentrated * D('.75'))
    cash, ordinary, lease_debt, pledged, credit = map(D,['10034.146','337.520','271.581','53.219','1600'])
    known = cash + ordinary - lease_debt
    check('prior bridge reconciles source precision', abs(known-D(str(prior['capital']['originalKnownBridge']))) < D('1e-8'))
    after = reserve_capital(known,reserve)
    check('negative partial capital not a bank balance', after == D('-9899.915') and cash+ordinary-reserve == D('-9628.334'))
    check('pledged assets not deducted twice', known == cash+ordinary-lease_debt and pledged not in [cash,ordinary])
    value = D(str(prior['result']['conditionalOperatingValue']))
    stress = fixed_cost_stress(first['revenue'],'.30',first['revenue']*(1-D(prior['chosenWorkingBase']['grossMargin'])),
        D(prior['chosenWorkingBase']['annualizedQuarterExpenses'])*(1+D(str(prior['result']['years'][0]['growth']))),
        '.20',first['totalNetInvestment'],first['retainedCashIncrease'],0,0,reserve)
    normal_shock = stress_lease_cash(stress['fundingCashChange'],first['newROUBudget'],new_lease_cash,old_lease_cash,shock,reserve)
    refund_stress = stress_lease_cash(stress['fundingCashChange'],first['newROUBudget'],new_lease_cash,old_lease_cash,D('13214.722'),reserve)
    check('decline stress no tax refund manufactured', stress['ebit'] < 0 and stress['taxBudget'] == 0)
    check('alternative refund replaces smaller shock', normal_shock['endingReserve'] > 0 and refund_stress['endingReserve'] < 0)
    frozen = json.loads((ROOT/'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints','checkedInputAndCodeFingerprints']:
        for filename,expected in frozen[group].items():
            check('preserved '+filename,sha(ROOT/filename)==expected)
    check('AGENTS preserved',sha(ROOT/'AGENTS.md')=='921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')
    out=dict(date='2026-10-19',unit='million NTD unless explicitly USD or rate',source=source,
        freshOfficialJina=dict(path=str(fresh),sha256=sha(fresh)),bindings=bindings,checks=checks,checksPassed=len(checks),
        contractPolicy=dict(asOf='2026-06-30',usdNtdRate=fx,rateIsCurrentQuote=False,remainingPackagingUSD=25,
            packagingBudgetNTD=deposit,minimumAgreementUSD='2.1',minimumAgreementBudgetNTD=minimum,
            minimumAgreementPeriod='2026-12 through2029-12',legacyAgreementUSD='1.5',legacyActualRemaining=None,
            constructionRemaining=construction,recognizedLicencePayable='402.792',licenceCapitalDeduction=0,
            licenceIsOperatingPaymentPolicy=True,actualCurrentPaymentSchedule=None,firstTwoYearLicenceAllocationIsAssumption=True,
            depositAutomaticRefundAssumed=False,contractOverlapFullyVerified=False,minimumAgreementIncrementalStatus=None,
            otherGrossCashIfMinimumAlreadyInCostsOrLicence=overlap['otherGrossCashInvestment']),
        envelope=dict(envelope,selectedInitialReserve=reserve,actualMinimumCash=None,actualGrossCustomerReceipts=None,
            firstYearNewLeaseCashBudget=new_lease_cash,datedOldLeaseAnnualCash=old_lease_cash,actualNewLeaseCash=None,
            concentrationIsAdditionalAnnualSpending=False,refundableDepositPaidPreviouslyChargedAgain=False),
        allocation=dict(years=rows,terminal=terminal,originalFcffAndOperatingValueUnchanged=True,
            annualizedHalfRevenue=annualized_sales,annualizedHalfDa=annualized_da,annualizedHalfNewRou=annualized_rou,
            actualPaymentScheduleKnown=False,oldLicencePaymentsRepeatedInTerminal=False),
        capital=dict(cashJune=cash,ordinaryDeposits=ordinary,pledgedDepositsExcluded=pledged,leaseDebt=lease_debt,
            knownBridge=known,reserve=reserve,afterReserve=after,unchangedOperatingValue=value,numeratorBeforeOtherU=value+after,
            grossJuneResources=cash+ordinary,includingNominalUnusedCredit=cash+ordinary+credit,
            reserveLessGrossDatedResources=reserve-cash-ordinary,reserveLessNominalCreditEnvelope=reserve-cash-ordinary-credit,
            currentCreditAvailability=None,currentDepositAvailability=None,currentCash=None,currentShares=None,currentValue=None,
            remainingU=None,nominalCreditAddedToEquity=False,licenceDeductedAgainInCapital=False,
            negativePartialCapitalIsCurrentBankDeficit=False,scopeIdentity='U_original = 20000 + U_other'),
        stressOperating=stress,stressCustomerGap=normal_shock,stressFullRefundInsteadOfGap=refund_stress,
        refundIsVerifiedLegalEntitlement=False,actualCustomerRefund=None,originalNormalizationSHA256=sha(path),
        companyComplete=False,goalComplete=False,currentFairValue=None,
        limits=['20bn is a three-month research reserve; its growth sits inside unchanged total investment, not a company minimum or actual spend.',
                '31.85 is the disclosed June exchange rate; future payment prices/timing and USD availability are unknown.',
                'Concentrated payment premium adds only the fraction not already in the average quarter, not a second annual payment.',
                'Licence payment policy uses operating investment/WC; a financing method would require removing the same future settlement from FCFF.',
                'New ROU is removed from cash planning before an explicit same-value new-lease cash stress proxy is added; old lease cash is separate.',
                'Noncash compensation stays as a full economic cash-cost stress budget; no unknown component is silently added back.',
                'The full-refund case replaces the smaller funding shock and is not evidence customers can legally demand a refund.',
                'Nominal unused facilities/ordinary deposits form only a dated resource envelope, not verified current availability.'])
    (ROOT/'tasks/results/p14-guc-liquidity.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,
        default=lambda v:str(v) if isinstance(v,D) else v)+'\n')
    print(len(checks),'source/payment/FX/budget/capital checks; reserve20bn; other gross cash',first['otherGrossCashInvestment'],'; concentrated envelope',envelope['requiredResearchEnvelope'])


if __name__=='__main__':
    main()
