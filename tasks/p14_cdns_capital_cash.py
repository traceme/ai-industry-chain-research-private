"""Extract and reconcile CDNS cash deployment; no normalised valuation claim."""
from decimal import Decimal as D
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'ocf': 'Net cash provided by operating activities',
    'ppe': 'Purchases of property, plant and equipment',
    'intangibles': 'Purchases of intangible assets',
    'acquisitions': 'Cash paid in business combinations, net of cash acquired',
    'sbc': 'Stock-based compensation',
    'investmentPurchases': 'Purchases of investments',
    'investmentProceeds': 'Proceeds from the sale and maturity of investments',
    'assetSaleProceeds': 'Proceeds from the sale of IP and other assets',
    'investing': 'Net cash used for investing activities',
    'issuance': 'Proceeds from issuance of common stock',
    'employeeTax': 'Stock received for payment of employee taxes on vesting of restricted stock',
    'repurchases': 'Payments for repurchases of common stock',
    'fx': 'Effect of exchange rate changes on cash and cash equivalents',
    'cashInterest': 'Cash paid for interest',
    'cashTax': 'Cash paid for income taxes, net',
}


def extract(path, annual):
    lines = path.read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if i > 200 and 'STATEMENTS OF CASH FLOWS' in line)
    labels = dict(LABELS,
                  financing='Net cash provided by (used for) financing activities' if annual else 'Net cash used for financing activities',
                  endCash='Cash and cash equivalents at end of year' if annual else 'Cash and cash equivalents at end of period')
    values, bindings = {}, {}
    for field, label in labels.items():
        expected = 3 if annual else 2
        search_start = start
        if annual and field == 'cashTax':
            search_start = next(i for i in range(start, len(lines)) if lines[i].strip() == 'Cash Taxes Paid')
            label, expected = 'Total', 1  # ASU 2023-09 table contains FY2025 only.
        index = next(i for i in range(search_start, len(lines)) if lines[i].strip().startswith(label))
        tail = lines[index].strip()[len(label):]
        if not tail.strip():
            tail = lines[index + 1]
        tokens = re.findall(r'\(\d[\d,]*(?:\.\d+)?\)|\d[\d,]*(?:\.\d+)?|—', tail)
        if len(tokens) != expected:
            raise ValueError(f'{field}: expected {expected} columns, found {tokens}')
        values[field] = [D(0) if token == '—' else D(token.replace(',', '').replace('(', '-').replace(')', '')) / 1000 for token in tokens]
        bindings[field] = dict(line=index + 1, label=label, tokens=tokens)
    return values, bindings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--annual', type=Path, default=Path('/tmp/ai-chain-p14-cdns-annual-recheck.txt'))
    parser.add_argument('--halfyear', type=Path, default=Path('/tmp/ai-chain-p14-cdns-q2-recheck.txt'))
    args = parser.parse_args()
    annual, annual_bindings = extract(args.annual, True)
    half, half_bindings = extract(args.halfyear, False)
    ttm = {key: annual[key][0] + half[key][0] - half[key][1] for key in LABELS | {'financing': ''}}
    before_acquisitions = ttm['ocf'] + ttm['ppe'] + ttm['intangibles']
    after_acquisitions = before_acquisitions + ttm['acquisitions']
    net_investment_sales = ttm['investmentPurchases'] + ttm['investmentProceeds'] + ttm['assetSaleProceeds']
    cash_change = sum(ttm[key] for key in ('ocf', 'investing', 'financing', 'fx'))
    # Distinct cash-flow categories must reconcile independently of the valuation proxy.
    checks = {
        'investingComponents': ttm['investing'] == ttm['ppe'] + ttm['intangibles'] + ttm['acquisitions'] + net_investment_sales,
        'financingComponents': ttm['financing'] == ttm['issuance'] + ttm['employeeTax'] + ttm['repurchases'],
        'cashBalances': half['endCash'][1] + cash_change == half['endCash'][0],
        'deploymentBridge': after_acquisitions + net_investment_sales + ttm['financing'] + ttm['fx'] == cash_change,
    }
    archive_path = ROOT / 'tasks/results/p13-forty-fourth-batch-cdns.json'
    archive = json.loads(archive_path.read_text(), parse_float=D)
    for field in ('ocf', 'sbc', 'cashInterest', 'cashTax'):
        checks['independentExtraction_' + field] = ttm[field] == archive['ttm'][field]
    if not all(checks.values()):
        raise AssertionError(checks)
    result = dict(date='2026-10-18', unit='million USD; signed cash flows',
                  period='2025-07-01 through 2026-06-30',
                  formula='FY2025 + H1_2026 - H1_2025',
                  sources={
                      'annual': dict(url=archive['sources']['annual']['url'], publicationDate='2026-02-19', accessDate='2026-10-18', path=str(args.annual), sha256=hashlib.sha256(args.annual.read_bytes()).hexdigest()),
                      'halfyear': dict(url=archive['sources']['q2']['url'], publicationDate='2026-07-29', accessDate='2026-10-18', path=str(args.halfyear), sha256=hashlib.sha256(args.halfyear.read_bytes()).hexdigest()),
                  }, raw=dict(annual=annual, halfyear=half), bindings=dict(annual=annual_bindings, halfyear=half_bindings),
                  ttm=ttm, checks=checks,
                  cashBridge=dict(begin=half['endCash'][1], end=half['endCash'][0], change=cash_change,
                                  beforeAcquisitions=before_acquisitions, afterAcquisitions=after_acquisitions,
                                  netInvestmentSales=net_investment_sales),
                  economicCostDiagnostic=dict(beforeAcquisitionsLessSBC=before_acquisitions-ttm['sbc'],
                                              afterAcquisitionsLessSBC=after_acquisitions-ttm['sbc'],
                                              caveat='SBC is an economic cost proxy, not an extra cash outflow. Do not deduct it in the actual cash reconciliation.'),
                  conditionalCashBridge=dict(pretaxBeforeInterestReceipts=before_acquisitions-ttm['sbc']+ttm['cashInterest']+ttm['cashTax'],
                                             formula='1703.323 - R - T - W - A + J',
                                             R=None, T=None, W=None, A=None, J=None,
                                             leaseConvention='operating expense; retain cash rent and exclude corresponding operating lease debt from EV',
                                             definitions='R: nonoperating pretax cash receipts in OCF; T: normal unlevered operating cash tax; W: incremental normal working-capital requirement versus actual; A: future acquisition/reinvestment spending beyond captured fixed/intangible inputs; J: verified nonrecurring operating cash spending adjustment'),
                  normalizedFCFF=None, currentEV=None, companyComplete=False, goalComplete=False,
                  limitations=['Historical acquired cash and acquired-company earnings have different time coverage; negative after-acquisition cash is not negative organic earnings.',
                               'Cash acquisition payments exclude stock consideration; H1 2026 equity consideration 902.208 is not deducted as cash.',
                               'SBC cost, tax benefits and future dilution must be paired, not deducted twice.',
                               'No interest receipts, normal tax, future acquisitions or penalty addback silently assumed zero.'])
    (ROOT / 'tasks/results/p14-cdns-capital-cash.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + '\n')
    print(json.dumps(dict(checks=len(checks), cashBridge=result['cashBridge'], economicCostDiagnostic=result['economicCostDiagnostic']), ensure_ascii=False, default=str))


if __name__ == '__main__':
    main()
