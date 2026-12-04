"""Source-bound rolling profit bridge; normalization assumptions stay conditional."""
import hashlib
import json
import math
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_conditional_dcf import Case, evaluate

ROOT = Path(__file__).resolve().parents[1]


def main():
    prior = json.loads((ROOT / 'tasks/results/p14-expanded-conditional-dcf.json').read_text())
    annual = dict(prior['sources']['SNPS:annual'])
    quarter = dict(prior['sources']['SNPS:q3'])
    quarter.update(path='/tmp/ai-chain-p14-snps-normalization-q3.txt', accessDate='2026-10-19')
    sources = {'annual': annual, 'quarter': quarter}
    texts = {}
    for key, source in sources.items():
        raw = Path(source['path']).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if key == 'annual':
            assert digest == source['sha256'], 'Archived annual source changed'
        source['sha256'] = digest
        text = raw.decode()
        start = text.index('Total segment adjusted operating income')
        texts[key] = text[start:text.index('The CODM does not use', start)]
    labels = [
        'Total segment adjusted operating income',
        'Amortization of acquired intangible assets',
        'Stock-based compensation expense',
        'Restructuring charges',
        'Acquisition/divestiture related items',
        'Deferred compensation plan',
        'Total operating income',
    ]
    bindings, bridge = {}, []
    for label in labels:
        parsed = {}
        for key, text in texts.items():
            tail = text.split(label, 1)[1]
            # Immediate table cells only, including the source's em-dash zero.
            tokens = re.match(r'[\s$]*((?:(?:\(?\d[\d,]*(?:\.\d+)?\)?|—)[\s$]*)+)', tail)
            assert tokens is not None, (key, label)
            cells = re.findall(r'\(?\d[\d,]*(?:\.\d+)?\)?|—', tokens[1])
            assert len(cells) == (3 if key == 'annual' else 4), (key, label, cells)
            parsed[key] = [0.0 if c == '—' else float(c.strip('()').replace(',', '')) / 1000 for c in cells]
            bindings[key + ':' + label] = {'tokens': cells, 'millionUSD': parsed[key]}
        annual_value, current, comparative = parsed['annual'][0], parsed['quarter'][2], parsed['quarter'][3]
        bridge.append(dict(label=label, annual=annual_value, currentNineMonths=current,
                           priorNineMonths=comparative, ttm=annual_value+current-comparative))
    rows = {r['label']: r for r in bridge}
    value = lambda label: rows[label]['ttm']
    ebit = value('Total operating income')
    amort = value('Amortization of acquired intangible assets')
    restructure = value('Restructuring charges')
    acquisition = value('Acquisition/divestiture related items')
    before_replacement = ebit + amort + restructure + acquisition
    spec = prior['companies']['SNPS']
    common = Case('同增长同投入效率', .10, .21, .10, .20, .10)
    scenarios = []
    for retained in [1.0, .5, 0.0]:
        replacement = amort * retained
        operating_base = before_replacement - replacement
        result = evaluate(operating_base, common)
        result.update(retainedAmortizationFraction=retained,
                      incrementalEconomicReplacement=replacement,
                      conditionalOperatingProfit=operating_base,
                      capitalResidualBeforeTransitionAndU=result['conditionalOperatingValue']+spec['knownBridge'],
                      transitionCashPV=None, otherU=None, currentFairValue=None)
        scenarios.append(result)
    # The plan is an estimate of charges, not a disclosed remaining cash schedule.
    qtext = Path(quarter['path']).read_text()
    plan = ' '.join(qtext.split('Note 10. Restructuring Charges', 1)[1].split('Note 11.', 1)[0].split())
    assert '$425.0 million to $500.0 million' in plan
    assert '$171.4 million' in plan and '$64.9 million' in plan
    bindings['quarter:restructuringPlan'] = {'excerpt': plan}
    cash_paid = 171.4
    transition = {
        'reportedCashPaidNineMonths': cash_paid,
        'reportedLiabilityRounded': 64.9,
        'estimatedTotalCharges': [425.0, 500.0],
        'expectedChargesNotYetRecognized': [425.0-restructure, 500.0-restructure],
        'cashBudgetIfAllEstimatedChargesEventuallyPaid': [425.0-cash_paid, 500.0-cash_paid],
        'cashBudgetIsDisclosedRemainingCash': False,
        'actualPaymentSchedule': None,
        'rule': 'A separate transition deduction only if excluded from operating cash paths; remove the same obligation from U. No full recurring addback plus omission of transition cash.'
    }
    marginal = evaluate(ebit+100, common)['conditionalOperatingValue']-evaluate(ebit, common)['conditionalOperatingValue']
    checks = {
        'annual_reconciliation': math.isclose(bridge[0]['annual']-sum(r['annual'] for r in bridge[1:-1]), bridge[-1]['annual'], abs_tol=1e-6),
        'current_nine_reconciliation': math.isclose(bridge[0]['currentNineMonths']-sum(r['currentNineMonths'] for r in bridge[1:-1]), bridge[-1]['currentNineMonths'], abs_tol=1e-6),
        'prior_nine_reconciliation': math.isclose(bridge[0]['priorNineMonths']-sum(r['priorNineMonths'] for r in bridge[1:-1]), bridge[-1]['priorNineMonths'], abs_tol=1e-6),
        'TTM_reconciliation': math.isclose(bridge[0]['ttm']-sum(r['ttm'] for r in bridge[1:-1]), ebit, abs_tol=1e-6),
        'matches_published_EBIT': math.isclose(ebit, spec['ebit'], abs_tol=1e-6),
        'SBC_and_deferred_compensation_retained': math.isclose(before_replacement, bridge[0]['ttm']-value('Stock-based compensation expense')-value('Deferred compensation plan'), abs_tol=1e-6),
        'reported_liability_rounding': abs(restructure-cash_paid-64.9) < .05,
        'replacement_monotonicity': all(scenarios[i]['conditionalOperatingValue'] < scenarios[i+1]['conditionalOperatingValue'] for i in range(2)),
        'no_current_fair_value': all(s['currentFairValue'] is None and s['otherU'] is None and s['transitionCashPV'] is None for s in scenarios),
        'no_plan_as_cash_fact': transition['cashBudgetIsDisclosedRemainingCash'] is False,
    }
    assert all(checks.values()), checks
    out = dict(date='2026-10-19', period='TTM ended 2026-07-31', unit='million USD',
               sources=sources, sourceBindings=bindings, bridge=bridge,
               preReplacementProfitAfterHypotheticalCostExpiry=before_replacement,
               transition=transition, cases=scenarios, checks=checks,
               conditionalValueChangePer100EBIT=marginal,
               chosenNormalizedEBIT=None, currentFairValue=None, companyComplete=False,
               modelCodeSha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               engineCodeSha256=hashlib.sha256((ROOT / 'tasks/p14_besi_conditional_dcf.py').read_bytes()).hexdigest(),
               capitalBridgeSourceSha256=hashlib.sha256((ROOT / 'tasks/results/p14-expanded-conditional-dcf.json').read_bytes()).hexdigest(),
               conventions=[
                   'All normalization cases assume restructuring/acquisition cost expiry; this is not a reported fact or base-case selection.',
                   'Keep SBC, deferred compensation, current R&D, selling costs and operating rents. Incremental replacement is beyond expenses already retained.',
                   '0/50/100% of acquired amortization are stress parameters, not measured maintenance requirements or probabilities.',
                   'Tax 21%, growth 10%, incremental return 20% fading to 10%, WACC 10%, terminal growth 3% are fixed research assumptions.',
                   'Net growth reinvestment is separate from economic replacement already charged to profit. Do not also add back amortization in forecast FCFF.',
                   'Tax deductibility, transition cash timing and further capital changes remain unresolved; no current market comparison.',
               ])
    target = ROOT / 'tasks/results/p14-snps-normalization.json'
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
    print('TTM bridge:', {r['label']: round(r['ttm'], 3) for r in bridge})
    for case in scenarios:
        print('replacement fraction', case['retainedAmortizationFraction'],
              'EBIT', round(case['conditionalOperatingProfit'], 3),
              'EV', round(case['conditionalOperatingValue'], 3),
              'residual before transition/U', round(case['capitalResidualBeforeTransitionAndU'], 3))
    print('Conditional EV change per 100 EBIT:', round(marginal, 3))
    print(len(checks), 'checks passed')


if __name__ == '__main__':
    main()
