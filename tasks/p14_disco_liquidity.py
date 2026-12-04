"""DISCO full-path cash reserve and gross construction-budget pairing.

Original earnings/FCFF paths are immutable. A dated plan balance is not a
current payable; a cash-retention increase is not an external payment.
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


def allocate_retention(previous_revenue, revenue, total_net, reserve, base_revenue):
    values = [number(v) for v in [previous_revenue, revenue, total_net, reserve, base_revenue]]
    if any(v is None for v in values):
        return None
    previous, current, total, cash, base = values
    if previous <= 0 or base <= 0 or current < previous:
        raise ValueError('Do not presume releases of required cash on revenue decline')
    increase = (current - previous) * cash / base
    other = total - increase
    if other < 0:
        raise ValueError('Cash retention exceeds the original net investment budget')
    return dict(revenueBefore=previous, revenue=current, totalNetInvestment=total,
                retainedCashIncrease=increase, otherNetInvestment=other)


def gross_project_diagnostic(total_net, da_proxy, cash_retention, project_cash, *, charged_in_capital):
    if charged_in_capital is not False:
        raise ValueError('Do not charge the same construction budget again in capital')
    values = [number(v) for v in [total_net, da_proxy, cash_retention, project_cash]]
    if any(v is None for v in values):
        return None
    net, depreciation, cash, project = values
    gross = net + depreciation
    other = gross - cash - project
    if other < 0:
        raise ValueError('Proposed payments do not fit the gross funding budget')
    return dict(totalNetInvestment=net, depreciationProxy=depreciation, grossFundingBudget=gross,
        retainedCashIncrease=cash, hypotheticalGrossProjectPayments=project,
        remainingGrossOtherInvestment=other, diagnosticOnly=True, currentProjectPayable=None)


def main():
    checks, bindings = [], {}

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    original_path = ROOT / 'tasks/results/p14-disco-normalization.json'
    original = json.loads(original_path.read_text())
    audit = json.loads((ROOT / 'tasks/results/p14-disco-normalization-audit.json').read_text())
    check('prior normalization JSON unchanged', sha(original_path) == audit['evidenceHashes'][original_path.name])
    old_code = 'tasks/p14_disco_normalization.py'
    check('prior normalization code unchanged', sha(ROOT / old_code) == audit['hashes'][old_code])
    sources, pages = {}, {}
    for key in ['fs87', 'fy25']:
        source = dict(original['sources'][key]); sources[key] = source
        check(key + ' archived official original hash', sha(source['path']) == source['sha256'])
        pages[key] = subprocess.check_output(['pdftotext', '-layout', source['path'], '-']).decode().split('\f')
    reader_path = Path('/tmp/ai-chain-p14-disco-liquidity/annual-jina.txt')
    reader_body = reader_path.read_text(); reader = compact(reader_body)
    check('fresh official Jina full annual', sources['fs87']['url'] in reader_body and reader_path.stat().st_size > 100000)

    def bind(name, key, page, pattern):
        match = re.search(pattern, compact(pages[key][page - 1]))
        check(name, match is not None)
        bindings[name] = dict(source=key, pdfPage=page, pattern=pattern, matchedText=match.group(0))

    bind('dated management uses72800/16400/32000/34900', 'fs87', 31,
         r'運転資金728億円、設備拡張資金164億円、技術購入予備費320億円、税金・配当の支払い等349億円')
    bind('funding uses operating cash first', 'fs87', 31, r'まず営業キャッシュ・フローで獲得した資金を投入')
    bind('dated Haneda12800 less4515', 'fs87', 35, r'12,8004,515')
    bind('dated Gohara35900 less12873', 'fs87', 35, r'35,90012,873')
    bind('construction continuity and rationalization', 'fs87', 35, r'事業継続の対応力強化及び合理化投資')
    bind('annual depreciation14821', 'fy25', 8, r'Depreciation12,19814,821')
    check('fresh Jina funding uses positively matched', all(v in reader for v in ['運転資金728億円', '設備拡張資金164億円', '技術購入予備費320億円', '配当の支払い等349億円']))
    check('fresh Jina construction amounts positively matched', all(v in reader for v in ['12,8004,515', '35,90012,873', '事業継続の対応力強化']))
    check('fresh Japanese annual depreciation corroborates translation', '減価償却費12,19814,821' in reader)

    first = original['paired']['years'][0]
    base = D(original['chosenWorkingBase']['revenue'])
    first_revenue = base * (1 + D(str(first['growth'])))
    full_envelope = first_revenue - D(str(first['nopat'])) + D(str(first['netReinvestment']))
    quarter = full_envelope / 4
    reserve = D(110000)
    old_reserve = D(original['capital']['assumedOperatingCashBuffer'])
    check('old65bn quarter-expense proxy not full funding', old_reserve == 65000 and D(original['capital']['operatingExpenseQuarterProxy']) == 62975 and quarter > old_reserve)
    check('first-year full funding406.654bn', abs(full_envelope - (first_revenue - D(str(first['fcff'])))) < D('1e-8'))
    check('selected110bn covers quarter envelope', reserve >= quarter)
    rows, previous = [], base
    for prior in original['paired']['years']:
        revenue = previous * (1 + D(str(prior['growth'])))
        row = allocate_retention(previous, revenue, prior['netReinvestment'], reserve, base)
        check('year' + str(prior['year']) + ' retention inside original total', abs(row['retainedCashIncrease'] + row['otherNetInvestment'] - row['totalNetInvestment']) < D('1e-18'))
        check('year' + str(prior['year']) + ' original FCFF unchanged', abs(D(str(prior['nopat'])) - row['totalNetInvestment'] - D(str(prior['fcff']))) < D('1e-8'))
        row.update(year=prior['year'], nopat=prior['nopat'], fcff=prior['fcff'])
        rows.append(row); previous = revenue
    terminal_growth = D(str(original['sourceCaseAssumptions']['terminal_growth']))
    terminal = allocate_retention(previous, previous * (1 + terminal_growth), original['paired']['terminalNetReinvestment'], reserve, base)
    check('terminal growth cash retained inside original budget', terminal['otherNetInvestment'] >= 0)
    check('terminal FCFF identity retained', abs(D(str(original['paired']['terminalNextNopat'])) - terminal['totalNetInvestment'] - D(str(original['paired']['terminalValue'])) * (D(str(original['sourceCaseAssumptions']['wacc'])) - terminal_growth)) < D('1e-8'))

    annual_da = D(14821); annual_revenue = D(original['rawIncome']['revenue']['FY2025'])
    da_proxy = annual_da * first_revenue / annual_revenue
    planned_remaining = sum(D(v['remaining']) for v in original['projects'])
    project = gross_project_diagnostic(first['netReinvestment'], da_proxy, rows[0]['retainedCashIncrease'], planned_remaining, charged_in_capital=False)
    check('dated plan remaining31.312bn not current payable', planned_remaining == 31312 and project['currentProjectPayable'] is None)
    check('gross capex and retained cash reconcile original FCFF', abs(D(str(first['nopat'])) + da_proxy - project['retainedCashIncrease'] - project['hypotheticalGrossProjectPayments'] - project['remainingGrossOtherInvestment'] - D(str(first['fcff']))) < D('1e-8'))
    bridge = D(original['capital']['knownBridge'])
    after = reserve_capital(bridge, reserve)
    value = D(str(original['paired']['conditionalOperatingValue']))
    check('new partial bridge172.343bn', after == D(172343))
    check('reserve assumption difference45bn not new cash fact', D(original['capital']['interceptAfterBuffer']) - after == 45000)
    stress = fixed_cost_stress(first_revenue, '.30', first_revenue * (1 - D(original['chosenWorkingBase']['grossMargin'])),
        D(original['chosenWorkingBase']['sga']) * first_revenue / base, '.30', first['netReinvestment'],
        rows[0]['retainedCashIncrease'], 0, 0, reserve)
    check('fixed-cost stress EBIT37.7016bn', stress['ebit'] == D('37701.600'))
    check('positive stress cash below target', stress['endingCashReserve'] > 0 and stress['shortfallToUnchangedReserveTarget'] > 0 and not stress['actualSolvencyVerified'])
    frozen = json.loads((ROOT / 'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        for path, expected in frozen[group].items():
            check('preserved ' + path, sha(ROOT / path) == expected)
    check('AGENTS preserved', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')
    result = dict(date='2026-10-19', inputAndModelUnit='million JPY', reportUnit='billion JPY', reportDivisor=1000,
        sources=sources, bindings=bindings, freshOfficialJina=dict(path=str(reader_path), sha256=sha(reader_path)),
        acquisition=dict(directCurrentPdf='exit28;847420 of3945542 bytes;incomplete file not used',
            usedArchivedOriginalHashVerified=True, freshReaderUsedFieldsMatched=True, fullCurrentBinaryIdentityClaimed=False),
        checks=checks, checksPassed=len(checks),
        reserve=dict(oldResearchBuffer=old_reserve, oldQuarterExpenseProxy=original['capital']['operatingExpenseQuarterProxy'],
            firstYearRevenue=first_revenue, firstYearNOPAT=first['nopat'], firstYearNetInvestment=first['netReinvestment'],
            firstYearFCFF=first['fcff'], fullAnnualFundingEnvelope=full_envelope, threeMonthEnvelope=quarter,
            selectedInitialReserve=reserve, actualMinimumCash=None, actualNoncashCompensation=None,
            expenseProxyReplacedAsSelector=True, economicCompensationCostRetained=True, actualCashSpendClaimed=False),
        allocation=dict(years=rows, terminal=terminal, initialCashIntensity=reserve / base,
            originalTotalNetInvestmentFcffAndValueUnchanged=True),
        construction=dict(diagnostic=project, planAsOf='2026-03-31', planRemaining=planned_remaining,
            annualDepreciation=annual_da, annualRevenue=annual_revenue, firstYearDepreciationProxy=da_proxy,
            actualCurrentRemaining=None, actualAnnualSchedule=None, diagnosticIsActualSchedule=False,
            diagnosticIsAdditionalFcffDeduction=False, allConstructionClassedAsOptionalGrowth=False),
        capital=dict(datedKnownBridge=bridge, balanceDate='2026-06-30', newReserve=reserve, afterReserve=after,
            unchangedOperatingValue=value, numeratorBeforeOtherU=value + after, priorNumerator=original['conditionalEquityBeforeRemainingU'],
            reserveAssumptionIncrease=reserve - old_reserve, actualValueChangeProven=False,
            scopeIdentity='U_original = 110000 + U_new_other', sameTotalUReclassificationCreatesValue=False,
            residualAdjustment=None, actualCurrentCash=None, actualCurrentShares=None, actualCurrentValue=None),
        stress=stress, stressScope='Operating and original investment budget only; no additional financing/distributions modeled; zero extra flows are scenario exclusions, not verified actual balances.',
        originalNormalizationSHA256=sha(original_path), currentFairValue=None, companyComplete=False, goalComplete=False,
        limits=['110bn is a research budget, not company minimum cash or legal restriction.',
                'Funding envelope includes retained cash and economic compensation; not observed cash spending.',
                'Dated management funds156.1bn are not additional debt or a second deduction for taxes/dividends/project capex.',
                '31.312bn concentration assumes those dated plan amounts remain to be paid after the model start, purely as a coverage diagnostic.',
                'Future project payments already reflected before the model start must be removed from the future envelope, not charged again.',
                'Annual depreciation scaled by revenue is a research gross-budget proxy, not verified TTM depreciation or economic maintenance.',
                'Operating rent remains an expense; do not add the same future rental payments as a capital liability.',
                'Current term deposits, actual tax, grant/NCIs and post-balance capital remain unmatched.'])
    (ROOT / 'tasks/results/p14-disco-liquidity.json').write_text(json.dumps(result, ensure_ascii=False, indent=2,
        default=lambda v: str(v) if isinstance(v, D) else v) + '\n')
    print(len(checks), 'source/budget/capital/fingerprint checks; reserve110bn; partial bridge172.343bn; project diagnostic other gross', project['remainingGrossOtherInvestment'] / 1000)


if __name__ == '__main__':
    main()
