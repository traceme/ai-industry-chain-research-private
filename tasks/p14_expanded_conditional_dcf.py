"""Four further group models with source-bound profit and explicit capital gaps."""
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_conditional_dcf import Case, evaluate

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'
NUM = r'\(?-?\d[\d,]*(?:\.\d+)?\)?'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    archive_names = {'ASML': 'p13-seventy-fifth-batch-asml', 'TSMC': 'p13-fifty-fourth-batch-tsmc',
                     'AVGO': 'p13-fifty-first-batch-avgo', 'SNPS': 'p13-forty-fifth-batch-snps'}
    archives = {k: json.loads((ROOT/f'tasks/results/{v}.json').read_text()) for k, v in archive_names.items()}
    sources, texts, bindings = {}, {}, {}

    def load(c, key, replacement=None):
        item = dict(archives[c]['sources'][key])
        if sha(item['path']) != item['sha256']:
            raise ValueError('Changed archived source: '+item['path'])
        if replacement:
            item.update(path=replacement, sha256=sha(replacement), accessDate='2026-10-18',
                        method='agent-reach/Jina Reader; re-read SEC filing, same issuer')
        path = Path(item['path'])
        body = subprocess.check_output(['pdftotext', '-layout', str(path), '-']).decode() if path.suffix == '.pdf' else path.read_text()
        item['reviewDate'] = DATE
        item['extractedTextSha256'] = hashlib.sha256(body.encode()).hexdigest()
        sources[c+':'+key], texts[c+':'+key] = item, body

    for c, keys in [('ASML', ['q3']), ('TSMC', ['annual', 'nine25', 'q3']), ('AVGO', ['annual', 'q3']), ('SNPS', ['annual', 'q3'])]:
        for key in keys:
            fresh = f'/tmp/ai-chain-p14-{c.lower()}-scope.txt' if key == 'q3' and c in ['AVGO', 'SNPS'] else None
            load(c, key, fresh)
    mr = Path('/tmp/ai-chain-p14-tsmc-management.txt')
    texts['TSMC:management'] = mr.read_text()
    sources['TSMC:management'] = dict(path=str(mr), sha256=sha(mr), accessDate=DATE, reviewDate=DATE,
        publicationDate='2026-10-15', method='agent-reach/Jina Reader; original binary download failed',
        url='https://investor.tsmc.com/english/encrypt/files/encrypt_file/reports/2026-10/f83780000ddc0c3b48e57a87eab6814c4ab35058/3Q26%20ManagementReport.pdf')

    def values(key, label, count, *, occurrence=0, scale=1, page=None, line_only=False):
        body = texts[key]
        if page:
            body = body.split('\f')[page-1]
        matches = list(re.finditer(re.escape(label), body))
        candidates = []
        for match in matches:
            tail = body[match.end():]
            # Restrict to the immediate numeric run; do not swallow next row labels/dates.
            found = re.match(r'[\s$]*((?:'+NUM+r'[\s$]*){'+str(count)+r'})', tail)
            if not found:
                continue
            if line_only and '\n' in found.group(1).strip():
                continue
            tokens = re.findall(NUM, found.group(1))
            if len(tokens) == count:
                candidates.append((tokens, body[max(0,match.start()-30):match.end()+len(found.group(0))+70]))
        if len(candidates) <= occurrence:
            raise ValueError(f'Missing row {key} {label}')
        tokens, excerpt = candidates[occurrence]
        result = [float(t.replace(',', '').replace('(', '-').replace(')', ''))/scale for t in tokens]
        bindings[key+':'+label+':'+str(occurrence)] = dict(tokens=tokens, values=result, scale=scale, pdfPage=page, excerpt=excerpt)
        return result

    asml_q = values('ASML:q3', 'Income from operations', 5, page=7)
    asml_cash = values('ASML:q3', 'Cash and cash equivalents', 2, page=5)[1]
    asml_st = values('ASML:q3', 'Short-term investments', 2, page=5)[1]
    asml_long = values('ASML:q3', 'Long-term debt', 2, page=5)[1]
    t_annual = values('TSMC:annual', 'INCOME FROM OPERATIONS (Note 39)', 4, scale=1000)[0]
    t_prior = values('TSMC:nine25', 'INCOME FROM OPERATIONS (Note 37)', 8, scale=1000)[4]
    t_current = values('TSMC:q3', 'Income from Operations', 7, occurrence=1)[1]
    t_cash = values('TSMC:q3', 'Cash and Cash Equivalents', 3)[1]
    t_assets = values('TSMC:q3', 'Investments in Marketable Financial Instruments', 3)[1]
    t_short = values('TSMC:q3', 'Current Portion of Bonds Payable and Bank Loans', 3)[1]
    # The noncurrent table occurrence comes after the current debt caption.
    t_long = values('TSMC:q3', 'Non-current Liabilities Bonds Payable', 3)[1]
    t_minority = values('TSMC:q3', 'Noncontrolling Interests', 3)[1]
    t_dividend = values('TSMC:q3', 'Cash Dividends Payable', 3)[1]
    t_debt = -values('TSMC:management', 'Interest-Bearing Debts', 3)[0]*1000
    a_annual = values('AVGO:annual', 'Operating income', 3, occurrence=1)[0]
    a_ytd = values('AVGO:q3', 'Operating income', 4)
    a_cash = values('AVGO:q3', 'Cash and cash equivalents', 2)[0]
    a_fair = values('AVGO:q3', 'fair value of our debt was', 1)[0]
    s_annual = values('SNPS:annual', 'Operating income', 3, occurrence=1, scale=1000)[0]
    s_ytd = values('SNPS:q3', 'Operating income', 4, scale=1000)
    s_cash = values('SNPS:q3', 'Cash and cash equivalents', 2, scale=1000)[0]
    s_st = values('SNPS:q3', 'Short-term investments', 2, scale=1000)[0]
    s_fair = values('SNPS:q3', 'fair value of our Senior Notes was', 1)[0]*1000
    s_senior_book = values('SNPS:q3', 'Total Senior Notes', 1, scale=1000)[0]
    s_lock = values('SNPS:q3', 'Deferred payment on settlement of interest rate treasury lock', 1, scale=1000)[0]
    s_other = values('SNPS:q3', 'Other borrowings', 1, scale=1000)[0]

    # Growth and returns are explicit research parameters, not estimated probabilities.
    specs = {
        'ASML': dict(ebit=sum(asml_q[1:]), tax=.25, growth=.15, roc=.30, low=.15, terminal=.12, strong=.25, strong_roc=.40,
                     unit='million EUR', period='TTM ended 2026-09-27', slug='ASML',
                     knownBridge=asml_cash+asml_st-asml_long,
                     bridgeParts=dict(cash=asml_cash, shortInvestments=asml_st, disclosedNoncurrentDebt=asml_long),
                     leasePolicy='Operating lease rent retained; no operating lease debt deduction. Financing lease investment must be covered by budget; financing obligations not separately disclosed remain in U.',
                     unknownU='undisclosed current financing debt + financing leases + debt fair-value adjustments + required/unavailable cash + other claims - separately valued nonoperating assets + post-balance changes',
                     specificLimit='No EUV-only cash. Supplier support must fit reinvestment; no perpetual advance-payment release or equity investment gain in NOPAT.'),
        'TSMC': dict(ebit=t_annual+t_current-t_prior, tax=.20, growth=.15, roc=.20, low=.12, terminal=.10, strong=.25, strong_roc=.25,
                     unit='million TWD', period='TTM ended 2026-09-30; latest summary rounded to million', slug='2330-TW',
                     knownBridge=t_cash+t_assets-t_debt-t_minority,
                     bridgeParts=dict(cash=t_cash, marketableInstruments=t_assets, companyInterestBearingDebt=t_debt,
                                      minorityBookProxy=t_minority, currentBondsLoans=t_short, noncurrentBonds=t_long,
                                      undisaggregatedDebtDifference=t_debt-t_short-t_long, dividendsPayableNotYetAllocated=t_dividend),
                     leasePolicy='Debt method: ROU investment inside net budget; lease financing payments excluded from FCFF. Reconcile full lease/financing liabilities to company debt aggregate, do not subtract June leases again.',
                     unknownU='net debt/lease adjustment relative to company aggregate + minority fair-value minus book + required/unavailable cash + dividend entitlement/date reconciliation + other claims - nonoperating assets + post-balance changes; rounding included',
                     specificLimit='US investment credits are not recurring operating income. Latest Q3 intangibles/ROU details incomplete; no interest-paid addback to OCF where interest is already financing.'),
        'AVGO': dict(ebit=a_annual+a_ytd[2]-a_ytd[3], tax=.21, growth=.20, roc=.30, low=.15, terminal=.12, strong=.30, strong_roc=.40,
                     unit='million USD', period='TTM ended 2026-08-02', slug='AVGO', knownBridge=a_cash-a_fair,
                     bridgeParts=dict(cash=a_cash, disclosedDebtFairValue=a_fair),
                     leasePolicy='Operating lease expense method; retain rent and omit operating lease debt. Any financing lease outside reported debt requires matching debt and investment adjustment.',
                     unknownU='required/unavailable cash + financing obligations outside debt disclosure + other claims/conditional financing exposures - nonoperating assets + post-balance changes',
                     specificLimit='SBC and acquired-intangible amortisation retained in EBIT; neither factoring nor customer notes is assumed to produce riskless recurring cash. No attribution of all group profit to XPU.'),
        'SNPS': dict(ebit=s_annual+s_ytd[2]-s_ytd[3], tax=.21, growth=.10, roc=.20, low=.10, terminal=.10, strong=.20, strong_roc=.30,
                     unit='million USD', period='TTM ended 2026-07-31', slug='SNPS',
                     knownBridge=s_cash+s_st-s_fair-s_lock-s_other,
                     bridgeParts=dict(cash=s_cash, shortInvestments=s_st, seniorNotesFairValueRounded=s_fair,
                                      seniorNotesCarrying=s_senior_book, deferredRateLockBook=s_lock, otherBorrowingsBook=s_other,
                                      seniorFairVersusBookDifference=s_fair-s_senior_book),
                     leasePolicy='Operating lease expense method, retaining rent and excluding corresponding lease debt; financing leases outside known debt remain in U and investment budget.',
                     unknownU='required/unavailable cash + rounded senior-note valuation error + other debt fair-value minus book + other claims - nonoperating assets + post-balance changes including ASR/divestitures',
                     specificLimit='Reported EBIT retains SBC, acquired amortisation and restructuring; not normalised post-integration earnings. Negative capital residual is not a negative share price or a complete solvency test.')
    }
    checks = {
        'ASML_latest_four_quarters': math.isclose(specs['ASML']['ebit'],15217.8,abs_tol=1e-6),
        'TSMC_mixed_precision_profit_bridge': math.isclose(specs['TSMC']['ebit'],2866916.413,abs_tol=1e-6),
        'AVGO_annual_plus_YTD_less_prior': specs['AVGO']['ebit']==42814,
        'SNPS_reported_GAAP_profit': math.isclose(specs['SNPS']['ebit'],802.356,abs_tol=1e-6),
        'SNPS_senior_fair_value_does_not_replace_other_debt': math.isclose(specs['SNPS']['knownBridge'],-6202.780,abs_tol=1e-6),
        'TSMC_aggregate_debt_includes_unclassified_difference': math.isclose(t_debt-t_short-t_long,48067,abs_tol=1e-6),
        'AVGO_cash_equivalents_not_added_twice': specs['AVGO']['knownBridge']==-32015,
    }
    companies = {}
    for c, s in specs.items():
        cases = [Case('A 温和增长', .05, s['tax'], .10, .15, .10),
                 Case('B 持续增长', s['growth'], s['tax'], .10, s['roc'], s['terminal']),
                 Case('C 同增长低投入效率', s['growth'], s['tax'], .10, s['low'], s['terminal']),
                 Case('D 强扩张投入', s['strong'], s['tax'], .10, s['strong_roc'], s['terminal']),
                 Case('E 首年利润收缩', .05, s['tax'], .10, .15, .10, first_growth=-.30)]
        rows = [evaluate(s['ebit'], case) for case in cases]
        for r in rows:
            r['capitalResidualBeforeUnknownU'] = r['conditionalOperatingValue']+s['knownBridge']
            r['capitalResidualIsCurrentEquityValue'] = False
        checks[c+'_same_growth_efficiency_reduces_value'] = rows[2]['conditionalOperatingValue'] < rows[1]['conditionalOperatingValue']
        checks[c+'_cash_budget_and_terminal_investment'] = all(math.isclose(y['nopat'], y['fcff']+y['netReinvestment'],abs_tol=1e-7) for r in rows for y in r['years']) and all(r['terminalNetReinvestment']>0 for r in rows)
        checks[c+'_shock_no_free_asset_release'] = rows[4]['years'][0]['netReinvestment']==0 and rows[4]['conditionalOperatingValue']<rows[0]['conditionalOperatingValue']
        companies[c] = dict(**s, cases=rows, U=None, normalizedEBIT=None, actualCurrentEquityValue=None,
                            fullCurrentEV=None, companyComplete=False,
                            scope='Consolidated group; no product allocation or current quote',
                            sourceKeys=[k for k in sources if k.startswith(c+':')])
    if not all(checks.values()):
        raise AssertionError(checks)
    result = dict(date=DATE, status='conditional_forward_models_only', companies=companies,
                  sources=sources, bindings=bindings, checks=checks,
                  sourceHashes={f'tasks/results/{v}.json':sha(ROOT/f'tasks/results/{v}.json') for v in archive_names.values()},
                  modelCodeHashes={str(p.relative_to(ROOT)):sha(p) for p in [Path(__file__).resolve(),ROOT/'tasks/p14_besi_conditional_dcf.py']},
                  conventions=['All growth/tax/return/discount parameters are research assumptions, not facts or probabilities.',
                               'Years 1-5 initial NOPAT growth, years 6-10 fade to 3%; terminal includes reinvestment.',
                               'Annual year-end investment-rate convention, not a construction or financing schedule.',
                               'Net investment covers capital/qualifying leases/acquisitions less D&A plus working capital and operating deposits; no second historical capex deduction.',
                               'Reported EBIT retains R&D, SBC, amortisation and restructuring. Depreciation-sized replacement spending is an assumption, not evidence.',
                               'Capital residual before U is a diagnostic; a negative result is not a negative common-share value.',
                               'Future dividends/repurchases/rights and balance-date cash must be reconciled exactly once; no current fair value claimed.'],
                  goalComplete=False)
    (ROOT/'tasks/results/p14-expanded-conditional-dcf.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for c, s in companies.items():
        print(c, 'EBIT',round(s['ebit'],3),'capital bridge',round(s['knownBridge'],3))
        for r in s['cases']:
            y=r['years'][0]
            print(r['name'],f"investment {y['netReinvestment']:.3f}; FCFF {y['fcff']:.3f}; operating {r['conditionalOperatingValue']:.3f}; residual {r['capitalResidualBeforeUnknownU']:.3f}; TV {r['terminalShare']:.2%}")
    print(len(checks),'checks passed')


if __name__ == '__main__':
    main()
