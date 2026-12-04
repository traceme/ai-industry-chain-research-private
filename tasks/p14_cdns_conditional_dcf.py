"""CDNS group-level conditional DCF, retaining SBC and funding reinvestment."""
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_conditional_dcf import Case, evaluate

ROOT = Path(__file__).resolve().parents[1]


def statement_row(path, label, columns):
    lines = path.read_text().splitlines()
    index = next(i for i, line in enumerate(lines) if line.strip().startswith(label))
    tail = lines[index].strip()[len(label):]
    tokens = re.findall(r'\(\d[\d,]*(?:\.\d+)?\)|\d[\d,]*(?:\.\d+)?|—', tail)
    if len(tokens) != columns:
        raise ValueError(f'{label}: wrong column count {tokens}')
    values = [0.0 if t == '—' else float(t.replace(',', '').replace('(', '-').replace(')', '')) / 1000 for t in tokens]
    return values, dict(line=index + 1, label=label, original=tokens)


def main():
    cash_path = ROOT / 'tasks/results/p14-cdns-capital-cash.json'
    archive_path = ROOT / 'tasks/results/p13-forty-fourth-batch-cdns.json'
    working_path = ROOT / 'tasks/results/p13-sixty-eighth-batch-cdns.json'
    capital_path = ROOT / 'tasks/results/p14-cdns-lease-tax.json'
    cash = json.loads(cash_path.read_text())
    archive = json.loads(archive_path.read_text())
    working = json.loads(working_path.read_text())
    capital = json.loads(capital_path.read_text())
    paths = {}
    for name, source in cash['sources'].items():
        path = Path(source['path'])
        if hashlib.sha256(path.read_bytes()).hexdigest() != source['sha256']:
            raise ValueError(f'{name}: source no longer matches cash reconciliation')
        paths[name] = path
    annual_ebit, annual_binding = statement_row(paths['annual'], 'Income from operations', 3)
    half_ebit, half_binding = statement_row(paths['halfyear'], 'Income from operations', 4)
    annual_da, annual_da_binding = statement_row(paths['annual'], 'Depreciation and amortization', 3)
    half_da, half_da_binding = statement_row(paths['halfyear'], 'Depreciation and amortization', 2)
    ebit = annual_ebit[0] + half_ebit[2] - half_ebit[3]
    da = annual_da[0] + half_da[0] - half_da[1]
    cases = [
        Case('A 增长放缓', .05, .25, .10, .15, .10),
        Case('B 旧共识增长切片', .1351, .21, .10, .25, .12),
        Case('C 同增长但投入效率降低', .1351, .21, .10, .15, .12),
        Case('D 强增长与高回报', .20, .21, .10, .35, .15),
        Case('E 强增长且折现率降低', .20, .21, .08, .35, .15),
        Case('F 利润收缩压力', .05, .25, .10, .15, .10, first_growth=-.30),
    ]
    rows = [evaluate(ebit, case) for case in cases]
    fixed_intangible = -float(cash['ttm']['ppe']) - float(cash['ttm']['intangibles'])
    working_cash_use = -float(working['calculations']['ttm']['sevenLineSubtotal'])
    nonacquisition_proxy = fixed_intangible - da + working_cash_use
    acquisition_cash = -float(cash['ttm']['acquisitions'])
    balance = archive['raw']['balance']
    principal_bridge = balance['cash'] - balance['principalDebt']
    fair_debt = float(capital['capital']['debtFairValueRounded'])
    net_bridge = balance['cash'] - fair_debt
    reference_cap = archive['raw']['quote']['price'] * balance['sharesM']
    for row in rows:
        row['conditionalEquityBeforeUnknownU'] = row['conditionalOperatingValue'] + net_bridge
    checks = {
        'TTMEBIT': abs(ebit - 1770.369) < 1e-9,
        'TTMDepreciationAmortization': abs(da - 322.847) < 1e-9,
        'efficiencyLowersValueAtSameGrowth': rows[2]['conditionalOperatingValue'] < rows[1]['conditionalOperatingValue'],
        'efficiencyRaisesInvestmentAtSameGrowth': rows[2]['years'][0]['netReinvestment'] > rows[1]['years'][0]['netReinvestment'],
        'lowerDiscountRateRaisesValue': rows[4]['conditionalOperatingValue'] > rows[3]['conditionalOperatingValue'],
        'profitShockLowersValue': rows[5]['conditionalOperatingValue'] < rows[0]['conditionalOperatingValue'],
        'cashAndInvestmentSumToNOPAT': all(abs(y['fcff'] + y['netReinvestment'] - y['nopat']) < 1e-9 for r in rows for y in r['years']),
        'terminalInvestmentNotOmitted': all(r['terminalNetReinvestment'] > 0 for r in rows),
        'JuneFairDebtSource': fair_debt == 2468.0,
        'KnownBridgeReplacesPrincipal': abs(net_bridge-principal_bridge-32.0) < 1e-9,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    result = dict(date='2026-10-19', initialModelDate='2026-10-18', capitalReviewDate='2026-10-19',
                  period='TTM ended 2026-06-30', unit='million USD',
                  status='conditional_forward_model_only', baseEBIT=ebit, baseDepreciationAmortization=da,
                  scope='Consolidated group; partially acquired-business periods, not organic core EDA or full post-acquisition pro forma run rate.',
                  sources=dict(cash['sources'], JuneDebtFairValue=capital['sources']['half']),
                  sourceHashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in (cash_path, archive_path, working_path, capital_path)},
                  modelCodeHashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__).resolve(), ROOT / 'tasks/p14_besi_conditional_dcf.py')},
                  bindings=dict(annualEBIT=annual_binding, halfEBIT=half_binding, annualDA=annual_da_binding, halfDA=half_da_binding),
                  facts=dict(annualEBIT=annual_ebit[0], half2026EBIT=half_ebit[2], half2025EBIT=half_ebit[3],
                             actualCashAcquisitions=acquisition_cash, ppeAndIntangibleCash=fixed_intangible),
                  investmentDiagnostic=dict(operatingAssetLiabilityCashUse=working_cash_use,
                                            nonacquisitionNetInputProxy=nonacquisition_proxy,
                                            withHistoricalCashAcquisitions=nonacquisition_proxy+acquisition_cash,
                                            caveat='Seven cash-flow lines include long-term operating items, not narrow working capital. Excludes noncash acquisition consideration; not measured ROIC or next-year budget.'),
                  assumptions=['Five years initial profit growth, years 6-10 fade to 3%; cash at year-end; annual reinvestment-rate convention, not a project funding schedule.',
                               'GAAP EBIT retains expensed R&D, stock compensation, rent and amortisation; none is automatically added back.',
                               'Net reinvestment is an aggregate budget for fixed/intangible investment and acquisitions less D&A plus working capital. Existing expensed R&D is not charged again.',
                               'Operating lease expense convention: keep rent in EBIT/cash, exclude operating lease debt from equity bridge; no second ROU reinvestment deduction.',
                               '13.51% is archived FY2027 revenue consensus extended to five-year profit growth only as a scenario, not current forecast.',
                               'Tax, incremental-return and WACC assumptions are research parameters, not measured current tax, ROIC or WACC.',
                               'Initial profit capacity is an explicit proxy. Post-acquisition integration, full-year scope, margin changes and exceptional expenses can invalidate it.',
                               'Future acquisitions must fit the total reinvestment budget; historical acquisition costs are not deducted again from already post-acquisition cash.'],
                  stockConsiderationPolicy='Future stock-funded acquisitions consume the reinvestment budget at economic value; if modeled through dilution instead, reconcile and avoid charging both. Historical diagnostic excludes noncash consideration and is not total investment.',
                  equityBridge=dict(balanceDate='2026-06-30', cash=balance['cash'], debtPrincipal=balance['principalDebt'],
                                    debtFairValueRounded=fair_debt, previousPrincipalBridge=principal_bridge,
                                    fairDebtLessPrincipal=fair_debt-balance['principalDebt'],
                                    knownNetAssetBridge=net_bridge, U=None,
                                    formula='conditional equity = operating value - 1027.557 - U',
                                    unknownU='required/unavailable cash + other claims - nonoperating assets + all post-June net changes, including subsequent debt revaluation',
                                    priorUIdentity='U_old = U_new - 32; moving the disclosed June debt difference into the known bridge creates no new economic value',
                                    fairDebtPrecision='Three tranche fair values each rounded to USD0.1m; bridge arithmetic does not increase source precision',
                                    archivedPrice=archive['raw']['quote']['price'], quoteDate=archive['raw']['quote']['date'],
                                    quoteSource=archive['sources']['market']['url'], sharesMillion=balance['sharesM'],
                                    crossDateMarketCap=reference_cap, crossDateOperatingReferenceIntercept=reference_cap-net_bridge,
                                    currentEV=None, actualCurrentEquityValue=None),
                  checks=checks, cases=rows, companyComplete=False, goalComplete=False)
    (ROOT / 'tasks/results/p14-cdns-conditional-dcf.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    for row in rows:
        y = row['years'][0]
        print(f"{row['name']}: investment={y['netReinvestment']:.3f}; FCFF={y['fcff']:.3f}; operating={row['conditionalOperatingValue']:.3f}; TV={row['terminalShare']:.2%}")
    print(f'{len(checks)} checks passed; bridge {net_bridge:.3f}; reference intercept {reference_cap-net_bridge:.3f}')


if __name__ == '__main__':
    main()
