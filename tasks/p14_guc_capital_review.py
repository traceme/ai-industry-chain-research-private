"""Dated GUC capital claims and an issued-share market reference, not fair value."""
from datetime import date
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'tasks/results'
WORK = Path('/tmp/ai-chain-p14-guc-capital-review')
DAILY_URL = 'https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20261019&stockNo=3443'
BASIC_URL = 'https://openapi.twse.com.tw/v1/opendata/t187ap03_L'
PROFILE_URL = 'https://www.twse.com.tw/pdf/ch/3443_ch.pdf'
HALF_URL = 'https://www.guc-asic.com/upload/2026_07_30/8_202607301505036267hcvmS1.pdf'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(name):
    return json.loads((RESULTS / name).read_text())


def reader_json(path):
    body = Path(path).read_text().split('Markdown Content:', 1)[1].strip()
    return json.loads(body)


def dated_close(payload, requested_day, symbol):
    """The response/request date alone does not prove the observed trade date."""
    if payload.get('stat') != 'OK' or symbol not in payload.get('title', ''):
        raise ValueError('wrong symbol or unsuccessful exchange response')
    year, month, day = map(int, requested_day.split('-'))
    roc = f'{year - 1911:03d}/{month:02d}/{day:02d}'
    fields = payload['fields']
    index = fields.index('收盤價')
    matches = [row for row in payload['data'] if row[0] == roc]
    if len(matches) != 1:
        raise ValueError('no unique observed row for requested trade date')
    value = D(matches[0][index].replace(',', ''))
    if value <= 0:
        raise ValueError('invalid observed closing price')
    return value


def issued_reference(price, shares):
    if price is None or shares is None:
        return None
    price, shares = D(str(price)), D(str(shares))
    if price <= 0 or shares <= 0 or shares != shares.to_integral_value():
        raise ValueError('price and integral issued shares must be positive')
    return price * shares / 1000000


def move_claim(known_bridge, reserve, operating_value, claim):
    """Move a claim from residual U to dated capital; never change operating CF."""
    if any(value is None for value in [known_bridge, reserve, operating_value, claim]):
        return dict(knownBridge=None, afterReserve=None, numerator=None, currentFairValue=None)
    bridge, cash, operation, amount = [D(str(v)) for v in [known_bridge, reserve, operating_value, claim]]
    if amount < 0:
        raise ValueError('claim amount must be nonnegative')
    return dict(knownBridge=bridge - amount, afterReserve=bridge - amount - cash,
                numerator=operation + bridge - amount - cash, currentFairValue=None)


def main():
    checks = []

    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    acceptance = read('p14-valuation-acceptance.json')
    for group, count in [('artifactFingerprints', 8), ('checkedInputAndCodeFingerprints', 19)]:
        check(group + ' count', len(acceptance[group]) == count)
        for name, digest in acceptance[group].items():
            check('unchanged ' + name, sha(ROOT / name) == digest)
    check('AGENTS unchanged', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')

    prior = read('p14-guc-liquidity.json')
    prior_audit = read('p14-guc-liquidity-audit.json')
    norm = read('p14-guc-normalization.json')
    norm_audit = read('p14-guc-normalization-audit.json')
    check('original liquidity JSON', sha(RESULTS / 'p14-guc-liquidity.json') == prior_audit['evidenceHashes']['p14-guc-liquidity.json'])
    check('original liquidity code', sha(ROOT / 'tasks/p14_guc_liquidity.py') == prior_audit['hashes']['tasks/p14_guc_liquidity.py'])
    check('original normalization JSON', sha(RESULTS / 'p14-guc-normalization.json') == norm_audit['evidenceHashes']['p14-guc-normalization.json'])
    check('original normalization code', sha(ROOT / 'tasks/p14_guc_normalization.py') == norm_audit['hashes']['tasks/p14_guc_normalization.py'])
    pdf = Path(prior['source']['path'])
    text_path = Path(prior['source']['textPath'])
    check('half PDF fingerprint', sha(pdf) == prior['source']['sha256'])
    check('half text fingerprint', sha(text_path) == prior['source']['textSha256'])
    text = text_path.read_text()

    daily = reader_json(WORK / 'twse-daily.txt')
    close = dated_close(daily, '2026-10-19', '3443')
    previous_close = dated_close(daily, '2026-10-16', '3443')
    check('observed close not request-date inference', close == D('7830') and previous_close == D('7480'))
    records = reader_json(WORK / 'twse-basic.txt')
    records = [row for row in records if row.get('公司代號') == '3443']
    check('unique issuer record', len(records) == 1)
    basic = records[0]
    check('basic date retained separately', basic['出表日期'] == '1151018')
    issued = D(basic['已發行普通股數或TDR原股發行股數'])
    paid_capital = D(basic['實收資本額'])
    par = D(re.search(r'(\d+\.\d+)元', basic['普通股每股面額'])[1])
    preferred = D(basic['特別股']) if basic.get('特別股') is not None else None
    private = D(basic['私募股數']) if basic.get('私募股數') is not None else None
    check('explicit issued-share count', issued == 134011911)
    check('par and paid capital reconcile', issued * par == paid_capital == D('1340119110'))
    check('preferred and private shares explicitly reported zero', preferred == 0 and private == 0)
    profile = (WORK / 'twse-profile-layout.txt').read_text()
    check('profile production date is not trade date', '產製日期: 2026/10/19' in profile and '10/16' in profile and '7480.0' in profile)
    check('profile paid capital corroborates scope', '1,340,119,110' in profile)

    # New capital-scope fields, rather than another retrieval of resolved cash.
    bindings = {}
    for label, token in [('Net defined benefit liabilities (Note 16)', '4,321'),
                         ('Guarantee deposits (Note 26)', '3,510'),
                         ('Refundable deposits (Note 29)', '386,654'),
                         ('Deferred income tax assets (Note 23)', '19,277'),
                         ('Deferred income tax liabilities (Note 23)', '149,173')]:
        line = next(line for line in text.splitlines() if label in line)
        check('balance source binding ' + label, token in line)
        bindings[label] = dict(row=line.strip(), token=token)
    ownership = text.split('Percentage of Ownership', 1)[1].split('Retirement Benefits', 1)[0]
    check('seven wholly-owned consolidated subsidiaries', ownership.count('100%') == 21 and 'GUC-Vietnam' in ownership and 'GUC-Shanghai' in ownership)
    check('pension expenses remain in G&A', 'expenses in general and administrative expenses' in text and '$156 thousand' in text)
    check('pension change already in historical operating cash scope', D(norm['halfCash']['pension'][0]) == D('-.626'))

    financing = text.split('26. CASH FLOW INFORMATION', 1)[1].split('27. CAPITAL MANAGEMENT', 1)[0]
    guarantee_row = next(line for line in financing.splitlines() if 'Guarantee deposits' in line)
    check('guarantee debt roll-forward source', all(t in guarantee_row for t in ['3,467', '(14)', '57', '3,510']))
    guarantee = D('3.510')
    check('financing guarantee roll-forward', D('3.467') - D('.014') + D('.057') == guarantee)
    categories = text.split('c. Categories of financial instruments', 1)[1].split('d. Financial risk', 1)[0]
    liability_subset = next(line for line in categories.splitlines() if 'Guarantee deposits' in line)
    asset_subset = next(line for line in categories.splitlines() if 'Refundable deposits' in line)
    check('financial subset distinct from total guarantee', '3,228' in liability_subset)
    check('financial subset distinct from total refundable asset', '342,474' in asset_subset)
    check('no automatic classification of financial assets as excess cash', D('386.654') - D('342.474') == D('44.180'))

    capital = move_claim(prior['capital']['knownBridge'], prior['capital']['reserve'],
                         prior['capital']['unchangedOperatingValue'], guarantee)
    check('known dated capital after one claim', capital['knownBridge'] == D('10096.575'))
    check('reserve only deducted once', capital['afterReserve'] == D('-9903.425'))
    check('new numerator', capital['numerator'] == D('142033.1017597822'))
    check('same-scope U identity, not new value', D(prior['capital']['numeratorBeforeOtherU']) - guarantee == capital['numerator'])
    reference = issued_reference(close, issued)
    required_operation = reference - capital['afterReserve']
    difference = reference - capital['numerator']
    check('issued reference units', reference == D('1049313.26313'))
    check('market comparison identity', required_operation - D(prior['capital']['unchangedOperatingValue']) == difference)
    check('market comparison intercept', difference == D('907280.1613702178'))
    check('old operating CF and value preserved', prior['allocation']['originalFcffAndOperatingValueUnchanged'] is True)

    output = dict(date='2026-10-19', unit='million NTD unless price/shares noted',
                  sources=dict(half=dict(url=HALF_URL, path=str(pdf), sha256=sha(pdf), originalPeriod='2026-06-30', pagesActuallyViewed=[4,11,18,28,29]),
                               daily=dict(url=DAILY_URL, path=str(WORK / 'twse-daily.txt'), sha256=sha(WORK / 'twse-daily.txt'), observedTradeDate='2026-10-19'),
                               basic=dict(url=BASIC_URL, path=str(WORK / 'twse-basic.txt'), sha256=sha(WORK / 'twse-basic.txt'), recordDate='2026-10-18'),
                               profile=dict(url=PROFILE_URL, path=str(WORK / 'twse-profile.pdf'), sha256=sha(WORK / 'twse-profile.pdf'), productionDate='2026-10-19', lastDisplayedTradeDate='2026-10-16')),
                  bindings=bindings,
                  market=dict(closeNTD=close, previousCloseNTD=previous_close, observedReturn=close/previous_close-1,
                              issuedShares=issued, issuedRecordDate='2026-10-18', preferredShares=preferred, privateShares=private,
                              paidCapitalNTD=paid_capital, parNTD=par, issuedScaleReference=reference,
                              actualCurrentTreasuryShares=None, actualCurrentOutstandingShares=None, actualCurrentMarketCapitalization=None,
                              issuedReferenceIsVerifiedNetOutstandingMarketCap=False),
                  claims=dict(balanceDate='2026-06-30', guaranteeLiability=guarantee, financialGuaranteeSubset='3.228', guaranteeSubsetDifference='0.282',
                              policy='Debt-like capital claim at dated total carrying value; do not deduct historical financing cash or full future repayment again in FCFF',
                              actualCurrentGuaranteeValue=None, refundableDepositAsset='386.654', financialRefundableSubset='342.474', subsetDifference='44.180',
                              refundableAssetIsFreeCash=False, pensionLiability='4.321', pensionGandAExpenseHalf='.156', pensionOperatingCashChange='-.626',
                              pensionFundingNetAdjustment=None, deferredTaxAsset='19.277', deferredTaxLiability='149.173', taxCashNetAdjustment=None,
                              juneNoncontrollingInterests=0, whollyOwnedSubsidiaries=7, currentNoncontrollingInterests=None),
                  capital=dict(**capital, balanceDate='2026-06-30', guaranteeClaimMovedFromU=guarantee,
                               originalOperatingValue=prior['capital']['unchangedOperatingValue'], reserve=prior['capital']['reserve'],
                               U_identity='old U_other =3.510+U_rest at the same scope', remainingU=None,
                               guaranteeCashRepaidInFcffAgain=False, actualCurrentCapital=None),
                  comparison=dict(issuedReference=reference, requiredOperatingValueIntercept=required_operation,
                                  requiredOperatingValueFormula='1059216.68813 + U_rest',
                                  marketMinusWorkingEquityIntercept=difference,
                                  marketMinusWorkingEquityFormula='907280.1613702178 + U_rest',
                                  scope='Issued-share scale reference using Oct19 close/Oct18 basic record; June capital plus selected cash budget. Treasury and later capital remain unverified.',
                                  currentFairValue=None, inferredSafetyMargin=None, thesisStageChanged=False),
                  originalGucLiquiditySHA256=sha(RESULTS / 'p14-guc-liquidity.json'),
                  originalGucNormalizationSHA256=sha(RESULTS / 'p14-guc-normalization.json'),
                  checks=checks, checksPassed=len(checks), companyComplete=False, goalComplete=False,
                  remaining=['Customer receipts and payment overlap/investment adequacy', 'Pension/tax settlement net effects and other residual claims',
                             'Treasury/current outstanding shares paired with material subsequent capital changes'],
                  nextAction='Apply the same material-claim and dated-market comparison checks to the other priority companies; obtain actual scheduled cash/settlement evidence.')
    (RESULTS / 'p14-guc-capital-review.json').write_text(json.dumps(output,ensure_ascii=False,indent=2,default=str)+'\n')
    print(f'{len(checks)} source/date/claim/capital/market/fingerprint checks passed; issued-share reference only; current fair value remains unknown.')


if __name__ == '__main__':
    main()
