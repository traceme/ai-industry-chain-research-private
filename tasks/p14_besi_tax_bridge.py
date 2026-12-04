"""BESI historical tax/cash reconciliation; missing FCFF inputs remain missing."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'tasks/results/p13-fiftieth-batch-besi.json'


def candidate_fcff(base, ebit, tax_rate, lease_investment, wc_adjustment):
    # No zero defaults: an unknown investment cannot become available cash.
    if any(x is None for x in (base, ebit, tax_rate, lease_investment, wc_adjustment)):
        return None
    if not D('0') <= tax_rate <= D('1') or lease_investment < 0:
        raise ValueError('Invalid tax rate or lease investment')
    return base - ebit * tax_rate - lease_investment - wc_adjustment


def main():
    archive = json.loads(ARCHIVE.read_text())
    cash = {k: D(str(v)) / 1000 if v is not None else None
            for k, v in archive['periods']['TTM202606'].items()}
    # Freshly read official PDFs match the archived binary SHA-256 values.
    # Annual PDF pp.196/198/235/236 (printed pp.194/196/233/234);
    # half-year PDF pp.10/12/16. Original currency: thousands of EUR.
    periods = {
        'FY2025': {'pretax': 153948, 'ebit': 173056, 'taxExpense': 22307,
                   'cashTax': 28252, 'da': 33723, 'wcCash': -14442},
        'H12025': {'pretax': 74101, 'ebit': 82753, 'taxExpense': 10545,
                   'cashTax': 23563, 'da': 14765, 'wcCash': -13145},
        'H12026': {'pretax': 161194, 'ebit': 172711, 'taxExpense': 20613,
                   'cashTax': 12102, 'da': 19606, 'wcCash': -43965},
    }
    ttm = {k: D(periods['FY2025'][k] + periods['H12026'][k] - periods['H12025'][k]) / 1000
           for k in periods['FY2025']}
    assert ttm['cashTax'] == -cash['taxPaid']
    after_development = cash['ocf'] + cash['capex'] + cash['development']
    assert after_development == D('218.301')
    levered_proxy = after_development + cash['leasePaid'] - cash['sbc']
    tax_difference = ttm['taxExpense'] - ttm['cashTax']
    tax_substitution = levered_proxy - tax_difference
    # Remove paid interest, received interest and cash tax; retain SBC as cost.
    # Debt treatment of leases requires new ROU investment L, not repayments.
    base = (after_development - cash['interestPaid'] - cash['interestReceived']
            - cash['taxPaid'] - cash['sbc'])
    independent_base = ttm['ebit'] + ttm['da'] + ttm['wcCash'] + cash['capex'] + cash['development']
    residual = base - independent_base
    assert residual == D('-0.001')  # Published H1-2025 net-finance rows differ by EUR1k.
    assert base == D('226.169') and tax_difference == D('15.584')
    assert levered_proxy == D('197.247') and tax_substitution == D('181.663')
    assert candidate_fcff(base, ttm['ebit'], D('.145'), None, D('0')) is None
    assert candidate_fcff(base, ttm['ebit'], D('.145'), D('2'), None) is None
    a = candidate_fcff(base, ttm['ebit'], D('.145'), D('2'), D('10'))
    b = candidate_fcff(base, ttm['ebit'], D('.145'), D('3'), D('10'))
    assert a - b == 1  # Additional investment must reduce cash euro for euro.
    assert a == ttm['ebit'] * (1-D('.145')) + ttm['da'] + ttm['wcCash'] + cash['capex'] + cash['development'] + residual - 12
    sources = {}
    for key, pages in [('annual', [196, 198, 235, 236]), ('half', [10, 12, 16])]:
        s = archive['sources'][key]
        sources[key] = {'url': s['url'], 'sha256': s['sha256'], 'publicationDate': s['publicationDate'],
                        'verifiedAt': '2026-10-18', 'pdfPages': pages,
                        'nature': '实绩/发行人一手；未新增独立来源，半年未经审计'}
    result = {
        'reviewDate': '2026-10-18', 'unit': 'million EUR unless raw explicitly says thousand EUR',
        'sources': sources, 'archivedCashSource': str(ARCHIVE.relative_to(ROOT)),
        'archivedCashSourceSha256': hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
        'rawThousandEUR': periods, 'ttm': ttm, 'cashInputsTTMMillionEUR': cash,
        'taxExpenseLessCashPaid': tax_difference, 'reportedETR': ttm['taxExpense']/ttm['pretax'],
        'leasePrincipalAndSbcAfterCash': levered_proxy,
        'replaceCashTaxWithAccruedTaxDiagnostic': tax_substitution,
        'unleveredPretaxAfterSbcBase': base, 'ebitBasedCrosscheck': independent_base,
        'sourceLineResidual': residual,
        'formula': 'candidate FCFF = 226.169 - 263.014*t - L - W; baseline WC cash -45.262 retained',
        'missingInputs': {'operatingCashTaxRate': None, 'ttmNewLeaseInvestmentL': None,
                          'incrementalNormalWcInvestmentW': None, 'forwardReinvestmentPath': None,
                          'sameDateCompleteEV': None},
        'taxSlicesBeforeUnknownLAndW': [
            {'assumedRate': t, 'cashBeforeLAndW': base-ttm['ebit']*t,
             'meaning': '假设税率切片；不是已验证FCFF，不假设L或W为零'}
            for t in [D('.145'), D('.258')]],
        'actualFCFF': None, 'currentFairValue': None, 'companyComplete': False,
        'newTaxFacts': {'FY2025CurrentTaxExpense': '15.018', 'FY2025DeferredTaxExpense': '7.289',
                        'nonDeductibleInterestDisclosed': True,
                        'swissTaxAssetUsedFY2025Rounded': '6.3',
                        'potentialAustrianTaxExpenseFY2015Through2025Rounded': '5.9'},
        'limits': ['Tax expense is not cash tax or an unlevered tax rate.',
                   'SBC economic-cost convention must not double count future dilution.',
                   'Lease debt treatment: include liability in EV, remove interest, deduct new ROU investment; do not deduct principal again.',
                   'No fresh price or EV; group bridge does not prove hybrid-bonding product cash.',
                   'Tax slices are diagnostic, not valuation endpoints or forecasts.'],
    }
    output = ROOT / 'tasks/results/p14-besi-tax-bridge.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2,
                                 default=lambda x: str(x) if isinstance(x, D) else x) + '\n')
    print('BESI tax/cash reconciled; two independent paths differ by reported EUR1k; missing FCFF/EV kept null')


if __name__ == '__main__':
    main()
