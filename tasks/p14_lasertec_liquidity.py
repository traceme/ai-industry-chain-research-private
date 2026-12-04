"""Lasertec forward cash reserve, reinvestment allocation and funding stress.

The reserve is a research budget. Dated unused credit is not cash or equity;
retained operating cash is not expenditure, and unknown SBC is not zero SBC.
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


def allocate_cash(previous_revenue, revenue, total_net, wc_intensity, reserve, base_revenue):
    values = [number(v) for v in [previous_revenue, revenue, total_net, wc_intensity, reserve, base_revenue]]
    if any(v is None for v in values):
        return None
    previous, current, total, intensity, cash, base = values
    if previous <= 0 or current < previous or base <= 0:
        raise ValueError('Growth-budget allocation cannot presume operating-asset releases')
    wc = (current - previous) * intensity
    increase_cash = (current - previous) * cash / base
    other = total - wc - increase_cash
    if other < 0:
        raise ValueError('Insufficient total net budget; do not invent asset releases')
    return dict(revenueBefore=previous, revenue=current, totalNetInvestment=total,
                selectedWorkingCapitalIncrease=wc, retainedOperatingCashIncrease=increase_cash,
                otherNetInvestment=other)


def funding_envelope(revenue, nopat, net_investment, quarter_fraction, extra_advance_gap, principal):
    values = [number(v, signed=(i == 1)) for i, v in enumerate(
        [revenue, nopat, net_investment, quarter_fraction, extra_advance_gap, principal])]
    if any(v is None for v in values):
        return None
    revenue, nopat, investment, fraction, gap, repayment = values
    if revenue <= 0 or not D(0) < fraction <= D(1):
        raise ValueError('Positive revenue and fraction of one year required')
    annual = revenue - nopat + investment
    if annual < 0:
        raise ValueError('Funding envelope is not meaningful')
    return dict(annualFundingEnvelope=annual, quarterFundingEnvelope=annual * fraction,
                extraAdvanceGap=gap, datedLeasePrincipal=repayment,
                combinedFundingEnvelope=annual * fraction + gap + repayment)


def reserve_capital(known_bridge, reserve):
    bridge, cash = number(known_bridge, signed=True), number(reserve)
    return None if bridge is None or cash is None else bridge - cash


def draw_credit(cash, debt, draw, unused_limit, *, availability_verified):
    if availability_verified is None:
        return None
    if availability_verified is not True:
        raise ValueError('Credit availability must be explicitly verified for this illustration')
    values = [number(v) for v in [cash, debt, draw, unused_limit]]
    if any(v is None for v in values):
        return None
    cash, debt, draw, limit = values
    if draw > limit:
        raise ValueError('Draw exceeds verified unused facility')
    return dict(cashAfter=cash + draw, debtAfter=debt + draw,
                unusedAfter=limit - draw, netAssetsUnchanged=cash - debt)


def fixed_cost_stress(revenue, decline, cogs, sga, tax_rate, total_net,
                      baseline_cash_increase, extra_advance_gap, principal, starting_cash_reserve):
    values = [number(v) for v in [revenue, decline, cogs, sga, tax_rate, total_net,
              baseline_cash_increase, extra_advance_gap, principal, starting_cash_reserve]]
    if any(v is None for v in values):
        return None
    revenue, decline, cogs, sga, tax, total, cash_growth, gap, repayment, reserve = values
    if revenue <= 0 or not D(0) <= decline <= D(1) or not D(0) <= tax <= D(1) or cash_growth > total:
        raise ValueError('Invalid stress assumptions')
    stressed_revenue = revenue * (1 - decline)
    ebit = stressed_revenue - cogs - sga
    tax_budget = max(ebit, D(0)) * tax  # No automatic cash refund on losses.
    nopat = ebit - tax_budget
    fcff_with_original_retention = nopat - total
    # Keep the initial reserve target; no growth top-up or asset release on decline.
    non_cash_retention_investment = total - cash_growth
    funding_flow = nopat - non_cash_retention_investment - gap - repayment
    ending_cash = reserve + funding_flow
    return dict(revenue=stressed_revenue, fixedCOGS=cogs, fixedSGA=sga, ebit=ebit,
        taxBudget=tax_budget, nopat=nopat, originalTotalNetInvestment=total,
        baselineRetainedCashIncreaseRemoved=cash_growth,
        investmentExcludingCashRetention=non_cash_retention_investment,
        fcffWithOriginalRetention=fcff_with_original_retention,
        extraAdvanceGap=gap, financingPrincipal=repayment, fundingCashChange=funding_flow,
        startingCashReserve=reserve, endingCashReserve=ending_cash,
        shortfallToUnchangedReserveTarget=max(reserve - ending_cash, D(0)),
        negativeCash=ending_cash < 0, actualSolvencyVerified=False)


def main():
    checks, bindings = [], {}

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    source = dict(json.loads((ROOT / 'tasks/results/p13-forty-ninth-batch-lasertec.json').read_text())['sources']['annual'])
    check('official annual original hash', sha(source['path']) == source['sha256'])
    pages = subprocess.check_output(['pdftotext', '-layout', source['path'], '-']).decode().split('\f')
    jina_path = Path('/tmp/ai-chain-p14-lasertec-liquidity/annual-jina.txt')
    jina = compact(jina_path.read_text())
    check('fresh official annual Jina full body', source['url'] in jina_path.read_text() and jina_path.stat().st_size > 100000)

    def bind(name, page, pattern):
        match = re.search(pattern, compact(pages[page - 1]))
        check(name, match is not None)
        bindings[name] = dict(pdfPage=page, matchedText=match.group(0), pattern=pattern)

    bind('manufacturing and R&D funding needs', 20, r'材料費、外注費及び労務費.*?研究開発投資')
    bind('work in process funding demand', 20, r'仕掛品への支出.*?資金需要が大きく')
    bind('two-bank facility policy', 20, r'取引銀行2行と貸出コミットメント契約')
    bind('dated facility total40000', 70, r'貸出コミットメントの総額40,000百万円40,000百万円')
    bind('dated draw row is dash not invented current cash', 70, r'借入実行残高[−-][−-]')
    bind('dated unused facility40000', 70, r'差引額40,00040,000')
    bind('cash flow planning policy', 74, r'資金計画を作成・更新.*?手元流動性の維持')
    bind('June cash deposits and equivalent91503', 74, r'現金及び預金勘定86,087百万円91,503百万円現金及び現金同等物86,08791,503')
    bind('next-year lease principal44', 90, r'1年以内に返済予定のリース債務4244')
    bind('long lease103', 90, r'リース債務\(1年以内に返済予定のものを除く。\)135103')
    bind('lease total147', 90, r'合計178147')
    check('Jina funding policy positive match', all(v in jina for v in ['取引銀行2行', '仕掛品への支出', '資金計画を作成・更新', '40,000', '91,503']))

    prior_audit = json.loads((ROOT / 'tasks/results/p14-lasertec-awards-audit.json').read_text())
    prior_paths = ['tasks/results/p14-lasertec-normalization.json', 'tasks/results/p14-lasertec-equity-events.json', 'tasks/results/p14-lasertec-awards.json']
    previous_hashes = {}
    for path in prior_paths:
        expected = prior_audit['evidenceHashes'].get(path)
        if expected is None:
            expected = json.loads((ROOT / 'tasks/results/p14-lasertec-awards.json').read_text())['evidenceHashes'][path]
        previous_hashes[path] = sha(ROOT / path)
        check('prior financial JSON preserved ' + path, previous_hashes[path] == expected)
    normal = json.loads((ROOT / prior_paths[0]).read_text())
    awards = json.loads((ROOT / prior_paths[2]).read_text())
    base = D(normal['chosenWorkingBase']['revenue']); first = normal['result']['years'][0]
    first_revenue = base * (1 + D(str(first['growth'])))
    envelope = funding_envelope(first_revenue, first['nopat'], first['netReinvestment'], '.25', 21120, 44)
    check('full same-path annual funding envelope', abs(envelope['annualFundingEnvelope'] - (first_revenue - D(str(first['fcff'])))) < D('1e-9'))
    reserve = D(80000)
    check('selected80b research budget covers conditional envelope', reserve >= envelope['combinedFundingEnvelope'])
    wc_intensity = D(normal['funding']['selectedBookFundingStock']) / D(normal['income']['revenue']['FY2026'])
    rows, previous = [], base
    for original in normal['result']['years']:
        revenue = previous * (1 + D(str(original['growth'])))
        row = allocate_cash(previous, revenue, original['netReinvestment'], wc_intensity, reserve, base)
        check('year' + str(original['year']) + ' original total allocation', abs(row['selectedWorkingCapitalIncrease'] + row['retainedOperatingCashIncrease'] + row['otherNetInvestment'] - row['totalNetInvestment']) < D('1e-18'))
        check('year' + str(original['year']) + ' FCFF not reduced twice', abs(D(str(original['nopat'])) - row['totalNetInvestment'] - D(str(original['fcff']))) < D('1e-9'))
        row.update(year=original['year'], nopat=original['nopat'], fcff=original['fcff'])
        rows.append(row); previous = revenue
    terminal_growth = D(str(normal['originalAssumptions']['terminal_growth']))
    terminal = allocate_cash(previous, previous * (1 + terminal_growth), normal['result']['terminalNetReinvestment'], wc_intensity, reserve, base)
    check('terminal cash and other investment included', terminal['retainedOperatingCashIncrease'] > 0 and terminal['otherNetInvestment'] >= 0)
    check('terminal cash flow identity unchanged', abs(D(str(normal['result']['terminalNextNopat'])) - terminal['totalNetInvestment'] - D(str(normal['result']['terminalValue'])) * (D(str(normal['originalAssumptions']['wacc'])) - terminal_growth)) < D('1e-8'))
    bridge = D(awards['capital']['afterApprovedBonus'])
    after = reserve_capital(bridge, reserve)
    check('initial reserve once and negative partial bridge retained', after == D('-7121.219969'))
    operating_value = D(str(normal['result']['conditionalOperatingValue']))
    gross_assets_claims_before_lease = bridge + D(147)
    check('gross claims envelope is not net capital bridge', gross_assets_claims_before_lease - reserve == D('-6974.219969'))
    stressed = fixed_cost_stress(first_revenue, '.30', first_revenue * (1 - D(normal['chosenWorkingBase']['grossMargin'])),
        D(normal['chosenWorkingBase']['sga']) * first_revenue / base, '.30', first['netReinvestment'],
        rows[0]['retainedOperatingCashIncrease'], 21120, 44, reserve)
    check('decline30 fixed-cost EBIT34408', stressed['ebit'] == D(34408))
    check('stress cash retention removed once', abs(stressed['fundingCashChange'] - D('-18382.34241129213')) < D('1e-9'))
    check('positive cash does not mean target restored', stressed['endingCashReserve'] > 0 and stressed['shortfallToUnchangedReserveTarget'] > 0 and not stressed['actualSolvencyVerified'])
    example = draw_credit(91503, 147, 10000, 40000, availability_verified=True)
    check('credit cash and debt paired without equity gain', example['cashAfter'] - example['debtAfter'] == 91356)
    check('unknown current availability not assumed', draw_credit(91503, 147, 10000, 40000, availability_verified=None) is None)
    frozen = json.loads((ROOT / 'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        for path, expected in frozen[group].items():
            check('preserved ' + path, sha(ROOT / path) == expected)
    check('AGENTS unchanged', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')
    output = dict(date='2026-10-19', unit='million JPY', source=dict(source, reviewDate='2026-10-19',
        freshJina=dict(path=str(jina_path), sha256=sha(jina_path))), bindings=bindings,
        checks=checks, checksPassed=len(checks), datedCredit=dict(date='2026-06-30', banks=2,
            total=40000, drawnReported=None, drawnCell='dash', unusedReported=40000,
            currentAvailability=None, currentCovenantsVerified=False, currentMaturityVerified=False,
            unusedCreditAddedToEquity=False),
        envelope=dict(envelope, firstYearRevenue=first_revenue, firstYearNOPAT=first['nopat'],
            firstYearNetInvestment=first['netReinvestment'], firstYearFCFF=first['fcff'],
            selectedInitialReserve=reserve, actualMinimumCash=None, actualNoncashAwardExpense=None,
            recurringCompensationRetainedAsEconomicCashSettlementBudget=True,
            actualCashSpendClaimed=False, reportedProvisionAddbacksUsedAsSbc=False),
        allocation=dict(years=rows, terminal=terminal, cashIntensity=reserve / base,
            workingCapitalIntensity=wc_intensity, originalFcffAndOperatingValueUnchanged=True,
            firstYearGrossOtherInvestment=rows[0]['otherNetInvestment'] + D(normal['funding']['assumedFirstYearDAReplacement']),
            reserveGrowthIsSpentCash=False),
        capital=dict(previousPartialBridge=bridge, initialReserve=reserve, afterReserve=after,
            unchangedOperatingValue=operating_value, numeratorBeforeAwardAndOtherU=operating_value + after,
            grossDatedAssetsAndClaimsBeforeLease=gross_assets_claims_before_lease,
            grossDatedEnvelopeLessReserve=gross_assets_claims_before_lease - reserve,
            datedOrdinaryShares=89706615, shareDate='2026-08-31',
            oldUIdentity='U_previous_remaining = 80000 + U_other',
            awardNetAdjustment=None, otherCapitalAdjustment=None, actualCurrentCash=None,
            actualCurrentShares=None, actualCurrentPerShare=None, negativeBridgeMeansCurrentBankDeficit=False),
        stress=stressed, creditDrawingIllustration=example, originalInputHashes=previous_hashes,
        currentFairValue=None, companyComplete=False, goalComplete=False,
        limits=['Three-month interruption plus additional advance gap is a research stress, not a company cash-minimum policy or probability.',
                'Revenue-minus-FCFF envelope includes cash retention; it is deliberately not presented as observed spending or a precise current funding need.',
                'Initial required cash is a capital reserve; future increments are allocated inside the original total net investment.',
                'No release of WIP/receivables or required cash is assumed on revenue decline; positive ending cash does not restore the reserve target.',
                'Lease principal is a liquidity use and a matching reduction in debt, not another valuation deduction beyond the147 debt already counted.',
                'Current capital, award claims, cash taxes, grant settlement and revenue/acceptance dates remain unmatched.'])
    (ROOT / 'tasks/results/p14-lasertec-liquidity.json').write_text(json.dumps(output, ensure_ascii=False, indent=2,
        default=lambda v: str(v) if isinstance(v, D) else v) + '\n')
    print(len(checks), 'source/budget/capital/fingerprint checks; reserve', reserve,
          '; partial capital', after, '; first-year other net investment', rows[0]['otherNetInvestment'])


if __name__ == '__main__':
    main()
