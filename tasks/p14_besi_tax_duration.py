"""Reconcile disclosed finite tax assets and tax exposure of existing BESI paths.

No new growth paths, assumed expiry tax rate, current valuation or DTA cash add-on.
"""
import argparse
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ANNUAL_URL = 'https://view.publitas.com/60602/2853139/pdfs/31ed4b55-0aa2-4bf7-ac62-a9d6983b4d99.pdf'
TAX_URL = 'https://business.gov.nl/finance-and-taxes/deductibles-and-schemes/how-to-use-the-innovation-box/'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def tax_change(path, change, terminal_only=False):
    """Hold pretax EBIT, physical investment and financing fixed as tax changes.

    RONIC is AFTER tax, so it must change with tax when pretax capital productivity
    stays fixed. Do not treat tax-driven NOPAT contraction as disinvestment.
    """
    a = path['assumptions']
    tax, wacc, growth = a['tax'], a['wacc'], a['terminal_growth']
    new_tax = tax + change
    if not all(math.isfinite(x) for x in [tax, change, wacc, growth, a['terminal_return']]):
        raise ValueError('Nonfinite tax/terminal assumption')
    if not 0 <= tax < 1 or not 0 <= new_tax < 1 or wacc <= growth:
        raise ValueError('Invalid tax/terminal assumption')
    if len(path['years']) != 10:
        raise ValueError('Expected original ten-year path')
    rows = []
    for year in path['years']:
        ebit = year['nopat'] / (1-tax)
        delta = 0 if terminal_only else change
        tax_used = tax + delta
        nopat = ebit * (1-tax_used)
        investment = year['netReinvestment']
        fcff = nopat-investment
        rows.append(dict(year=year['year'], ebit=ebit, tax=tax_used,
                         nopat=nopat, netReinvestment=investment, fcff=fcff,
                         cashChange=fcff-year['fcff'],
                         incrementalReturn=year['incrementalReturn']*(1-tax_used)/(1-tax),
                         presentValue=fcff/(1+wacc)**year['year']))
    terminal_ebit = path['terminalNextNopat']/(1-tax)
    terminal_nopat = terminal_ebit*(1-new_tax)
    terminal_investment = path['terminalNetReinvestment']
    terminal_fcff = terminal_nopat-terminal_investment
    tv = terminal_fcff/(wacc-growth)
    value = sum(y['presentValue'] for y in rows)+tv/(1+wacc)**10
    return dict(name=path['name'], originalTax=tax, taxChange=change,
                terminalOnly=terminal_only, years=rows,
                terminalNextEbit=terminal_ebit, terminalNextNopat=terminal_nopat,
                terminalNetReinvestment=terminal_investment,
                terminalReturn=a['terminal_return']*(1-new_tax)/(1-tax),
                conditionalOperatingValue=value,
                operatingValueChange=value-path['conditionalOperatingValue'],
                currentFairValue=None)


def main():
    import fitz
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-dir', type=Path,
                        default=Path('/tmp/ai-chain-p14-besi-tax-duration'))
    args = parser.parse_args()
    pdf = args.source_dir/'annual.pdf'
    index = args.source_dir/'index.txt'
    explainer = args.source_dir/'innovation-box.txt'
    assert sha(pdf) == 'b022bfcac53ccb9f6554e8ddf3de353b49f39c5868f9ebf81708044d34398b28'
    doc = fitz.open(pdf)
    pages = {n: re.sub(r'\s+', ' ', doc[n-1].get_text()) for n in [233,234,235,236]}
    checks = []
    def evidence(name, condition):
        assert condition, name
        checks.append(name)
    evidence('official index links issuer annual report', 'https://view.publitas.com/cfreport/besi-annual-report-2025/' in index.read_text())
    evidence('Swiss balances in exact thousand table', 'Swiss tax credits 21,810 28,067' in pages[233])
    evidence('Swiss movement loss and FX in exact thousand table', 'Swiss tax credits 28,067 (6,314) - - 57 21,810' in pages[234])
    evidence('total deferred tax movement', 'Total 21,247 (7,289) (651) 912 41 14,260' in pages[234])
    evidence('old canton reserve last amortization2024', 'The last amortization occurred in 2024' in pages[235])
    evidence('federal reserve equal instalments2020-2029', 'years 2020 up to and including 2029' in pages[235] and 'equal installments' in pages[235])
    evidence('new canton asset five years, not explicit end date', 'dynamically amortized over a period of five years' in pages[235])
    evidence('new canton asset initially23.5', 'deferred tax asset of € 23.5 million at December 31, 2024' in pages[235])
    evidence('restructuring current charge8.0', 'current tax expense of € 8.0 million in 2024' in pages[235])
    evidence('Swiss utilization rounded6.3', 'utilized € 6.3 million' in pages[235])
    evidence('Dutch qualified rate9pct', 'tax rate of 9%' in pages[235])
    evidence('company extension only through2027', 'January 1, 2023 up to and including 2027' in pages[235])
    evidence('US loss asset exhausted', 'fully utilized in 2025' in pages[235])
    evidence('current/deferred charge pair', 'Current 15,018 25,106 Deferred 7,289 (18,578) Total 22,307 6,528' in pages[236])
    evidence('foreign statutory differential retained', 'Foreign tax rate differential (18,420)' in pages[236])
    evidence('incentive total is not solely Dutch', 'Tax incentive (4,149)' in pages[236] and 'preferential tax rate in Singapore' in pages[236])
    evidence('not PillarTwo scope as of annual', 'currently not in scope of Pillar Two' in pages[236])
    evidence('official explainer qualified income, not group rate', '9% corporate income tax over the profits listed in the innovation box' in explainer.read_text())
    reconciliation = dict(swissOpening=D('28.067'), swissPnlReduction=D('6.314'),
                          swissFX=D('0.057'), swissClosing=D('21.810'),
                          currentTaxExpense=D('15.018'), deferredTaxExpense=D('7.289'),
                          totalTaxExpense=D('22.307'), taxIncentiveTotal=D('4.149'),
                          foreignRateDifferential=D('18.420'))
    evidence('Swiss roll forward exact', reconciliation['swissOpening']-reconciliation['swissPnlReduction']+reconciliation['swissFX']==reconciliation['swissClosing'])
    evidence('current plus deferred equals expense', reconciliation['currentTaxExpense']+reconciliation['deferredTaxExpense']==reconciliation['totalTaxExpense'])
    reconciliation['otherDeferredCharge'] = reconciliation['deferredTaxExpense']-reconciliation['swissPnlReduction']
    reconciliation['currentPlusSwissCharge'] = reconciliation['currentTaxExpense']+reconciliation['swissPnlReduction']
    paths_file = ROOT/'tasks/results/p14-besi-conditional-dcf.json'
    original = json.loads(paths_file.read_text())
    rows = []
    for path in original['cases']:
        all_years = tax_change(path, .01)
        terminal = tax_change(path, .01, terminal_only=True)
        rows.append(dict(name=path['name'], originalTax=path['assumptions']['tax'],
                         originalOperatingValue=path['conditionalOperatingValue'],
                         lossPerOnePointAllYears=-all_years['operatingValueChange'],
                         lossPerOnePointTerminalOnly=-terminal['operatingValueChange'],
                         allYears=all_years, terminalOnly=terminal))
    result = dict(reviewDate='2026-10-19', unit='million EUR unless rates',
                  sources=dict(annual=dict(url=ANNUAL_URL, sha256=sha(pdf), pdfPages=[233,234,235,236],
                                           period='FY2025', verifiedAt='2026-10-19', nature='实绩/发行人一手；与旧年报同源'),
                               officialTaxExplainer=dict(url=TAX_URL, sha256=sha(explainer),
                                                         verifiedAt='2026-10-19', nature='政府一手；一般制度，不证明公司续期'),
                               index=dict(url='https://www.besi.com/investor-relations/financial-reports-and-publications/financial-reports/', sha256=sha(index))),
                  sourceChecks=checks, sourceCheckCount=len(checks),
                  reconciliation={k:str(v) for k,v in reconciliation.items()},
                  finiteArrangements=dict(dutchCompanyThrough=2027, dutchQualifiedRate=.09,
                      oldSwissCantonLastYear=2024, swissFederalLastYear=2029,
                      newSwissCantonYears=5, newSwissCantonEndYear=None,
                      dutchCompanyAfter2027Confirmed=None, swissAnnualRealizationSchedule=None),
                  originalModelSHA256=sha(paths_file), modelValuesChanged=False,
                  taxDiagnostic='A +1 percentage-point change is a unit exposure, not a new tax forecast. Pretax EBIT and investment budgets fixed; after-tax RONIC changes consistently.',
                  sensitivityRows=rows, deltaDtaAddedToValue=None,
                  normalizedOperatingCashTax=None, currentFairValue=None,
                  companyComplete=False, goalComplete=False)
    out=ROOT/'tasks/results/p14-besi-tax-duration.json'
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(checks)} source/accounting checks; Swiss 28.067 - 6.314 + 0.057 =21.810; five existing paths audited')
    for row in rows:
        print(f"{row['name']}: +1pp all-years loss {row['lossPerOnePointAllYears']:.3f}; terminal-only {row['lossPerOnePointTerminalOnly']:.3f}")


if __name__ == '__main__':
    main()
