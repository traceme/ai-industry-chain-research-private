"""Forward, reinvestment-linked BESI scenarios; not a verified current valuation."""
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Case:
    name: str
    growth: float
    tax: float
    wacc: float
    incremental_return: float
    terminal_return: float
    terminal_growth: float = .03
    first_growth: float | None = None


def terminal_value(next_nopat, growth, wacc, return_on_capital):
    if not all(math.isfinite(x) for x in (next_nopat, growth, wacc, return_on_capital)):
        raise ValueError('Nonfinite input')
    if next_nopat <= 0 or growth < 0 or wacc <= growth or return_on_capital <= growth:
        raise ValueError('Unsupported terminal cash flow')
    reinvestment = next_nopat * growth / return_on_capital
    return (next_nopat - reinvestment) / (wacc - growth)


def evaluate(ebit, case):
    if not all(math.isfinite(x) for x in (ebit, case.growth, case.tax, case.wacc,
                                         case.incremental_return, case.terminal_return,
                                         case.terminal_growth)):
        raise ValueError('Nonfinite input')
    if ebit <= 0 or not 0 <= case.tax < 1 or case.incremental_return <= 0 or case.growth <= -1:
        raise ValueError('Invalid operating assumption')
    if case.first_growth is not None and (not math.isfinite(case.first_growth) or case.first_growth <= -1):
        raise ValueError('Invalid first-year shock')
    terminal_value(ebit, case.terminal_growth, case.wacc, case.terminal_return)
    nopat = ebit * (1 - case.tax)
    years = []
    for year in range(1, 11):
        fade = max(0, year - 5) / 5
        growth = case.growth + (case.terminal_growth - case.growth) * fade
        if year == 1 and case.first_growth is not None:
            growth = case.first_growth
        roc = case.incremental_return + (case.terminal_return - case.incremental_return) * fade
        nopat *= 1 + growth
        # An annual end-of-year cash convention, not a construction timing model.
        # Contraction does not automatically release cash from sunk assets.
        rate = max(growth, 0) / roc
        reinvestment = nopat * rate
        fcff = nopat - reinvestment
        years.append(dict(year=year, growth=growth, incrementalReturn=roc, nopat=nopat,
                          reinvestmentRate=rate, netReinvestment=reinvestment,
                          fcff=fcff, presentValue=fcff/(1+case.wacc)**year))
    next_nopat = nopat * (1 + case.terminal_growth)
    tv = terminal_value(next_nopat, case.terminal_growth, case.wacc, case.terminal_return)
    pv_terminal = tv/(1+case.wacc)**10
    operating_value = sum(x['presentValue'] for x in years) + pv_terminal
    return dict(name=case.name, assumptions=case.__dict__, years=years,
                terminalNextNopat=next_nopat,
                terminalNetReinvestment=next_nopat*case.terminal_growth/case.terminal_return,
                terminalValue=tv, terminalPresentValue=pv_terminal,
                conditionalOperatingValue=operating_value,
                terminalShare=pv_terminal/operating_value,
                actualCurrentFairValue=None)


def main():
    tax_path = ROOT/'tasks/results/p14-besi-tax-bridge.json'
    archive_path = ROOT/'tasks/results/p13-fiftieth-batch-besi.json'
    tax = json.loads(tax_path.read_text())
    archive = json.loads(archive_path.read_text())
    ebit = float(tax['ttm']['ebit'])
    cases = [
        Case('收缩压力', 0, .258, .10, .20, .10, first_growth=-.30),
        Case('温和增长', .10, .258, .10, .20, .10),
        Case('持续增长', .20, .20, .10, .30, .15),
        Case('强增长与高回报', .3418, .145, .08, .50, .20),
        Case('强增长但折现率提高', .3418, .145, .10, .50, .20),
    ]
    rows = [evaluate(ebit, c) for c in cases]
    balance = archive['balance']
    cash_deposits = (balance['cash']+balance['deposits'])/1000
    debt = balance['debtFair']/1000
    leases = (balance['currentLease']+balance['noncurrentLease'])/1000
    known_bridge = cash_deposits-debt-leases
    shares = archive['calculations']['outstandingJune']/1_000_000
    archived_price = 163.40
    reference_market_cap = shares*archived_price
    operating_reference_intercept = reference_market_cap-known_bridge
    for row in rows:
        row['conditionalEquityValueBeforeUnknownU'] = row['conditionalOperatingValue']+known_bridge
        row['breakEvenUAgainstArchivedQuote'] = row['conditionalOperatingValue']-operating_reference_intercept
    result = dict(
        reviewDate='2026-10-18', unit='million EUR, except rates, shares and quoted EUR/share',
        status='conditional_forward_model_only', baseEbit=ebit, basePeriod='TTM ended 2026-06-30',
        scope='BESI consolidated operating business; no attribution to hybrid bonding',
        sourceHashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                      for p in (tax_path, archive_path)},
        sources=tax['sources'],
        methodSource='https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/termvalueexreturns.htm',
        historicalNetReinvestmentBeforeUnknownLease=float(tax['ttm']['wcCash'])*-1
            - float(tax['ttm']['da']) - float(tax['cashInputsTTMMillionEUR']['capex'])
            - float(tax['cashInputsTTMMillionEUR']['development']),
        formula='FCFF_t = NOPAT_t * (1 - max(g_t,0)/RONIC_t); year-end flows; years 6-10 fade to terminal.',
        assumptions=['Growth is NOPAT growth at constant scenario tax; not a sales forecast.',
                     'RONIC is an assumed return on incremental capital, not a measured historical ROIC.',
                     'Net reinvestment replaces, rather than supplements, capex/development/ROU less D&A plus working capital.',
                     'Maintenance replacement is assumed covered by depreciation within net reinvestment; no costless gross capex claim.',
                     'Reported EBIT retains SBC as an economic cost; no second SBC deduction or automatic share count addition.',
                     'Lease debt convention: investment budget includes new ROU; financing interest/principal are excluded from FCFF.',
                     'No growth from unmodeled margin expansion or acquisitions; large new acquisition costs would invalidate the paths.',
                     'No probabilities; 34.18% is an archived one-year revenue consensus, extended to profit for five years solely as a strong assumption.'],
        equityBridge=dict(balanceDate='2026-06-30', quoteDate='2026-10-15',
                         quoteSource=archive['sources']['market']['url'], archivedPrice=archived_price,
                         outstandingSharesMillion=shares, cashAndDeposits=cash_deposits,
                         debtFairValue=debt, leaseLiabilities=leases, knownNetAssetBridge=known_bridge,
                         formula='conditional equity = operating value + 134.877 - U',
                         unknownU='required/unavailable cash + other claims - additional nonoperating assets; also all post-balance changes',
                         U=None, actualCurrentEquityValue=None,
                         referenceMarketCap=reference_market_cap,
                         operatingReferenceIntercept=operating_reference_intercept,
                         caveat='Cross-date historical comparison only; U is not silently zero; no new market quote.'),
        cases=rows, companyComplete=False, goalComplete=False,
    )
    output=ROOT/'tasks/results/p14-besi-conditional-dcf.json'
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for r in rows:
        print(f"{r['name']}: operating value {r['conditionalOperatingValue']:.3f}; terminal share {r['terminalShare']:.2%}; U* {r['breakEvenUAgainstArchivedQuote']:.3f}")


if __name__ == '__main__':
    main()
