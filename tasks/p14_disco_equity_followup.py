"""Reconcile DISCO's disclosed August share events with the dated reference.

Keeps the earlier four-company result as a baseline. No option valuation,
normalised cash estimate, current market cap or current fair value is inferred.
"""
from datetime import datetime, timezone
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re

import fitz

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'tasks/results'
WORK = Path('/tmp/ai-chain-p14-remaining-source-1')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    checks = []

    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    sources = {}
    for name, pages in [('rs-aug', [1]), ('options-aug', [1]),
                        ('rs-july', [2]), ('options-july', [2, 3])]:
        path = WORK / f'disco-{name}.pdf'
        doc = fitz.open(path)
        text = '\n'.join(page.get_text() for page in doc)
        sources[name] = dict(url=(WORK / f'disco-{name}-url.txt').read_text().strip(),
                             path=str(path), sha256=sha(path), pdfPages=len(doc),
                             actuallyViewedPages=pages, text=text)

    rs = sources['rs-aug']['text']
    option = sources['options-aug']['text']
    rs_terms = sources['rs-july']['text']
    option_terms = sources['options-july']['text']
    check('RS August completion date', 'August 7, 2026' in rs and 'completed today' in rs)
    issued = int(re.search(r'([\d,]+) shares of the Company', rs).group(1).replace(',', ''))
    issuance_price = D(re.search(r'¥([\d,]+) per share', rs).group(1).replace(',', ''))
    issuance_amount = D(re.search(r'Total issuance amount\s+¥([\d,]+)', rs).group(1).replace(',', ''))
    check('RS issuance amount reconciles', issued == 3000 and issued * issuance_price == issuance_amount == D(205770000))
    check('RS monetary claims contributed in kind',
          'Monetary Claims' in rs_terms and 'payment in kind' in rs_terms and '205,770,000' in rs_terms)

    rights = int(re.search(r'(\d+) rights \(', option).group(1))
    shares_per_right = int(re.search(r'right shall be (\d+) shares', option).group(1))
    contingent = int(re.search(r'common stock\s+([\d,]+) shares', option).group(1).replace(',', ''))
    grant_per_right = D(re.search(r'¥([\d,]+) per share acquisition right', option).group(1).replace(',', ''))
    exercise_per_share = D(re.findall(r'¥([\d,]+) per share\)', option)[-1].replace(',', ''))
    check('options represent contingent shares only', rights == 36 and shares_per_right == 100 and contingent == rights * shares_per_right == 3600)
    check('option terms permit claim offset; no cash receipt inferred',
          'monetary payment' in option_terms and 'can be offset by' in option_terms and 'remuneration claims' in option_terms)
    check('option exercise is a future period',
          re.search(r'from August 8, 2028 to August 7, 2034', option_terms) is not None)
    check('option grant and exercise amounts differ', grant_per_right == D(2056600) and exercise_per_share == D(71426))

    baseline = json.loads((RESULTS / 'p14-four-capital-market.json').read_text())
    old = baseline['companies']['DISCO']
    price = D(old['price'])
    old_shares = int(old['referenceShares'])
    new_shares = old_shares + issued
    reference = price * new_shares / 1000000
    numerator = D(old['numerator'])
    gap = reference - numerator
    check('June net-share baseline, not EPS average', old_shares == 108483729 - 16004)
    check('known RS increment only; options excluded', new_shares == 108470725 and new_shares != old_shares + issued + contingent)
    check('reference scale reconciles', reference == D('5841148.54125'))
    check('reference delta is price times actual issued increment', reference - D(old['reference']) == price * issued / 1000000 == D('161.55'))
    check('conditional expression retains operating and capital assumptions', numerator == D('2075675.4761896273'))
    check('gap reconciles without inventing U', gap == D('3765473.0650603727') and gap + numerator == reference)
    check('grant-date amount and hypothetical future exercise receipt reconciled',
          grant_per_right * rights / 1000000 == D('74.0376') and exercise_per_share * contingent / 1000000 == D('257.1336'))

    acceptance = json.loads((RESULTS / 'p14-valuation-acceptance.json').read_text())
    for key, count in [('artifactFingerprints', 8), ('checkedInputAndCodeFingerprints', 19)]:
        check(key + ' count', len(acceptance[key]) == count)
        for relative, fingerprint in acceptance[key].items():
            check('unchanged ' + relative, sha(ROOT / relative) == fingerprint)
    check('AGENTS unchanged', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')

    for source in sources.values():
        source.pop('text')
    out = dict(verifiedAt=datetime.now(timezone.utc).isoformat(), date='2026-10-19',
               baselineResultSha256=sha(RESULTS / 'p14-four-capital-market.json'), sources=sources,
               restrictedShares=dict(actualIssuedIncrement=issued, issuancePriceJPY=issuance_price,
                                     issuanceAmountMillionJPY=issuance_amount / 1000000,
                                     settlement='remuneration claims contributed in kind',
                                     externalCashReceiptFromThisContribution=0),
               options=dict(rights=rights, sharesPerRight=shares_per_right, contingentShares=contingent,
                            grantDateAmountMillionJPY=grant_per_right * rights / 1000000,
                            issueSettlement='terms permit remuneration-claim offset; actual cash settlement not separately verified',
                            actualIssueCashReceipt=None,
                            exercisePriceJPY=exercise_per_share, exerciseStart='2028-08-08', exerciseEnd='2034-08-07',
                            hypotheticalFutureFullExerciseMillionJPY=exercise_per_share * contingent / 1000000,
                            actualFutureExerciseCash=None, currentClaimFairValue=None,
                            actualPeriodExpenseAndTax=None),
               comparison=dict(closeDate='2026-10-16', priceJPY=price, juneNetShares=old_shares,
                               referenceSharesAfterOnlyKnownRS=new_shares, referenceMillionJPY=reference,
                               referenceChangeMillionJPY=reference - D(old['reference']),
                               unchangedWorkingEquityIntercept=numerator, comparisonGapIntercept=gap,
                               residual='U_D remains unknown, including subsequent award/expense/tax and claim net differences',
                               currentNetShares=None, currentMarketCapitalization=None, currentFairValue=None),
               limits=['June treasury is retained only as a dated baseline; other changes remain unknown.',
                       'RS issuance amount is not cash or an extra capital deduction on top of issued-share dilution.',
                       'Option grant-date amount is not its October fair value or a confirmed current expense.',
                       'Old June option-rights proxy1197 is not deducted again; later claim/expense/tax net differences remain in U_D.',
                       'Future possible exercise cash is not current cash, not a forecast, and not added to capital.',
                       'No new normalised cash evidence; decisive cash/valuation gaps remain open.'],
               checks=checks, checksPassed=len(checks), fullValuationComplete=False, goalComplete=False)
    (RESULTS / 'p14-disco-equity-followup.json').write_text(json.dumps(out, ensure_ascii=False, indent=2, default=str) + '\n')
    print(f'{len(checks)} source, share, noncash, period, arithmetic and original-fingerprint checks passed.')


if __name__ == '__main__':
    main()
