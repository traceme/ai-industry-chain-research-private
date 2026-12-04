"""Audit P14's original scope and a dated CDNS capital-allocation plan.

This reads existing models; it never updates their inputs or values.
"""
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'tasks/results'
WORK = Path('/tmp/ai-chain-p14-priority-closure')
CFO_URL = 'https://www.sec.gov/Archives/edgar/data/813672/000081367226000089/cfocommentary07272026ex9902.htm'
RELEASE_URL = 'https://investor.cadence.com/news/news-details/2026/Cadence-Reports-Second-Quarter-2026-Financial-Results/default.aspx'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(name):
    return json.loads((RESULTS / name).read_text())


def cash_plan(annual_ocf, annual_ppe, buyback_share, half_ocf, half_ppe,
              half_buybacks):
    """Same fiscal year only; approximate plans are not actual cash or FCFF.

    None propagates through dependencies. An exceeded buyback reference never
    becomes a negative future cash payment (an invented cash receipt).
    """
    values = [annual_ocf, annual_ppe, buyback_share, half_ocf, half_ppe, half_buybacks]
    values = [None if v is None else D(str(v)) for v in values]
    ocf, ppe, share, h_ocf, h_ppe, h_buy = values
    if share is not None and not D(0) <= share <= D(1):
        raise ValueError('buyback share must lie between zero and one')

    def sub(a, b):
        return None if a is None or b is None else a - b

    annual_fcf = sub(ocf, ppe)
    annual_buybacks = None if annual_fcf is None or share is None else annual_fcf * share
    remaining_buybacks = sub(annual_buybacks, h_buy)
    remaining_ocf = sub(ocf, h_ocf)
    remaining_ppe = sub(ppe, h_ppe)
    remaining_fcf = sub(remaining_ocf, remaining_ppe)
    feasible = None if remaining_buybacks is None else remaining_buybacks >= 0
    remaining_after_buybacks = (
        sub(remaining_fcf, remaining_buybacks) if feasible else None
    )
    return dict(
        annualIssuerFcfReference=annual_fcf,
        annualBuybackReference=annual_buybacks,
        halfIssuerFcf=sub(h_ocf, h_ppe),
        remainingOcfReference=remaining_ocf,
        remainingPpeReference=remaining_ppe,
        remainingIssuerFcfReference=remaining_fcf,
        signedRemainingBuybackReference=remaining_buybacks,
        buybackReferenceNotAlreadyExceeded=feasible,
        remainingAfterBuybacksReference=remaining_after_buybacks,
        actualFutureIntangibleCash=None,
        actualFutureAcquisitions=None,
        actualFutureEmployeeRemittance=None,
        actualRemainingCash=None,
        normalizedFcff=None,
        currentFairValue=None,
        cashAndShareEffectsMustBePaired=True,
        plannedBuybacksDeductedFromOperatingDcf=False,
    )


def main():
    checks = []

    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    acceptance = read('p14-valuation-acceptance.json')
    for group, count in [('artifactFingerprints', 8), ('checkedInputAndCodeFingerprints', 19)]:
        check(group + ' count', len(acceptance[group]) == count)
        for path, digest in acceptance[group].items():
            check('unchanged ' + path, sha(ROOT / path) == digest)
    check('AGENTS unchanged', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')

    cfo = (WORK / 'cdns-q2-cfo.txt').read_text()
    release = (WORK / 'cdns-q2-release.txt').read_text()
    check('CFO source URL', CFO_URL in cfo)
    check('release source URL', RELEASE_URL in release)
    check('dated CFO commentary', 'July 27, 2026' in cfo and 'CFO COMMENTARY' in cfo)

    def guidance(label):
        row = next(line for line in cfo.splitlines() if line.startswith(label))
        tokens = re.findall(r'~\$([\d,]+)', row)
        check('positive guidance binding ' + label, bool(tokens))
        return D(tokens[-1].replace(',', ''))

    annual_ocf = guidance('Cash Flow from Operations ($ Millions)')
    annual_ppe = guidance('Capital Expenditures ($ Millions)')
    share = re.search(r'approximately (\d+)% of free cash flow to repurchase Cadence shares for the year', cfo)
    check('annual buyback policy bound', share is not None)
    buyback_share = D(share[1]) / 100
    check('Q3 repurchase plan distinct from execution', 'approximately $200 million to repurchase Cadence shares in Q3' in cfo)

    history = read('p14-cdns-capital-cash.json')
    half = history['raw']['halfyear']
    bindings = {}
    for key, label in [('ocf', 'Net cash provided by operating activities'),
                       ('ppe', 'Purchases of property, plant and equipment'),
                       ('repurchases', 'Payments for repurchases of common stock')]:
        row = next(line for line in release.splitlines() if line.startswith(label))
        tokens = re.findall(r'\(?\d[\d,]*\)?', row[len(label):])
        first = tokens[0]
        value = D(first.replace(',', '').replace('(', '-').replace(')', '')) / 1000
        check('fresh release matches H1 ' + key, value == D(half[key][0]))
        bindings[key] = dict(label=label, rawRow=row, firstValueMillion=value)
    plan = cash_plan(annual_ocf, annual_ppe, buyback_share, D(half['ocf'][0]),
                     -D(half['ppe'][0]), -D(half['repurchases'][0]))
    for key, expected in [('annualIssuerFcfReference', '1760'), ('annualBuybackReference', '880'),
                           ('halfIssuerFcf', '889.263'), ('remainingOcfReference', '1009.289'),
                           ('remainingPpeReference', '138.552'), ('remainingIssuerFcfReference', '870.737'),
                           ('signedRemainingBuybackReference', '479.994'),
                           ('remainingAfterBuybacksReference', '390.743')]:
        check('plan arithmetic ' + key, plan[key] == D(expected))
    check('cash allocation identity', plan['remainingAfterBuybacksReference'] ==
          plan['annualIssuerFcfReference'] - plan['annualBuybackReference'] -
          (plan['halfIssuerFcf'] + D(half['repurchases'][0])))
    check('employee remittance excluded from public repurchases', D(half['employeeTax'][0]) == D('-140.722'))

    checkpoints = (ROOT / 'reviews/2026-10-18-disclosure-checkpoints.md').read_text()
    calendar = checkpoints.split('## 官方日历', 1)[1].split('## BESI', 1)[0]
    for company in ['DISCO', 'BESI', 'Cadence', 'Aixtron', '创意电子', 'Lasertec']:
        row = next(line for line in calendar.splitlines() if line.startswith('| ' + company))
        check('dated official checkpoint retained ' + company,
              '10月' in row and 'https://' in row and len(row.split('|')) == 7)

    card_text = (ROOT / 'signals/_focus-cards.md').read_text()
    expected_fields = ['核心判断', '指标定义', '最后有效读数', '缺失证据', '下次来源', '什么情况推翻论点']
    cards = []
    for match in re.finditer(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', card_text, re.M | re.S):
        fields = re.findall(r'^- \*\*([^*]+)\*\*', match[2], re.M)
        check('six nonempty fields ' + match[1], fields == expected_fields and
              all(re.search(r'^- \*\*' + re.escape(f) + r'\*\*：\S', match[2], re.M) for f in fields))
        cards.append(match[1].split()[0])
    check('nine intended cards', set(cards) == {'C20', 'C02', 'C11', 'C68', 'C16', 'C17', 'C49', 'C52', 'C65'})

    classification = acceptance['classifications']
    check('22 classifications', len(classification) == 22)
    check('22 profiles', len(list((ROOT / 'companies').glob('*.md'))) == 22)
    # Recheck actual rows, not the acceptance summary alone.
    readiness = (ROOT / 'signals/_valuation-readiness.md').read_text()
    company_section = readiness.split('## 22家公司逐项清单', 1)[1].split('## 验收结论与继续工作', 1)[0]
    rows = [line for line in company_section.splitlines() if re.match(r'^\| \[[^]]+\]\(\.\./companies/', line)]
    check('22 current source rows', len(rows) == 22)
    row_tickers = {re.search(r'\]\(\.\./companies/([^)]+)\.md\)', line)[1] for line in rows}
    check('current rows match every classified profile', row_tickers == set(classification) ==
          {path.stem for path in (ROOT / 'companies').glob('*.md')})
    check('19 conditional labels', sum('| 条件估值：' in line for line in rows) == 19)
    check('three missing-fact labels', sum(line.split('|')[3].strip().startswith('缺少事实输入：') for line in rows) == 3)
    check('missing companies retain correct identities', {
        re.search(r'\]\(\.\./companies/([^)]+)\.md\)', line)[1]
        for line in rows if line.split('|')[3].strip().startswith('缺少事实输入：')
    } == {'600089-SS', 'WULF', 'APLD'})

    priority = []
    configs = [
        ('BESI-AS', 'p14-besi-lease-liquidity.json', 'budgetAllocation', 'conditionalCapital', 'requiredCashBudget', 'increaseInRequiredCash', 1),
        ('6146-T', 'p14-disco-liquidity.json', 'allocation', 'capital', 'newReserve', 'retainedCashIncrease', 1000),
        ('CDNS', 'p14-cdns-liquidity.json', 'allocation', 'capital', 'selectedReserve', 'retainedCashIncrease', 1),
        ('3443-TW', 'p14-guc-liquidity.json', 'allocation', 'capital', 'reserve', 'retainedCashIncrease', 1),
        ('6920-T', 'p14-lasertec-liquidity.json', 'allocation', 'capital', 'initialReserve', 'retainedOperatingCashIncrease', 1),
    ]
    priority_hashes = {}
    for ticker, filename, alloc_key, capital_key, reserve_key, increase_key, divisor in configs:
        d = read(filename); alloc = d[alloc_key]; capital = d[capital_key]
        priority_hashes[filename] = sha(RESULTS / filename)
        check('ten matched working years ' + ticker, len(alloc['years']) == 10)
        for row in alloc['years']:
            nopat = row.get('nopat')
            if ticker == 'CDNS':
                nopat = float(row['ebita']) - float(row['taxBudget']) - float(row['amortBudgetBridge'])
            check('working cash identity ' + ticker + ':' + str(row['year']),
                  math.isclose(float(nopat), float(row['totalNetInvestment']) + float(row['fcff']), rel_tol=1e-10, abs_tol=1e-7))
        first = alloc['years'][0]
        check('reserve growth within original investment ' + ticker,
              D(first[increase_key]) >= 0 and D(first[increase_key]) <= D(first['totalNetInvestment']))
        check('complete valuation remains unproven ' + ticker, d['companyComplete'] is False and d['currentFairValue'] is None)
        priority.append(dict(ticker=ticker, artifact=filename, reportDivisor=divisor,
                             initialReserve=D(capital[reserve_key]) / divisor,
                             firstYearCashRetention=D(first[increase_key]) / divisor,
                             firstYearFcff=D(str(first['fcff'])) / divisor,
                             normalTaxIsResearchChoice=True, actualCurrentFairValue=None))

    output = dict(date='2026-10-19', scope='Original four P14 requirements; five priority companies and all22 classifications',
                  source=dict(cfo=dict(url=CFO_URL, disclosureDate='2026-07-27', path=str(WORK / 'cdns-q2-cfo.txt'), sha256=sha(WORK / 'cdns-q2-cfo.txt')),
                              release=dict(url=RELEASE_URL, disclosureDate='2026-07-27', path=str(WORK / 'cdns-q2-release.txt'), sha256=sha(WORK / 'cdns-q2-release.txt')),
                              bindingScope='Same issuer; plans as disclosed July27, not confirmed unchanged/current or executed; no fresh calendar/price'),
                  cdnsPlanInputs=dict(annualOcf=annual_ocf, annualPpe=annual_ppe, buybackShare=buyback_share,
                                      halfOcf=half['ocf'][0], halfPpe=-D(half['ppe'][0]), halfPublicBuybacks=-D(half['repurchases'][0]),
                                      halfEmployeeRemittance=-D(half['employeeTax'][0]), Q3Plan=200, actualQ3Repurchases=None),
                  cdnsHalfBindings=bindings, cdnsPlan=plan, priorityCompanies=priority,
                  nineCards=dict(count=len(cards), fieldsPerCard=6, completeStructure=True, underlyingCoreEvidenceComplete=False),
                  classifications=dict(companies=22, conditional=19, missingFacts=3, scopeUnchanged=True),
                  completionAudit=[dict(requirement=1, state='completed for available disclosures; follow-up tracked', evidence='reviews/2026-10-18-disclosure-checkpoints.md; GUC business mix, BESI cash attribution, DISCO scope comparison and newly paired CDNS dated cash allocation guidance', remaining='Future actual disclosures remain dated follow-up tasks; not all are prerequisites for the requested limited evidence batch'),
                                   dict(requirement=2, state='complete as requested', evidence='signals/_focus-cards.md;9 cards x6 nonempty fields', underlyingCoreEvidenceComplete=False),
                                   dict(requirement=3, state='incomplete', evidence='five working cash/allocation identities;22 classified methods', remaining='Evidence-backed cash/growth budgets, residual claims/assets and a dated market-capital comparison'),
                                   dict(requirement=4, state='implemented; verify after publication', evidence='signals/_weekly-status.md shared by site;watchlist summary', remaining='This batch HTTP/search/layout checks')],
                  minimalRemaining=dict(
                      BESI='Operating hedge budget/settlement and tax applicability; itemized remaining capital assets/claims and dated market comparison',
                      DISCO='Half-year consolidated cash and project-payment scope; remaining claims and dated market comparison',
                      CDNS='Comparable organic/renewal and investment support; actual delivery against dated cash/repurchase plan, residual assets/claims and dated market comparison',
                      GUC='Customer receipts and contract/payment overlap affecting investment adequacy; residual assets/claims and dated market comparison',
                      Lasertec='Acceptance/receipts and award/tax matching; remaining claims and dated market comparison'),
                  nonMechanicalGates=['Exact live bank balances are not required: use latest disclosed balances, material known subsequent changes and explicit as-of dates.',
                                      'Cash interest receipts and legacy cash tax are not separate deductions from a forward EBIT-starting model. Its operating tax assumption still requires evidence.',
                                      'CDNS operating lease stock is risk tracking under the selected expense convention, not additional capital debt.',
                                      'Companies do not have to disclose normal earnings, future minimum cash or an exact future acquisition budget before conditional research can be done.',
                                      'Buybacks transfer cash and change shares; never deduct the same plan in operating DCF and capital again.'],
                  checks=checks, checksPassed=len(checks), originalModelsUnchanged=8, originalInputAndCodeFingerprintsUnchanged=19,
                  priorityArtifactHashes=priority_hashes, goalComplete=False, companyComplete=False,
                  nextAction='At scheduled actual results, match dated cash/repurchase plans and close the minimum evidence items; do not add reserve assumptions or repeat resolved balances.')
    (RESULTS / 'p14-priority-closure.json').write_text(json.dumps(output, ensure_ascii=False, indent=2, default=str) + '\n')
    print(f'{len(checks)} source/plan/cash/scope/fingerprint checks passed; all five working cash identities and22 classifications checked; complete valuation remains unproven.')


if __name__ == '__main__':
    main()
