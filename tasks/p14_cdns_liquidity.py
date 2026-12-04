"""Cadence cash reserve, compensation settlement and acquisition funding.

Liquidity classifications do not change economic SBC cost or operating FCFF.
Historical acquisitions are already in balances; only a hypothetical future
repeat's excess over the same budget is tested. All amounts are million USD.
"""
from decimal import Decimal as D
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tasks'))
from p14_lasertec_awards import compact, number, sha
from p14_lasertec_liquidity import fixed_cost_stress, reserve_capital
from p14_disco_liquidity import allocate_retention


def cash_use_cases(revenue, economic_fcff, embedded_compensation, employee_remittance, financing_interest):
    revenue, fcff, cost, remittance, interest = [number(v, signed=(i == 1)) for i, v in enumerate(
        [revenue, economic_fcff, embedded_compensation, employee_remittance, financing_interest])]
    if revenue is not None and revenue <= 0:
        raise ValueError('Positive revenue required')
    full = None if any(v is None for v in [revenue, fcff, interest]) else revenue - fcff + interest
    equity = None if full is None or cost is None or remittance is None else full - cost + remittance
    if any(v is not None and v < 0 for v in [full, equity]):
        raise ValueError('Unsupported negative funding-use envelope')
    return dict(cashSettledAnnualUse=full, equitySettledAnnualUse=equity,
        cashSettledQuarter=None if full is None else full / 4,
        equitySettledQuarter=None if equity is None else equity / 4,
        economicFcffUnchanged=fcff, actualGrantCohortMatched=False)


def acquisition_gap(repeat_cash, gross_budget, retained_cash_increase):
    values = [number(v) for v in [repeat_cash, gross_budget, retained_cash_increase]]
    if any(v is None for v in values):
        return None
    repeat, gross, cash = values
    if cash > gross:
        raise ValueError('Retained cash exceeds the gross funding budget')
    available = gross - cash
    return dict(hypotheticalRepeatCash=repeat, maximumGrossBudgetForAcquisitions=available,
        minimumExtraInvestment=max(repeat - available, D(0)), otherInvestmentAssumedZeroForBound=True,
        historicalCashChargedAgain=False, actualFutureAcquisition=None)


def stress_liquidity(operating_funding_flow, compensation_budget, remittance_budget,
                     financing_interest, principal, reserve, extra_investment):
    values = [number(v, signed=(i == 0)) for i, v in enumerate([operating_funding_flow,
        compensation_budget, remittance_budget, financing_interest, principal, reserve, extra_investment])]
    if any(v is None for v in values):
        return None
    flow, cost, remittance, interest, principal, cash, extra = values
    full = flow - interest - principal
    equity = full + cost - remittance
    return dict(cashSettledFundingChange=full, equitySettledFundingChange=equity,
        cashSettledEndingReserve=cash + full, equitySettledEndingReserve=cash + equity,
        cashSettledEndingWithRepeat=cash + full - extra,
        equitySettledEndingWithRepeat=cash + equity - extra,
        financingInterest=interest, datedPrincipalAssumedPaid=principal,
        actualCurrentSolvencyVerified=False, financingFlowsAddedToOperatingValuation=False)


def main():
    checks, bindings = [], {}
    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    paths = {key: ROOT / ('tasks/results/p14-cdns-' + name + '.json') for key, name in
             [('normal', 'normalization'), ('cash', 'capital-cash'), ('lease', 'lease-tax')]}
    normal, cash, lease = [json.loads(paths[k].read_text()) for k in ['normal', 'cash', 'lease']]
    prior_audit = json.loads((ROOT / 'tasks/results/p14-cdns-normalization-audit.json').read_text())
    check('prior normalization JSON preserved', sha(paths['normal']) == prior_audit['evidenceHashes'][paths['normal'].name])
    check('prior normalization code preserved', sha(ROOT / 'tasks/p14_cdns_normalization.py') == prior_audit['hashes']['tasks/p14_cdns_normalization.py'])
    sources, bodies = {}, {}
    for key, old_key in [('annual', 'annual'), ('half', 'halfyear')]:
        source = dict(cash['sources'][old_key]); sources[key] = source
        check(key + ' archived official body hash', sha(source['path']) == source['sha256'])
        fresh = Path('/tmp/ai-chain-p14-cdns-liquidity') / (key + '-jina.txt')
        text = fresh.read_text()
        check(key + ' fresh official Jina body', source['url'] in text and fresh.stat().st_size > 100000)
        sources[key]['freshJina'] = dict(path=str(fresh), sha256=sha(fresh))
        bodies[key] = compact(text).replace('$', '')

    def bind(label, source, pattern):
        match = re.search(pattern, bodies[source])
        check(label, match is not None)
        bindings[label] = dict(source=source, pattern=pattern, matchedText=match.group(0))

    for label, source, pattern in [
        ('annual CF depreciation', 'annual', r'Depreciationandamortization227,828196,935145,292'),
        ('half CF depreciation', 'half', r'Depreciationandamortization201,611106,592'),
        ('annual CF compensation', 'annual', r'Stock-basedcompensation455,175391,219325,611'),
        ('half CF compensation', 'half', r'Stock-basedcompensation285,073225,938'),
        ('annual employee remittance cash', 'annual', r'Stockreceivedforpaymentofemployeetaxesonvestingofrestrictedstock\(169,842\)\(237,737\)\(136,396\)'),
        ('half employee remittance cash', 'half', r'Stockreceivedforpaymentofemployeetaxesonvestingofrestrictedstock\(140,722\)\(94,334\)'),
        ('annual cash acquisitions', 'annual', r'Cashpaidinbusinesscombinations,netofcashacquired\(429,538\)\(737,574\)\(198,351\)'),
        ('half cash acquisitions', 'half', r'Cashpaidinbusinesscombinations,netofcashacquired\(2,100,292\)\(122,146\)'),
        ('annual cash interest', 'annual', r'Cashpaidforinterest111,95143,21934,934'),
        ('half cash interest', 'half', r'Cashpaidforinterest63,62955,971'),
        ('dated credit1250 and conditional500', 'half', r'borrowingsupto1\.25billion.*?additional500\.0millionupon.*?lendercommitments'),
        ('credit2029 expiration', 'half', r'expiresonAugust14,2029'),
        ('June no credit draw', 'half', r'AsofJune30,2026,Cadencehadnooutstandingborrowings'),
        ('June credit covenant compliance', 'half', r'AsofJune30,2026,Cadencewasincompliancewithallcovenants'),
        ('funded-debt EBITDA covenant', 'half', r'fundeddebttoEBITDArationotgreaterthan3\.5to1'),
        ('foreign cash84pct is ownership location', 'half', r'Approximately84%ofourcashandcashequivalentswasheldbyourforeignsubsidiariesasofJune30,2026'),
    ]:
        bind(label, source, pattern)
    check('dated2027 bond maturity September10 positively matched', 'September10,2027' in bodies['half'])

    raw = lease['raw']
    ttm = lambda key: D(raw[key][0]) + D(raw[key][2]) - D(raw[key][1])
    da, sbc, interest = [ttm(k) for k in ['da', 'sbc', 'cashInterest']]
    remittance = -D(cash['ttm']['employeeTax']); historical_acq = -D(cash['ttm']['acquisitions'])
    check('TTM D&A322.847', da == D('322.847'))
    check('TTM SBC514.310 and cash remittance216.230', sbc == D('514.310') and remittance == D('216.230'))
    check('TTM interest119.609 and cash acquisition2407.684', interest == D('119.609') and historical_acq == D('2407.684'))
    annual = cash['raw']['annual']; half = cash['raw']['halfyear']
    for key in ['employeeTax', 'acquisitions']:
        calc = D(annual[key][0]) + D(half[key][0]) - D(half[key][1])
        check(key + ' independent TTM roll', calc == D(cash['ttm'][key]))

    base = D(normal['chosenWorkingBase']['revenue']); first = normal['result']['years'][0]
    revenue = base * D(str(first['businessScale']))
    scale = revenue / D(normal['income']['revenue']['TTM'])
    sbc_budget, remittance_budget = sbc * scale, remittance * scale
    financing_budget = D(120); reserve = D(1700)
    cases = cash_use_cases(revenue, first['fcff'], sbc_budget, remittance_budget, financing_budget)
    check('selected1700 covers both compensation cash budgets', reserve >= max(cases['cashSettledQuarter'], cases['equitySettledQuarter']))
    check('compensation suballocation fits chosen operating cost pool', sbc_budget < revenue - D(str(first['ebita'])))
    rows, previous = [], base
    for original in normal['result']['years']:
        sales = base * D(str(original['businessScale']))
        row = allocate_retention(previous, sales, original['originalNetInvestmentScaled'], reserve, base)
        row.update(year=original['year'], ebita=original['ebita'], taxBudget=original['taxBudget'],
                   amortBudgetBridge=original['acquiredAmortBudgetBridge'], fcff=original['fcff'])
        check('year' + str(original['year']) + ' cash inside original net budget', abs(row['retainedCashIncrease'] + row['otherNetInvestment'] - row['totalNetInvestment']) < D('1e-18'))
        check('year' + str(original['year']) + ' EBITA FCFF unchanged', abs(D(str(row['ebita'])) - D(str(row['taxBudget'])) - row['retainedCashIncrease'] - row['otherNetInvestment'] - D(str(row['amortBudgetBridge'])) - D(str(row['fcff']))) < D('1e-8'))
        rows.append(row); previous = sales
    terminal_sales = base * D(str(normal['result']['terminalEBITA'])) / D(normal['chosenWorkingBase']['ebita'])
    terminal = allocate_retention(previous, terminal_sales, normal['result']['terminalNetInvestmentScaled'], reserve, base)
    check('terminal total and FCFF retained', terminal['otherNetInvestment'] >= 0 and abs(D(str(normal['result']['terminalEBITA'])) - D(str(normal['result']['terminalTaxBudget'])) - terminal['totalNetInvestment'] - D(str(normal['result']['terminalAcquiredAmortBudgetBridge'])) - D(str(normal['result']['terminalFCFF']))) < D('1e-8'))

    other_da = da - D(normal['amortization']['total']['TTM'])
    check('non-acquired D&A135.763 separated', other_da == D('135.763'))
    other_da_budget = other_da * scale
    combined_net = D(str(first['originalNetInvestmentScaled'])) + D(str(first['acquiredAmortBudgetBridge']))
    gross = combined_net + other_da_budget
    gap = acquisition_gap(historical_acq, gross, rows[0]['retainedCashIncrease'])
    gap['firstYearFcffIfOnlyMinimumExcessAdded'] = D(str(first['fcff'])) - gap['minimumExtraInvestment']
    gap['oneTimeMinimumPresentValueCost'] = gap['minimumExtraInvestment'] / (1 + D(str(normal['sourceCaseAssumptions']['wacc'])))
    check('gross budget reconciles unchanged FCFF', abs(D(str(first['ebita'])) - D(str(first['taxBudget'])) + other_da_budget - rows[0]['retainedCashIncrease'] - gap['maximumGrossBudgetForAcquisitions'] - D(str(first['fcff']))) < D('1e-8'))
    check('repeat-sized deal cannot fit even zero other investment bound', gap['minimumExtraInvestment'] > 0 and gap['firstYearFcffIfOnlyMinimumExcessAdded'] < 0)
    after = reserve_capital(normal['capital']['knownNetAssetBridge'], reserve)
    value = D(str(normal['result']['conditionalOperatingValue']))
    check('negative partial capital retained not clipped', after == D('-2727.557'))
    operating_cost = revenue - D(str(first['ebita']))
    product_cost = revenue * (1 - D(normal['chosenWorkingBase']['grossMarginBeforeAcquiredAmort']))
    stress = fixed_cost_stress(revenue, '.30', product_cost, operating_cost - product_cost, '.21', combined_net,
        rows[0]['retainedCashIncrease'], 0, 0, reserve)
    liquidity = stress_liquidity(stress['fundingCashChange'], sbc_budget, remittance_budget,
        financing_budget, 500, reserve, gap['minimumExtraInvestment'])
    check('30pct decline fixed-cost EBITA8.7187031', abs(stress['ebit'] - D('8.7187031')) < D('1e-8'))
    check('debt-service stress cash positive but repeat deal negative', liquidity['cashSettledEndingReserve'] > 0 and liquidity['cashSettledEndingWithRepeat'] < 0)
    frozen = json.loads((ROOT / 'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        for path, expected in frozen[group].items():
            check('preserved ' + path, sha(ROOT / path) == expected)
    check('AGENTS preserved', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')
    out = dict(date='2026-10-19', unit='million USD', sources=sources, bindings=bindings,
        checks=checks, checksPassed=len(checks), ttmInputs=dict(da=da, sbc=sbc, employeeTaxRemittance=remittance,
            cashInterest=interest, cashAcquisitions=historical_acq),
        reserve=dict(oldResearchBuffer=normal['capital']['assumedCashBuffer'], firstYearRevenue=revenue,
            originalEconomicFcff=first['fcff'], firstYearCompensationBudget=sbc_budget,
            firstYearEmployeeRemittanceBudget=remittance_budget, financingInterestBudget=financing_budget,
            cases=cases, selectedInitialReserve=reserve, actualMinimumCash=None,
            compensationAllocationIsResearchChoice=True, actualSameGrantCohortMatched=False,
            economicCompensationCostRetained=True),
        allocation=dict(years=rows, terminal=terminal, originalFcffAndOperatingValueUnchanged=True,
            combinedEbitaNetInvestment=combined_net, nonAcquiredDaBudget=other_da_budget,
            grossFundingBudget=gross, acquisitionBound=gap, actualFutureDealBudget=None),
        datedFunding=dict(date='2026-06-30', cash='1440.443', foreignCashApproxPercent=84,
            foreignCashTreatedAsRestricted=False, foreignCashCurrentlyAvailable=None, baseCredit=1250,
            conditionalExpansion=500, possibleMaximum=1750, expansionCountedAsCommitted=False,
            actualCurrentExpansionCommitment=None,
            creditExpiry='2029-08-14', drawnAtJune=0, covenantCompliantAtJune=True,
            currentCreditAvailability=None, actualCurrentCovenantCompliance=None,
            fundedDebtEbitdaBaseLimit='3.5', contractEbitdaAndAcquisitionAdjustmentsVerified=False,
            principalForStress=500, disclosedMaturity='2027-09-10', actualCurrentPrincipal=None),
        capital=dict(previousKnownBridge=normal['capital']['knownNetAssetBridge'], selectedReserve=reserve,
            afterReserve=after, unchangedOperatingValue=value, numeratorBeforeOtherU=value + after,
            grossJuneCashLessReserve=D('1440.443') - reserve,
            reserveAssumptionIncrease=reserve - D(normal['capital']['assumedCashBuffer']),
            oldUIdentity='U_original = 1700 + U_new_other', actualCurrentCash=None,
            actualCurrentShares=None, residualAdjustment=None, actualCurrentValue=None,
            grossJuneDifferenceIsCurrentBankShortfall=False, foreignCashOrCreditAddedAsSecondAdjustment=False),
        stressOperating=stress, stressLiquidity=liquidity,
        stressOperatingScope='EBITA basis: COGS excludes acquired amortization; operating financing rows are excluded by classification, not verified actual zeros.',
        originalInputHashes={k:sha(p) for k,p in paths.items()}, companyComplete=False, goalComplete=False, currentFairValue=None,
        limits=['Both settlement classifications are forward budget assumptions, not verified matching of historical grant cohorts.',
                'Do not add employee remittance on top of the full cash-compensation case; the equity case removes the same budgeted cost first.',
                'Financing interest/principal are liquidity uses; no second operating valuation deduction after debt is already in capital.',
                'Cash acquisitions2407.684 are historical; the repeat is hypothetical and only excess over existing gross budget is tested.',
                'Maximum acquisition allocation assumes no other gross investment; actual equipment/WC/maintenance would enlarge the gap.',
                'Growth might be organic; repeat-sized acquisitions are not a required forecast or a scenario probability.',
                'Foreign cash location is not legal restriction; base credit and contingent expansion are distinct and dated.',
                'Stress covenant compliance cannot be inferred from model EBITA; contract EBITDA and qualifying acquisition adjustments differ.'])
    (ROOT / 'tasks/results/p14-cdns-liquidity.json').write_text(json.dumps(out, ensure_ascii=False, indent=2,
        default=lambda v: str(v) if isinstance(v, D) else v) + '\n')
    print(len(checks), 'source/settlement/budget/capital/fingerprint checks; reserve1700; minimum repeat-deal excess', gap['minimumExtraInvestment'])


if __name__ == '__main__':
    main()
