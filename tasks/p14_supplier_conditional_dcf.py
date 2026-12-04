"""MRVL/ONTO/CAMT: source-bound operating paths and explicit claim allocation."""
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


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    archives = {k: json.loads((ROOT / ('tasks/results/' + v + '.json')).read_text()) for k, v in {
        'MRVL': 'p13-fifty-second-batch-mrvl',
        'ONTO': 'p13-fifty-third-batch-onto',
        'CAMT': 'p13-forty-sixth-batch-camt',
    }.items()}
    sources, texts, bindings = {}, {}, {}

    def load(company, key, fresh=None):
        src = dict(archives[company]['sources'][key])
        assert digest(src['path']) == src['sha256'], 'Archived source changed'
        if fresh:
            src.update(archivedUrl=src['url'], path=fresh, sha256=digest(fresh), accessDate=DATE,
                       method='agent-reach/Jina Reader; same issuer, not independent evidence')
            if company == 'MRVL':
                src['url'] = 'https://www.sec.gov/Archives/edgar/data/1835632/000183563226000025/mrvl-20260801.htm'
        src['reviewDate'] = DATE
        path = Path(src['path'])
        text = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], text=True) if path.suffix == '.pdf' else path.read_text()
        src['extractedTextSha256'] = hashlib.sha256(text.encode()).hexdigest()
        sources[company + ':' + key], texts[company + ':' + key] = src, text

    load('MRVL', 'annual')
    load('MRVL', 'q2', '/tmp/ai-chain-p14-mrvl-q2.txt')
    load('ONTO', 'annual')
    load('ONTO', 'q2', '/tmp/ai-chain-p14-onto-q2.txt')
    load('ONTO', 'closing')
    load('CAMT', 'q2')

    def row(key, label, count, *, page=None, occurrence=0, scale=1):
        body = texts[key].split('\f')[page-1] if page else texts[key]
        # PDF dot leaders and HTML whitespace are formatting, not numeric cells.
        body = re.sub(r'\.{2,}', ' ', body)
        body = ' '.join(body.split())
        number = r'\(?\s*-?\d[\d,]*(?:\.\d+)?\s*\)?|—|―'
        candidates = []
        for match in re.finditer(re.escape(label), body):
            tail = body[match.end():]
            run = re.match(r'[\s$]*((?:(?:' + number + r')[\s$]*){' + str(count) + r'})', tail)
            if run:
                tokens = re.findall(number, run[1])
                values = [0.0 if t.strip() in ['—', '―'] else float(t.strip().replace(' ', '').replace(',', '').replace('(', '-').replace(')', '')) / scale for t in tokens]
                candidates.append((tokens, values, body[max(0, match.start()-40):match.end()+len(run[0])+70]))
        assert len(candidates) > occurrence, (key, label, candidates)
        tokens, values, excerpt = candidates[occurrence]
        bindings[key + ':' + label + ':' + str(occurrence)] = dict(tokens=tokens, values=values, scale=scale, page=page, excerpt=excerpt)
        return values

    m_ann = row('MRVL:annual', 'Operating income (loss)', 3, page=68)[0]
    m_half = row('MRVL:q2', 'Operating income', 4)
    m_cash = row('MRVL:q2', 'Cash and cash equivalents', 2)[0]
    m_debt = row('MRVL:q2', 'estimated aggregate fair value of the unsecured senior notes was', 1)[0] * 1000
    m_contingent = row('MRVL:q2', 'Contingent consideration liability', 4)[-1]
    m_forward = row('MRVL:q2', 'Forward stock purchase contract', 4)[-1]
    o_ann = row('ONTO:annual', 'Operating income', 3, page=65, scale=1000)[0]
    o_half = row('ONTO:q2', 'Operating income', 4, scale=1000)
    o_cash = row('ONTO:q2', 'Cash and cash equivalents', 2, scale=1000)[0]
    o_sec = row('ONTO:q2', 'Marketable securities', 2, scale=1000)[0]
    o_debt_book, o_debt_fair = row('ONTO:q2', 'Total senior convertible notes', 2, scale=1000)
    # Closing consideration is approximate; no precision beyond its disclosure implied.
    close_text = ' '.join(texts['ONTO:closing'].split())
    assert '61,123,436' in close_text
    cost_match = re.search(r'aggregate purchase price of approximately \$([\d,.]+) million', close_text)
    assert cost_match, 'Closing consideration not located'
    rigaku_cost = float(cost_match[1].replace(',', ''))
    assert rigaku_cost == archives['ONTO']['balance']['rigakuCostUSDApprox']
    bindings['ONTO:closing:consideration'] = dict(value=rigaku_cost, approximate=True, excerpt=close_text[max(0, close_text.index('720')-180):close_text.index('720')+200])
    c_profit = row('CAMT:q2', 'Operating income', 5, page=7, scale=1000)
    c_cash = row('CAMT:q2', 'Cash and cash equivalents', 2, page=6, scale=1000)[0]
    c_dep = row('CAMT:q2', 'Short-term deposits', 2, page=6, scale=1000)[0]
    c_sec = [row('CAMT:q2', 'Marketable securities', 2, page=6, occurrence=i, scale=1000)[0] for i in [0, 1]]
    c_debt = row('CAMT:q2', 'Convertible notes', 2, page=6, scale=1000)[0]
    specs = {
        'MRVL': dict(ebit=m_ann+m_half[2]-m_half[3], unit='million USD', period='TTM ended 2026-08-01',
                     tax=.21, growth=.20, roc=.30, low=.15, terminal=.12, strong=.30, strongRoc=.40,
                     bridgeIntercept=m_cash-m_debt-m_contingent+m_forward,
                     bridgeParts=dict(cash=m_cash, seniorDebtFairRounded=m_debt, contingentFair=m_contingent, forwardFairAsset=m_forward),
                     capitalFormula='all-equity residual = operating value - 1585.700 - U; ordinary/preferred/warrants allocation remains unresolved',
                     additionalAssetValues={},
                     unknownU='required/unavailable cash + debt rounding/value changes + other financial/transition claims - other nonoperating assets + post-balance changes; no double charge of contingent settlement shares',
                     allocation='NVIDIA preferred participates as converted: do not subtract its original proceeds as debt. Existing and subsequent customer warrants require consistent dilution/cash-flow accounting. No per-common-share result.',
                     limitation='Contingent remeasurement and forward gains are below EBIT; no addback to operating profit. Capacity prepayments, licenses and acquisition reinvestment must fit the growth budget.'),
        'ONTO': dict(ebit=o_ann+o_half[2]-o_half[3], unit='million USD',
                     period='FY2025 plus H1 2026 less H1 2025; 2025-06-29 to 2026-06-30, not exactly 365 days',
                     tax=.21, growth=.15, roc=.25, low=.12, terminal=.12, strong=.25, strongRoc=.35,
                     bridgeIntercept=o_cash+o_sec-o_debt_fair-rigaku_cost,
                     bridgeParts=dict(cash=o_cash, securities=o_sec, convertibleFairJune=o_debt_fair,
                                      convertibleBook=o_debt_book, convertiblePrincipal=1500,
                                      illustrativeRigakuCashOutflow=rigaku_cost),
                     capitalFormula='residual = operating value - 820.100 + Rigaku value + capped-call value - U; post-June cash not verified',
                     additionalAssetValues=dict(Rigaku=None, cappedCall=None),
                     unknownU='required/unavailable cash + actual settlement/FX/fees minus approximate Rigaku outflow + other claims - other nonoperating assets + all post-balance changes',
                     allocation='Debt fair value already includes conversion right: do not add full conversion shares again. Capped-call value is separate and unknown; its already-paid premium is not deducted twice.',
                     limitation='Reported EBIT includes Semilab integration; Rigaku is not consolidated. Annual-to-calendar period change retained. June fair debt value is not an October quote.'),
        'CAMT': dict(ebit=c_profit[4]+c_profit[0]-c_profit[1], unit='million USD', period='TTM ended 2026-06-30; Q2 release GAAP figures, unaudited',
                     tax=.20, growth=.15, roc=.25, low=.12, terminal=.12, strong=.25, strongRoc=.35,
                     bridgeIntercept=c_cash+c_dep+sum(c_sec)-c_debt,
                     bridgeParts=dict(cash=c_cash, deposits=c_dep, currentSecurities=c_sec[0], noncurrentSecurities=c_sec[1], convertibleBookProxy=c_debt),
                     capitalFormula='residual = operating value + 327.340 - U; convertible fair-minus-book and financing leases remain unknown',
                     additionalAssetValues={},
                     unknownU='convertible fair value minus book + finance-lease liabilities + required/unavailable cash + other claims - other nonoperating assets + post-balance changes',
                     allocation='Use debt-value convention; full conversion share count cannot be added on top of the same convertible value. Old note settlement notice does not determine new note terms.',
                     limitation='Complete H1 cash flow still missing. Q3 preliminary revenue does not supply Q3 cash or profit. Annual debt-extinguishment loss is below EBIT, not an operating addback.'),
    }
    checks = {
        'MRVL_TTM_reported_profit': math.isclose(specs['MRVL']['ebit'], 1561.3, abs_tol=1e-6),
        'ONTO_TTM_reported_profit': math.isclose(specs['ONTO']['ebit'], 134.610, abs_tol=1e-6),
        'CAMT_TTM_reported_profit': math.isclose(specs['CAMT']['ebit'], 118.022, abs_tol=1e-6),
        'MRVL_claim_bridge': math.isclose(specs['MRVL']['bridgeIntercept'], -1585.7, abs_tol=1e-6),
        'ONTO_paid_investment_not_free_asset': math.isclose(specs['ONTO']['bridgeIntercept'], -820.1, abs_tol=1e-6),
        'CAMT_book_proxy_not_fair_debt': math.isclose(specs['CAMT']['bridgeIntercept'], 327.34, abs_tol=1e-6),
        'ONTO_conversion_premium_not_ignored': math.isclose(o_debt_fair-1500, 482.25, abs_tol=1e-6),
    }
    for company, s in specs.items():
        cases = [Case('A 温和增长', .05, s['tax'], .10, .15, .10),
                 Case('B 持续增长', s['growth'], s['tax'], .10, s['roc'], s['terminal']),
                 Case('C 同增长低投入效率', s['growth'], s['tax'], .10, s['low'], s['terminal']),
                 Case('D 强扩张投入', s['strong'], s['tax'], .10, s['strongRoc'], s['terminal']),
                 Case('E 首年利润收缩', .05, s['tax'], .10, .15, .10, first_growth=-.30)]
        results = [evaluate(s['ebit'], case) for case in cases]
        s.update(cases=results, normalizedEBIT=None, U=None, actualCurrentEquityValue=None, companyComplete=False)
        checks[company + '_cash_budget_and_terminal'] = all(
            math.isclose(y['nopat']-y['netReinvestment'], y['fcff'], abs_tol=1e-7)
            for r in results for y in r['years']) and all(r['terminalNetReinvestment'] > 0 for r in results)
        checks[company + '_same_growth_less_efficient'] = results[2]['conditionalOperatingValue'] < results[1]['conditionalOperatingValue']
        checks[company + '_shock_no_free_release'] = results[4]['years'][0]['netReinvestment'] == 0 and results[4]['conditionalOperatingValue'] < results[0]['conditionalOperatingValue']
        checks[company + '_unknowns_not_zero'] = s['U'] is None and s['normalizedEBIT'] is None and s['actualCurrentEquityValue'] is None
    assert all(checks.values()), checks
    output = dict(date=DATE, status='conditional operating paths; full current valuation incomplete',
                  sources=sources, sourceBindings=bindings, companies=specs, checks=checks,
                  codeHashes={p.name:digest(p) for p in [Path(__file__), ROOT/'tasks/p14_besi_conditional_dcf.py']},
                  conventions=[
                      'Operating rent, R&D, SBC, reported amortisation and restructuring retained in EBIT. No automatically normalized base.',
                      'Year-end net reinvestment budget covers growth capex/intangibles, finance-lease assets, working capital, licenses and acquisitions less economic replacement depreciation; no costless maintenance claim.',
                      'Taxes, growth, discount and incremental return are research assumptions; terminal cash still reinvests. No probability weights.',
                      'Operating lease expense convention: retain rent, omit matching lease debt. Financing leases require both investment and liability matching.',
                      'Capital formulas are symbolic; unresolved asset values and U are not set to zero. No common-share price or current market comparison.',
                  ], goalComplete=False)
    (ROOT/'tasks/results/p14-supplier-conditional-dcf.json').write_text(json.dumps(output, ensure_ascii=False, indent=2)+'\n')
    for c, s in specs.items():
        print(c, 'EBIT', round(s['ebit'], 3), 'capital intercept', round(s['bridgeIntercept'], 3))
        for r in s['cases']:
            print(r['name'], 'investment', round(r['years'][0]['netReinvestment'],3), 'FCFF', round(r['years'][0]['fcff'],3), 'EV', round(r['conditionalOperatingValue'],3), 'TV', round(100*r['terminalShare'],2))
    print(len(checks), 'checks passed')


if __name__ == '__main__':
    main()
