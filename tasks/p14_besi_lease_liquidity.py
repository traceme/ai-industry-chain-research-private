"""BESI lease disclosure coverage and paired reinvestment/liquidity budgets."""
from decimal import Decimal as D, InvalidOperation
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TEMP = Path('/tmp/ai-chain-p14-besi-lease-liquidity')


def number(value):
    if value is None:
        return None
    if isinstance(value, bool):
        raise ValueError('Boolean is not a financial amount')
    try:
        value = D(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError('Invalid financial amount') from exc
    if not value.is_finite():
        raise ValueError('Financial amount must be finite')
    return value


def allocate_net_budget(previous_revenue, revenue, total_net_investment,
                        rou_book_intensity, initial_cash_buffer, base_revenue):
    """Allocate a TOTAL NET budget, not gross ROU additions or cash balances.

    Constant book-ROU/revenue and cash/revenue are research assumptions. Only
    changes consume net investment; initial required cash is reserved in capital.
    No release of other operating assets is assumed to fund a budget shortfall.
    """
    values = list(map(number, (previous_revenue, revenue, total_net_investment,
                              rou_book_intensity, initial_cash_buffer, base_revenue)))
    if any(v is None for v in values):
        return None
    before, after, total, intensity, buffer, base = values
    if before <= 0 or after <= 0 or base <= 0 or intensity < 0 or buffer < 0:
        raise ValueError('Invalid revenue, asset intensity or cash reserve')
    lease = intensity * (after-before)
    cash = buffer/base * (after-before)
    other = total-lease-cash
    if other < 0:
        raise ValueError('Budget requires unverified release of other operating assets')
    return dict(revenueBefore=before, revenue=after, totalNetInvestment=total,
                netLeaseCapital=lease, increaseInRequiredCash=cash,
                otherNetInvestment=other)


def cash_usage_budget(revenue, gross_margin, sga, rd, hedging,
                      da, sbc, cash_capex, cash_development):
    """Working-cost/TTM cash-use diagnostic, not actual cash or a new FCFF.

    Removing SBC here estimates liquidity use only; economic SBC cost remains
    in the unchanged earnings/valuation model. Capex/development are gross costs.
    """
    values = list(map(number, (revenue, gross_margin, sga, rd, hedging,
                              da, sbc, cash_capex, cash_development)))
    if any(v is None for v in values):
        return None
    revenue, margin, sga, rd, hedge, da, sbc, capex, dev = values
    if revenue <= 0 or not D(0) <= margin <= D(1):
        raise ValueError('Invalid revenue or gross margin')
    if any(v < 0 for v in [sga, rd, hedge, da, sbc, capex, dev]):
        raise ValueError('Use positive expense/investment amounts')
    usage = revenue*(1-margin)+sga+rd+hedge-da-sbc+capex+dev
    if usage <= 0:
        raise ValueError('Cash-use diagnostic is not meaningful')
    return usage


def reserve_from_bridge(known_bridge, cash_buffer):
    bridge, buffer = map(number, (known_bridge, cash_buffer))
    if bridge is None or buffer is None:
        return None
    if buffer < 0:
        raise ValueError('Required cash cannot be negative')
    return bridge-buffer


def forward_funding_usage(revenue, nopat, net_investment, noncash_sbc):
    """Same-path unlevered use: revenue - FCFF - noncash SBC.

    Net investment already matches depreciation, capex and WC. No second DA or
    cash-capex adjustment. NOPAT contains the scenario's operating tax budget.
    Financing, distributions and repurchases are outside this diagnostic.
    """
    values = list(map(number, (revenue, nopat, net_investment, noncash_sbc)))
    if any(v is None for v in values):
        return None
    revenue, nopat, investment, sbc = values
    if revenue <= 0 or sbc < 0:
        raise ValueError('Invalid revenue or noncash SBC')
    return revenue-nopat+investment-sbc


def main():
    from pypdf import PdfReader
    annual_path = Path('/tmp/ai-chain-p14-besi-hedge-mapping/annual.pdf')
    half_path = Path('/tmp/ai-chain-p14-besi-normalization/half.pdf')
    q2_path = Path('/tmp/ai-chain-p14-besi-rd/q2.pdf')
    checks = []
    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)
    hashes = {
        'annual': 'b022bfcac53ccb9f6554e8ddf3de353b49f39c5868f9ebf81708044d34398b28',
        'half': '78dc23e51c10a9223c7b56217025907841161fa3cb990ddba2a97383c69da735',
        'q2': 'c7c177c4ee9bc7d9a49ee582ba0a55fb718e87b1a4ff0799494e463e52f44a44',
    }
    for key, path in [('annual', annual_path), ('half', half_path), ('q2', q2_path)]:
        check(key+' official PDF hash', hashlib.sha256(path.read_bytes()).hexdigest() == hashes[key])
    annual, half, q2 = map(PdfReader, [annual_path, half_path, q2_path])
    compact = lambda s: re.sub(r'\s+', ' ', s)
    page = lambda doc, n: compact(doc.pages[n-1].extract_text())
    for label, source, phrase in [
        ('annual revenue, raw thousands', page(annual, 196), 'Revenue 24, 25 591,331 607,473'),
        ('2025 asset opening', page(annual, 220), 'Balance at January 1, 2025 15,130 596 15,726'),
        ('2025 gross ROU additions', page(annual, 220), 'Additions 1,577 234 1,811'),
        ('2025 ROU depreciation', page(annual, 220), 'Depreciation (3,406) (310) (3,716)'),
        ('2025 ROU FX', page(annual, 220), 'Foreign currency translation (107) (14) (121)'),
        ('2025 asset closing', page(annual, 220), 'Balance at December 31, 2025 13,194 506 13,700'),
        ('2024 gross ROU additions', page(annual, 220), 'Additions 1,119 287 1,406'),
        ('2024 depreciation', page(annual, 220), 'Depreciation (3,592) (398) (3,990)'),
        ('2024 FX', page(annual, 220), 'Foreign currency translation 61 7 68'),
        ('half-year asset balances', page(half, 9), 'Right of use assets 12,395 13,700'),
        ('half-year cash payments', page(half, 12), 'Payments of lease liabilities (1,874) (2,225)'),
        ('interim scope is condensed', page(half, 13), 'do not include all the information and disclosures required'),
    ]:
        check(label, phrase in source)
    check('half-year16 pages and quarterly8 pages inspected by keyword coverage', len(half.pages) == 16 and len(q2.pages) == 8)
    coverage = {}
    for name, doc in [('half', half), ('quarterly', q2)]:
        coverage[name] = [dict(pdfPage=i, lines=[line.strip() for line in p.extract_text().splitlines()
            if re.search(r'\bleases?\b|right of use', line, re.I)])
            for i,p in enumerate(doc.pages, 1)
            if re.search(r'\bleases?\b|right of use', p.extract_text(), re.I)]
    jina_path = TEMP/'half-jina.txt'
    jina = compact(jina_path.read_text())
    check('fresh official Jina body matches lease balance and condensed scope',
          all(s in jina for s in ['URL Source: https://www.besi.com/',
                                 'Right of use assets 12,395 13,700',
                                 'do not include all the information and disclosures required']))
    history = {
        'FY2024': dict(open=D('18.242'), additions=D('1.406'), depreciation=D('3.990'), fx=D('.068'), close=D('15.726')),
        'FY2025': dict(open=D('15.726'), additions=D('1.811'), depreciation=D('3.716'), fx=D('-.121'), close=D('13.700')),
    }
    for year,row in history.items():
        check(year+' ROU roll', row['open']+row['additions']-row['depreciation']+row['fx'] == row['close'])
    normal_path = ROOT/'tasks/results/p14-besi-normalization.json'
    tax_path = ROOT/'tasks/results/p14-besi-tax-bridge.json'
    normal = json.loads(normal_path.read_text()); tax = json.loads(tax_path.read_text())
    check('upstream amounts already in million EUR', normal['unit'].startswith('million EUR') and
          D(normal['rawPeriods']['FY2025']['revenue']) == D('591.331'))
    annual_revenue = D(normal['rawPeriods']['FY2025']['revenue'])
    intensity = D('13.700')/annual_revenue
    work = normal['chosenWorkingBase']; base_revenue = D(work['revenue'])
    usage = cash_usage_budget(base_revenue, work['grossMargin'], work['currentSga'],
        work['currentReportedRD'], work['hedgeExpenseBudget'], tax['ttm']['da'],
        tax['cashInputsTTMMillionEUR']['sbc'], -D(tax['cashInputsTTMMillionEUR']['capex']),
        -D(tax['cashInputsTTMMillionEUR']['development']))
    check('cash-use diagnostic', usage == D('431.402'))
    first = normal['paired']['years'][0]
    first_revenue = base_revenue*(1+D(str(first['growth'])))
    first_sbc = D(tax['cashInputsTTMMillionEUR']['sbc'])*first_revenue/base_revenue
    forward_usage = forward_funding_usage(first_revenue,first['nopat'],first['netReinvestment'],first_sbc)
    check('forward funding includes the full same-path reinvestment and scenario tax',
          abs(forward_usage-(first_revenue-D(str(first['fcff']))-first_sbc)) < D('1e-10'))
    buffer = D('160')  # Rounded research budget from the FULL first-year three-month use.
    rows = []; previous = base_revenue
    for source in normal['paired']['years']:
        revenue = previous*(1+D(str(source['growth'])))
        row = allocate_net_budget(previous, revenue, source['netReinvestment'],
                                  intensity, buffer, base_revenue)
        check('year'+str(source['year'])+' no duplicated net investment',
              row['netLeaseCapital']+row['increaseInRequiredCash']+row['otherNetInvestment'] == row['totalNetInvestment'])
        check('year'+str(source['year'])+' original FCFF independently reconciled',
              abs(D(str(source['nopat']))-row['netLeaseCapital']-row['increaseInRequiredCash']
                  -row['otherNetInvestment']-D(str(source['fcff']))) < D('1e-10'))
        row.update(year=source['year'], nopat=source['nopat'], fcff=source['fcff'])
        rows.append(row); previous = revenue
    terminal_revenue = previous*(1+D(str(normal['sourceCaseAssumptions']['terminal_growth'])))
    terminal = allocate_net_budget(previous, terminal_revenue, normal['paired']['terminalNetReinvestment'],
                                   intensity, buffer, base_revenue)
    check('terminal allocation retained', terminal['otherNetInvestment'] >= 0)
    check('terminal cash and growth pairing retained',
          abs(D(str(normal['paired']['terminalNextNopat']))-terminal['totalNetInvestment']
              -D(str(normal['paired']['terminalValue']))
              *(D(str(normal['sourceCaseAssumptions']['wacc']))
                -D(str(normal['sourceCaseAssumptions']['terminal_growth'])))) < D('1e-10'))
    known_bridge = D('134.877'); after = reserve_from_bridge(known_bridge, buffer)
    check('initial reserve deducted exactly once', after == D('-25.123'))
    baseline = json.loads((ROOT/'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        for path,expected in baseline[group].items():
            check('unchanged: '+path, hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == expected)
    result = dict(date='2026-10-19', unit='million EUR unless ratios', sourceFingerprints=hashes,
        sourceJinaSHA256=hashlib.sha256(jina_path.read_bytes()).hexdigest(),
        sourcePDFPages=dict(annual=[196,219,220],half=[9,12,13],quarterly=[6,7]),
        inspectedCoverage=coverage, historicalROU=history,
        halfROU=dict(open='13.700',close='12.395',netChange='-1.305',
                     additionsH12026=None,additionsH12025=None,actualTTMNewROU=None),
        sourceScopeConclusion='No ROU additions/depreciation/FX roll in inspected16-page interim report or8-page quarterly supplement; not a claim that no other source can ever disclose it.',
        chosenLeaseBudget=dict(annualRevenue=annual_revenue,rouBookIntensity=intensity,
            premise='Constant book ROU/revenue proxy; not physical capacity or observed renewal rate',
            historicalTTMNewROUIsGateForHistoricalCashReconstruction=True,
            historicalTTMNewROUIsGateForConditionalForwardBudget=False),
        cashUsageDiagnostic=dict(workingCost='457.540',da='38.564',sbc='17.720',
            cashCapex='6.396',cashDevelopment='23.750',annualBudget=usage,threeMonthBudget=usage/4,
            fullForwardFirstYearRevenue=first_revenue,fullForwardFirstYearNoncashSBCBudget=first_sbc,
            fullForwardFirstYearFundingUsage=forward_usage,fullForwardFirstYearThreeMonths=forward_usage/4,
            selectedInitialCashBuffer=buffer,actualMinimumCash=None,
            note='TTM-adjustment diagnostic is not the reserve selector; select160 from full first-year same-path FCFF/tax/reinvestment less explicit noncash SBC budget. Excludes financing/distributions; no actual cash or new FCFF.'),
        budgetAllocation=dict(years=rows,terminal=terminal,originalTotalNetInvestmentAndFcffUnchanged=True,
            leaseRepaymentExtraDeduction=False,fullCashBalanceExtraDeductionEachYear=False),
        conditionalCapital=dict(balanceDate='2026-06-30',knownFinancingBridge=known_bridge,
            requiredCashBudget=buffer,knownBridgeAfterReserve=after,
            unchangedOperatingValue=normal['paired']['conditionalOperatingValue'],
            numeratorBeforeHAndOtherU=D(str(normal['paired']['conditionalOperatingValue']))+after,
            identity='old U_cap = 160 + U_other, at the same scope/date; no value created by relabelling',
            residualHedgePV=None,otherCapitalU=None,currentEquityValue=None,currentPerShareValue=None),
        upstreamFingerprints={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in [normal_path,tax_path]},
        sourceAndBudgetChecks=checks,checksPassed=len(checks),
        remaining=['Actual operating tax/hedge settlement and current capital',
                   'Half-year gross ROU additions if reconstructing actual TTM FCFF',
                   'Evidence that the selected cash/lease intensity and remaining investment can support the same business output'],
        originalModelValuesChanged=False,actualTTMFCFF=None,currentFairValue=None,companyComplete=False,goalComplete=False)
    (ROOT/'tasks/results/p14-besi-lease-liquidity.json').write_text(json.dumps(
        result,ensure_ascii=False,indent=2,default=lambda x:str(x) if isinstance(x,D) else x)+'\n')
    print(len(checks),'checks; first-year net lease/cash/other allocation',
          rows[0]['netLeaseCapital'],rows[0]['increaseInRequiredCash'],rows[0]['otherNetInvestment'])
    print('160 liquidity research budget; known bridge after reserve',after,'; actual TTM lease/current value remain unknown')


if __name__ == '__main__':
    main()
