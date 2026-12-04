"""DISCO/GUC/Lasertec: source-bound conditional models, not current fair values."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_conditional_dcf import Case, evaluate

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def source(archive, key):
    item = dict(archive['sources'][key])
    if sha(item['path']) != item['sha256']:
        raise ValueError(f'Changed original PDF: {key}')
    body = subprocess.check_output(['pdftotext', '-layout', item['path'], '-']).decode()
    item['extractedTextSha256'] = hashlib.sha256(body.encode()).hexdigest()
    item['reviewDate'] = '2026-10-18'
    return item, body.split('\f')


def row(pages, page, label, columns=None, first_only=False, scale=1):
    matches = [line for line in pages[page-1].splitlines() if label in line]
    if len(matches) != 1:
        raise ValueError(f'Ambiguous {label}: {matches}')
    line = matches[0]
    tail = line.split(label, 1)[1]
    tokens = re.findall(r'(?<!\w)\(?\d[\d,]*(?:\.\d+)?\)?|(?<!\S)[−—-](?!\S)', tail)
    if first_only:
        tokens = tokens[:1]
    if columns is not None and len(tokens) != columns:
        raise ValueError(f'{label}: wrong columns {tokens}')
    # A dash stays missing. Only actual numeric cells may become model inputs.
    values = [None if t in ['-', '−', '—'] else float(t.replace(',', '').replace('(', '-').replace(')', ''))/scale for t in tokens]
    return values, {'pdfPage': page, 'label': label, 'line': line.strip(), 'tokens': tokens, 'scale': scale}


def paths(growth, high_growth, tax):
    return [Case('A 温和增长', .05, tax, .10, .15, .10),
            Case('B 持续增长', growth, tax, .10, .30, .12),
            Case('C 同增长但投入效率降低', growth, tax, .10, .15, .12),
            Case('D 强增长与高回报', high_growth, tax, .10, .40, .15),
            Case('E 强增长且折现率降低', high_growth, tax, .08, .40, .15),
            Case('F 首年利润收缩', .05, tax, .10, .15, .10, first_growth=-.30)]


def main():
    names = {'DISCO': 'p13-fifty-fifth-batch-disco', 'GUC': 'p13-fifty-sixth-batch-guc',
             'Lasertec': 'p13-forty-ninth-batch-lasertec'}
    archives = {k: json.loads((ROOT/f'tasks/results/{v}.json').read_text()) for k, v in names.items()}
    sources, pages = {}, {}
    for company, keys in [('DISCO', ['fy25', 'q126', 'fs87']), ('GUC', ['fy25', 'q2']), ('Lasertec', ['lt-fy', 'annual'])]:
        sources[company], pages[company] = {}, {}
        for key in keys:
            sources[company][key], pages[company][key] = source(archives[company], key)
    bindings = {k: {} for k in names}

    def get(c, s, page, label, columns=None, first_only=False, scale=1):
        values, binding = row(pages[c][s], page, label, columns, first_only, scale)
        bindings[c][s + ':' + label] = binding
        return values

    da = get('DISCO', 'fy25', 7, 'Operating profit', 2)[1]
    dq = get('DISCO', 'q126', 4, 'Operating income', 2)
    dcash = get('DISCO', 'q126', 3, 'Cash and deposits', 2)[1]
    dminor = get('DISCO', 'q126', 3, 'Non-controlling interests', 2)[1]
    drights = get('DISCO', 'q126', 3, 'Share acquisition rights', 2)[1]
    ga = get('GUC', 'fy25', 8, 'INCOME FROM OPERATIONS', 4, scale=1000)[0]
    gh = get('GUC', 'q2', 5, 'INCOME FROM OPERATIONS', 8, scale=1000)
    gcash = get('GUC', 'q2', 4, 'Cash and cash equivalents (Notes 6 and 29)', first_only=True, scale=1000)[0]
    gdeposits = get('GUC', 'q2', 4, 'Financial assets at amortized cost (Note 9)', first_only=True, scale=1000)[0]
    gpledged = get('GUC', 'q2', 4, 'Pledged time deposits (Notes 29 and 30)', first_only=True, scale=1000)[0]
    gleases = sum(get('GUC', 'q2', 4, label, first_only=True, scale=1000)[0] for label in
                  ['Lease liabilities - current (Notes 12, 26 and 29)', 'Lease liabilities - non-current (Notes 12 and 26)'])
    lebit = get('Lasertec', 'lt-fy', 11, 'Operating income', 2)[1]
    lcash = get('Lasertec', 'lt-fy', 9, 'Cash and deposits', 2)[1]
    # Bind the Japanese debt table to the original page; the narrative repeats labels.
    lease_page = pages['Lasertec']['annual'][89]
    for value, pattern in [(44, r'1年以内に返済予定のリース債務\s+42\s+44'), (103, r'リース債務（1年以内に返済予定のものを除く。）\s+135\s+103')]:
        if not re.search(pattern, lease_page):
            raise ValueError('Lasertec lease table no longer matches inspected page')
    bindings['Lasertec']['annual:leaseDebt'] = {'pdfPage': 90, 'current': 44, 'noncurrent': 103, 'total': 147}

    configs = {
        'DISCO': dict(unit='million JPY', baseEBIT=da+dq[1]-dq[0], basePeriod='TTM ended 2026-06-30',
                      baseFormula=f'{da} + {dq[1]} - {dq[0]}', cases=paths(.15, .25, .30),
                      leasePolicy='Operating rent expense retained; undiscounted operating commitments not added to debt. Any recognized financing lease or other debt omitted from known bridge remains in U.',
                      bridge=dict(cashAndDeposits=dcash, minorityBookProxy=dminor, optionRightsBookProxy=drights,
                                  knownNetAssetBridge=dcash-dminor-drights,
                                  unknownU='required/unavailable cash + minority/option fair-value minus book proxies + financing debt and other claims - nonoperating assets + post-balance adjustments'),
                      missing=['Latest quarterly cash-flow statement; annual cash is not June TTM cash.', 'Normal operating tax and reinvestment, product cash contribution, debt/rights value and available cash.']),
        'GUC': dict(unit='million TWD', baseEBIT=ga+gh[4]-gh[6], basePeriod='TTM ended 2026-06-30',
                    baseFormula=f'{ga} + {gh[4]} - {gh[6]}', cases=paths(.20, .35, .20),
                    leasePolicy='Debt method for recognized IFRS leases: retain ROU depreciation in EBIT, include new ROU in net reinvestment; exclude lease financing interest/principal from FCFF; subtract lease liability in bridge. Uncapitalized rent remains an expense.',
                    bridge=dict(cash=gcash, termDeposits=gdeposits, leaseDebt=gleases,
                                pledgedDepositsOutsideBridge=gpledged,
                                knownNetAssetBridge=gcash+gdeposits-gleases,
                                unknownU='required/unavailable cash + debt fair-value minus book + other claims - separately verified nonoperating assets + post-balance adjustments; pledged deposits were never added'),
                    missing=['Q3 margin/cash; monthly mix does not determine NRE profit.', 'Customer prepayments, inventory/deposit funding timing and actual return on new capital.']),
        'Lasertec': dict(unit='million JPY', baseEBIT=lebit, basePeriod='FY2026 ended 2026-06-30',
                         baseFormula='consolidated FY2026 operating income', cases=paths(.10, .20, .30),
                         leasePolicy='Debt method for disclosed financing leases (147); lease asset investment included in net budget. Other operating rent stays expensed, not capitalized again.',
                         bridge=dict(cash=lcash, leaseDebt=147, knownNetAssetBridge=lcash-147,
                                     unknownU='required/unavailable cash + debt fair-value minus book + other claims - verified nonoperating assets + actual post-balance changes including dividends; declaration alone is not payment'),
                         missing=['ACTIS customer acceptance/collection and independent product profit.', 'Advance-payment normalization, economic maintenance needs, paid dividends and latest cash.'])
    }
    checks = {'DISCO_TTM_source_periods': abs(configs['DISCO']['baseEBIT']-199542)<1e-8,
              'GUC_TTM_uses_halfyear_not_quarter_and_converts_thousands': abs(configs['GUC']['baseEBIT']-5811.841)<1e-8,
              'Lasertec_consolidated_not_standalone': lebit == 105259,
              'DISCO_book_claims_included': configs['DISCO']['bridge']['knownNetAssetBridge'] == 282343,
              'GUC_pledged_not_double_deducted': abs(configs['GUC']['bridge']['knownNetAssetBridge']-10100.085)<1e-8 and gpledged == 53.219,
              'Lasertec_disclosed_lease_debt': configs['Lasertec']['bridge']['knownNetAssetBridge'] == 91356}
    for c, config in configs.items():
        cases = [evaluate(config['baseEBIT'], case) for case in config.pop('cases')]
        config['cases'] = cases
        config['sources'], config['bindings'] = sources[c], bindings[c]
        config['bridge'].update(balanceDate='2026-06-30', U=None, currentEV=None, actualCurrentEquityValue=None)
        config['scope'] = 'Consolidated group, not product economics or normalised profit.'
        config['companyComplete'] = False
        for result in cases:
            result['conditionalEquityBeforeUnknownU'] = result['conditionalOperatingValue'] + config['bridge']['knownNetAssetBridge']
        checks[c+'_efficiency_costs_cash'] = cases[2]['years'][0]['fcff'] < cases[1]['years'][0]['fcff'] and cases[2]['conditionalOperatingValue'] < cases[1]['conditionalOperatingValue']
        checks[c+'_discount_sensitivity'] = cases[4]['conditionalOperatingValue'] > cases[3]['conditionalOperatingValue']
        checks[c+'_shock_no_automatic_asset_release'] = cases[5]['years'][0]['netReinvestment'] == 0 and cases[5]['conditionalOperatingValue'] < cases[0]['conditionalOperatingValue']
        checks[c+'_cash_and_terminal_budget'] = all(abs(y['nopat']-y['netReinvestment']-y['fcff']) < 1e-7 for r in cases for y in r['years']) and all(r['terminalNetReinvestment'] > 0 for r in cases)
        checks[c+'_unknown_not_zero'] = config['bridge']['U'] is None and all(r['actualCurrentFairValue'] is None for r in cases)
    if not all(checks.values()):
        raise AssertionError(checks)
    result = dict(date='2026-10-18', status='conditional_forward_models_only', companies=configs, checks=checks,
                  sourceHashes={f'tasks/results/{name}.json': sha(ROOT/f'tasks/results/{name}.json') for name in names.values()},
                  modelCodeHashes={str(p.relative_to(ROOT)): sha(p) for p in [Path(__file__).resolve(), ROOT/'tasks/p14_besi_conditional_dcf.py']},
                  assumptions=['All growth, tax, discount and incremental return inputs are research assumptions, not consensus or observed ROIC.',
                               'Initial five-year NOPAT growth; years 6-10 fade to 3% and terminal return. Constant scenario tax.',
                               'Year-end net investment = NOPAT * max(growth, 0) / assumed incremental return; no intrayear funding timing.',
                               'Net investment covers fixed/intangible/qualifying lease investment less depreciation plus working capital and any acquisitions; do not double deduct historical cash capex.',
                               'Replacement spending equal to depreciation is an assumption. Extra maintenance, deposit funding or margin dilution must consume budget or change paths.',
                               'Expense-based R&D, SBC and rent retained. No automatic historical special-item addback.',
                               'A first-year decline does not release sunk capital; further working-capital stress is not quantified.',
                               'No current market price, probability, per-share target or full financial acceptance claimed.'],
                  goalComplete=False)
    output = ROOT/'tasks/results/p14-priority-conditional-dcf.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    for c, config in configs.items():
        print(c, config['baseEBIT'], config['unit'], 'bridge', config['bridge']['knownNetAssetBridge'])
        for r in config['cases']:
            print(r['name'], *(round(x, 3) for x in [r['years'][0]['netReinvestment'], r['years'][0]['fcff'], r['conditionalOperatingValue']]), f"TV {r['terminalShare']:.2%}")
    print(len(checks), 'checks passed')


if __name__ == '__main__':
    main()
