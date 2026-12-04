"""Pair Lasertec remuneration claims, cash-flow measures and dated shares.

This is a conditional capital reconciliation, not a current valuation.  Book
provisions, tax assets and future share authorizations are different measures.
"""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tasks'))
from p14_lasertec_equity_events import per_share_from_million


def number(value, *, signed=False):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float, str, D)):
        raise ValueError('Explicit numeric measure required')
    try:
        result = D(str(value))
    except Exception as error:
        raise ValueError('Numeric measure required') from error
    if not result.is_finite() or (not signed and result < 0):
        raise ValueError('Finite measure with appropriate sign required')
    return result


def retain_award_cost(base, employee_addback, director_addback, *, measure):
    if measure != 'cash_flow_addback':
        raise ValueError('Book provisions and deferred-tax assets are not CF addbacks')
    values = [number(v, signed=True) for v in (base, employee_addback, director_addback)]
    return None if any(v is None for v in values) else values[0] - values[1] - values[2]


def bonus_bridge(partial_assets, approved_bonus, *, paid, measure):
    if measure != 'approved_gross_bonus' or type(paid) is not bool:
        raise ValueError('Approved bonus and explicit illustrative payment class required')
    assets, bonus = number(partial_assets, signed=True), number(approved_bonus)
    if assets is None or bonus is None:
        return None
    after_assets = assets - bonus if paid else assets
    payable = D(0) if paid else bonus
    return dict(partialAssets=after_assets, bonusPayable=payable,
                partialBridge=after_assets - payable, paymentIsIllustrative=True)


def net_award_adjustment(fair_claim_pv_after_tax, embedded_same_claim_pv_after_tax, *, matched_scope):
    if matched_scope is not True:
        raise ValueError('Same contracts, pool, date, currency and tax basis must match')
    claim = number(fair_claim_pv_after_tax)
    embedded = number(embedded_same_claim_pv_after_tax)
    return None if claim is None or embedded is None else claim - embedded


def rs_contribution(shares, remuneration_price_jpy, *, contribution):
    if type(shares) is not int or shares <= 0 or contribution != 'remuneration_receivable':
        raise ValueError('Actual announced count and remuneration receivable required')
    price = number(remuneration_price_jpy)
    if price is None:
        return None
    return dict(shares=shares, priceJPY=price, contributionMillionJPY=D(shares) * price / 1000000,
                bankCashIncreaseForThisInKindLeg=D(0))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compact(text):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', text))


def main():
    checks, bindings = [], {}

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    archived = json.loads((ROOT / 'tasks/results/p13-forty-ninth-batch-lasertec.json').read_text())['sources']
    sources = {key: dict(archived[key], reviewDate='2026-10-19') for key in ['annual', 'agm']}
    sources['rs'] = dict(path='/tmp/ai-chain-p14-lasertec-awards/rs.pdf',
        url='https://www.lasertec.co.jp/ir/stock/pdf/koukoku.pdf', publicationDate='2026-10-01',
        reviewDate='2026-10-19', sha256='15d373f86e05727a2ac72ac6e18decfbbb1c498e67d717cac0bcd053e77e54ef')
    texts = {}
    for key, source in sources.items():
        check(key + ' original fingerprint', sha(source['path']) == source['sha256'])
        texts[key] = subprocess.check_output(['pdftotext', '-layout', source['path'], '-']).decode().split('\f')
    reader_files = dict(annual='/tmp/ai-chain-p14-lasertec-equity-events/annual-jina.txt',
                        agm='/tmp/ai-chain-p14-lasertec-awards/agm-jina.txt',
                        rs='/tmp/ai-chain-p14-lasertec-awards/rs-jina.txt')
    readers = {}
    for key, path in reader_files.items():
        body = Path(path).read_text()
        check(key + ' official Jina URL', sources[key]['url'] in body)
        readers[key] = compact(body)
        sources[key]['jina'] = dict(path=path, sha256=sha(path),
            retrieval='same-day earlier batch reused' if key == 'annual' else 'fresh this batch')

    def bind(name, source, page, pattern):
        match = re.search(pattern, compact(texts[source][page - 1]))
        check(name, match is not None)
        bindings[name] = dict(source=source, pdfPage=page, pattern=pattern, matchedText=match.group(0))

    bind('group employee provision', 'annual', 60, r'株式給付引当金6872,467')
    bind('group director provision', 'annual', 60, r'役員株式給付引当金[−-]84')
    bind('book bonus818', 'annual', 60, r'役員賞与引当金907818')
    bind('employee CF adjustment1742', 'annual', 65, r'株式給付引当金の増減額.*?△1671,742')
    bind('director CF adjustment84', 'annual', 65, r'役員株式給付引当金の増減額.*?[−-]84')
    bind('employee provision scope', 'annual', 67, r'当社従業員及びグループ会社の役員または従業員')
    bind('delivered RS1104 inside treasury roll', 'annual', 73, r'普通株式\(注\)4,096,042560,7961,1044,655,734')
    bind('RS disposition reason', 'annual', 73, r'減少1,104株は、譲渡制限付株式報酬としての処分')
    bind('tax asset table692 not expense', 'annual', 83, r'繰延税金資産連結会社間内部利益消去.*?株式報酬費用234692')
    bind('parent employee roll', 'annual', 103, r'株式給付引当金39391981,304')
    bind('parent director roll with dashes', 'annual', 103, r'役員株式給付引当金[−-]84[−-]84')
    bind('authorization300 and30000', 'annual', 52, r'年額300百万円以内.*?数の上限を30,000株')
    bind('director remuneration RS35 RSU84', 'annual', 52, r'1,14520781835844')
    bind('approved exact bonus', 'agm', 1, r'総額818,295,969円支給すること.*?承認可決')
    bind('RSU amendment cash or ordinary shares', 'agm', 1, r'金銭の支給または当社普通株式の交付から選択')
    bind('RSU limits unchanged', 'agm', 1, r'上限に変更はございません')
    bind('new announcement date', 'rs', 1, r'2026年10月1日')
    bind('new374 actual announced count', 'rs', 1, r'普通株式374株')
    bind('new contribution price39780', 'rs', 1, r'金39,780円')
    bind('new contribution total14877720', 'rs', 1, r'金14,877,720円')
    bind('noncash remuneration contribution', 'rs', 1, r'金銭報酬債権.*?を出資の目的とする')
    bind('planned October22 not delivered', 'rs', 1, r'給付期日2026年10月22日')
    for key, tokens in dict(annual=['株式報酬費用', '692', '1,104'],
                            agm=['818,295,969', '上限に変更はございません'],
                            rs=['2026年10月1日', '374株', '39,780', '14,877,720', '金銭報酬債権', '2026年10月22日']).items():
        check(key + ' Jina positive body matches', all(token in readers[key] for token in tokens))

    normalization_path = ROOT / 'tasks/results/p14-lasertec-normalization.json'
    events_path = ROOT / 'tasks/results/p14-lasertec-equity-events.json'
    norm = json.loads(normalization_path.read_text())
    events = json.loads(events_path.read_text())
    check('normalization prior audited fingerprint', sha(normalization_path) == '8d573ec5fc7be0013a904aa001e42af7a70eb9905e98535101bdb0a0cc0f52bd')
    old_audit = json.loads((ROOT / 'tasks/results/p14-lasertec-equity-events-audit.json').read_text())
    check('previous share event JSON unchanged', sha(events_path) == old_audit['evidenceHashes'][events_path.name])
    frozen = json.loads((ROOT / 'tasks/results/p14-valuation-acceptance.json').read_text())
    fingerprints = {}
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        fingerprints[group] = frozen[group]
        for path, expected in frozen[group].items():
            check('preserved ' + path, sha(ROOT / path) == expected)
    check('AGENTS preserved', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')

    bonus = D(818295969) / 1000000
    cases = [bonus_bridge(events['partialCapitalBridge'], bonus, paid=paid, measure='approved_gross_bonus') for paid in [False, True]]
    bridge = cases[0]['partialBridge']
    check('bonus counted once paid or payable', all(c['partialBridge'] == D('72878.780031') for c in cases))
    diagnostic = retain_award_cost(89952, 1742, 84, measure='cash_flow_addback')
    check('retained-cost diagnostic not reported cash', diagnostic == 88126)
    check('parent employee roll reconciles', 393 + 919 - 8 == 1304)
    check('group provision total2551', 2467 + 84 == 2551)
    check('unallocated balance CF difference38', (2467 - 687) - 1742 == 38)
    new_rs = rs_contribution(374, 39780, contribution='remuneration_receivable')
    check('announced RS in-kind14.877720', new_rs['contributionMillionJPY'] == D('14.877720'))
    check('planned delivery is future at review date', '2026-10-19' < '2026-10-22')
    check('unknown award adjustment not zero', net_award_adjustment(None, None, matched_scope=True) is None)
    value = D(str(norm['result']['conditionalOperatingValue']))
    numerator = value + bridge
    check('operating value unchanged', value == D(events['operatingValueUnchanged']))
    out = dict(date='2026-10-19', units='million JPY unless shares/date/price explicitly stated', sources=sources,
        sourceBindings=bindings, checks=checks, checksPassed=len(checks),
        provisions=dict(groupEmployeePrior=687, groupEmployeeCurrent=2467, groupDirectorPrior=None,
            groupDirectorCurrent=84, groupCurrentTotal=2551, parentEmployeePrior=393, parentEmployeeIncrease=919,
            parentEmployeeDecrease=8, parentEmployeeCurrent=1304, parentDirectorPrior=None,
            parentDirectorIncrease=84, parentDirectorDecrease=None, parentDirectorCurrent=84,
            parentCurrentTotal=1388, groupLessParentEmployee=1163, decreaseIsVerifiedCash=False),
        cf=dict(employeeAddback=1742, directorAddback=84, sumAddbacks=1826,
            employeeBalanceMovement=1780, unallocatedDifference=38, priorDiagnosticBase=89952,
            costRetentionDiagnostic=diagnostic, diagnosticIsActualFCFF=False, actualAwardCashPaid=None),
        tax=dict(stockCompensationDeferredTaxAsset=692, isAnnualCompensationExpense=False,
            isTaxCashRefund=False, realizedAwardTaxBenefit=None),
        shares=dict(deliveredRSAlreadyInJuneOrdinary=1104, juneOrdinary=89630666,
            augustOrdinary=89706615, snapshotDate='2026-08-31', deliveredRSAddedAgain=False,
            actualCurrentOrdinary=None, newRS=new_rs, boardDate='2026-09-25', announcementDate='2026-10-01',
            plannedDeliveryDate='2026-10-22', actualDeliveryVerified=False,
            futureOrdinaryIfDeliveredWithoutOtherChanges=89706989, futureCountIsCurrentFact=False,
            rsPlusRsuAnnualAuthorizationMillionJPY=300, rsPlusRsuAnnualAuthorizationUnits=30000,
            authorizationIsOutstandingCount=False),
        bonus=dict(approvedGrossAmount=bonus, bookProvision=818, actualPayment=None,
            taxBenefit=None, illustrativePaymentCases=cases),
        capital=dict(previousPartialBridge=events['partialCapitalBridge'], afterApprovedBonus=bridge,
            operatingValueUnchanged=value, numeratorBeforeAwardsAndOtherU=numerator,
            bonusUnitSensitivityJPY=per_share_from_million(bonus, 89706615),
            expression=f'({numerator} - A_award - U_remaining)*1000000/89706615',
            awardNetAdjustment=None, remainingOtherCapital=None, actualCurrentCash=None,
            actualCurrentPerShare=None, identity='U_old_other = approved_bonus + A_award + U_remaining'),
        awardPolicy='After-tax fair PV of same unsettled grant claim minus after-tax PV of that same claim already embedded in FCFF; no blanket credit for future new grants.',
        originalFingerprints=fingerprints, evidenceHashes={str(p.relative_to(ROOT)):sha(p) for p in [normalization_path, events_path]},
        currentFairValue=None, companyComplete=False, goalComplete=False,
        limits=['RS374 planned delivery is not current issued-in-circulation shares or fresh bank cash.',
                'Book2551, DTA692, CF1826 and authorization30000 are not interchangeable measurements.',
                'No simultaneous cash claim deduction and share dilution for the same economic award.',
                'Approved bonus removes one identified item from oldU; reclassification creates no value.',
                'Exact bonus does not remove the rounding limits of other million-JPY source lines.'])
    target = ROOT / 'tasks/results/p14-lasertec-awards.json'
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2, default=lambda v: str(v) if isinstance(v, D) else v) + '\n')
    print(len(checks), 'source/measurement/capital/fingerprint checks; bonus bridge', bridge,
          '; new RS planned374 in-kind', new_rs['contributionMillionJPY'])


if __name__ == '__main__':
    main()
