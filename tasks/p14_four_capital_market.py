"""Four priority capital/market references. No current fair-value claims."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / 'tasks/results'
WORK = Path('/tmp/ai-chain-p14-four-capital-market')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(name):
    return json.loads((R / name).read_text())


def close_row(text, day):
    rows = [line for line in text.splitlines() if line.startswith('| ' + day + ' |')]
    if len(rows) != 1:
        raise ValueError('need one actual historical row for the selected date')
    fields = [field.strip() for field in rows[0].strip('|').split('|')]
    price = D(fields[4].replace(',', ''))
    if price <= 0:
        raise ValueError('invalid closing price')
    return price, rows[0]


def capital_reference(price, shares, operation, after_reserve, capital_change):
    values = [None if v is None else D(str(v)) for v in [price, shares, operation, after_reserve, capital_change]]
    p, n, op, k, delta = values
    if p is not None and p <= 0:
        raise ValueError('positive price required')
    if n is not None and (n <= 0 or n != n.to_integral_value()):
        raise ValueError('positive integral share count required')
    reference = None if p is None or n is None else p * n / 1000000
    capital = None if k is None or delta is None else k + delta
    numerator = None if op is None or capital is None else op + capital
    gap = None if reference is None or numerator is None else reference - numerator
    return dict(reference=reference, afterReserve=capital, numerator=numerator, gap=gap,
                currentMarketCapitalization=None, currentFairValue=None, safetyMargin=None)


def jpx_close(document, page_number, code):
    page = document[page_number - 1]
    if '2026年10月16日' not in page.get_text():
        raise ValueError('wrong JPX trade date')
    words = page.get_text('words')
    row = next(word for word in words if word[4] == code)
    headings = sorted([word for word in words if word[4] == 'Close'], key=lambda w: w[0])
    if len(headings) != 2:
        raise ValueError('cannot distinguish morning and afternoon close')
    heading = headings[-1]
    candidates = [w for w in words if abs(w[1] - row[1]) < 2 and heading[0] - 15 < w[0] < heading[2] + 30]
    if len(candidates) != 1:
        raise ValueError('ambiguous closing-price column')
    return D(candidates[0][4].replace(',', ''))


def main():
    import fitz
    checks = []

    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    acceptance = read('p14-valuation-acceptance.json')
    for key, count in [('artifactFingerprints', 8), ('checkedInputAndCodeFingerprints', 19)]:
        check(key + ' count', len(acceptance[key]) == count)
        for path, digest in acceptance[key].items():
            check('unchanged ' + path, sha(ROOT / path) == digest)
    check('AGENTS unchanged', sha(ROOT / 'AGENTS.md') == '921a215fd89b9724ddcb3a126ddf04adf596bc46f2be387561bfb1dd169041d0')

    prior = read('p14-priority-closure-audit.json')
    models = {}
    filenames = dict(BESI='p14-besi-lease-liquidity.json', DISCO='p14-disco-liquidity.json',
                     CDNS='p14-cdns-liquidity.json', Lasertec='p14-lasertec-liquidity.json')
    for name, filename in filenames.items():
        check('published working model unchanged ' + name, sha(R / filename) == prior['priorityInputsObservedHashes'][filename])
        models[name] = read(filename)

    prices = {}; price_bindings = {}
    for name, filename, day, expected in [
        ('BESI','euronext-besi.txt','16/10/2026','155.55'),
        ('DISCO','yahoo-disco.txt','Oct 16, 2026','53850'),
        ('CDNS','yahoo-cdns.txt','Oct 16, 2026','319.51'),
        ('Lasertec','yahoo-lasertec.txt','Oct 16, 2026','41200')]:
        text = (WORK / filename).read_text()
        value, row = close_row(text, day)
        check('dated observed close ' + name, value == D(expected))
        prices[name] = value; price_bindings[name] = dict(file=filename, day=day, row=row)
    iex = (WORK / 'iex-besi.txt').read_text()
    check('BESI independent displayed close corroboration', '| vrijdag 16 oktober 2026 | 165,950 | 155,550 | 166,750 | 155,550 |' in iex)
    chart, _ = close_row((WORK / 'chartexchange-cdns.txt').read_text(), '2026-10-16')
    check('CDNS regular close corroboration, not overnight quote', chart == prices['CDNS'])
    doc = fitz.open(WORK / 'jpx-20261016.pdf')
    for name, page, code in [('DISCO',19,'6146'),('Lasertec',26,'6920')]:
        check('JPX afternoon close corroboration ' + name, jpx_close(doc,page,code) == prices[name])
    index = (WORK / 'jpx-daily.txt').read_text()
    check('official JPX PDF discovered from index', '202610/stq_20261016.pdf' in index)

    besi = read('p13-fiftieth-batch-besi.json')
    source = besi['sources']['buyback']
    check('archived buyback workbook fingerprint', sha(source['path']) == source['sha256'])
    check('current issuer page retains exact workbook link', source['url'] in (WORK / 'besi-buybacks-current.txt').read_text())
    transactions = [row for row in besi['buybackRows'] if '2026-07-01' <= row['date'] <= '2026-10-08']
    buyback_shares = sum(row['shares'] for row in transactions)
    amount_eur = sum(D(str(row['amount'])) for row in transactions).quantize(D('.001'))
    check('72 disclosed trading dates, not blank rows', len(transactions) == 72)
    check('post-June repurchase share sum', buyback_shares == 82298)
    check('reported transaction cost sum', amount_eur == D('17182153.054'))
    b_shares = D(besi['balance']['issuedShares']) - D(besi['balance']['treasuryJune']) - buyback_shares
    check('BESI shares paired with same repurchases', b_shares == 80739900)

    disco = read('p14-priority-conditional-dcf.json')['companies']['DISCO']
    q1 = disco['sources']['q126']
    check('DISCO share source fingerprint', sha(q1['textPath']) == q1['textSha256'])
    q1_text = Path(q1['textPath']).read_text()
    check('DISCO issued shares and treasury separately bound',
          re.search(r'As of June 30, 2026:\s+108,483,729\s+shares',q1_text) is not None and
          re.search(r'As of June 30, 2026:\s+16,004\s+shares',q1_text) is not None)
    d_shares = D('108483729') - D('16004')

    cdns = read('p14-cdns-lease-tax.json')['sources']['half']
    check('CDNS primary source fingerprint', sha(cdns['path']) == cdns['sha256'])
    half = Path(cdns['path']).read_text()
    check('CDNS period-end outstanding, not EPS average', 'approximately 275,393,000 shares' in half and 'On June' in half)
    debt_line = next(line for line in half.splitlines() if line.startswith('Mortgage-backed and asset-backed securities') and '80,392' in line)
    equity_line = next(line for line in half.splitlines() if line.startswith('Marketable equity securities') and '11,165' in line)
    check('CDNS debt security fair value bound', all(x in debt_line for x in ['80,392','375','(540)','80,227']))
    check('CDNS listed equity fair value bound', '11,165' in equity_line)
    check('CDNS debt amortized cost to fair value', D('80.392')+D('.375')-D('.540') == D('80.227'))
    security_gross = D('80.227') + D('11.165')
    check('CDNS separate gross marketable assets', security_gross == D('91.392'))
    l_shares = D(models['Lasertec']['capital']['datedOrdinaryShares'])
    check('Lasertec dated net shares retained', l_shares == D('89706615') and models['Lasertec']['capital']['shareDate'] == '2026-08-31')

    configs = [
        ('BESI','BESI-AS','EUR',b_shares,'June30 minus only reported July1-Oct8 repurchases',-amount_eur/1000000,['H','U_B']),
        ('DISCO','6146-T','JPY',d_shares,'2026-06-30 issued less treasury',D(0),['U_D']),
        ('CDNS','CDNS','USD',D('275393000'),'2026-06-30 period-end approximate outstanding',security_gross,['U_C']),
        ('Lasertec','6920-T','JPY',l_shares,'2026-08-31 outstanding; planned374 excluded',D(0),['A','U_L']),
    ]
    companies = {}
    for name,ticker,currency,shares,basis,delta,residuals in configs:
        capital = models[name]['conditionalCapital' if name=='BESI' else 'capital']
        key = 'knownBridgeAfterReserve' if name=='BESI' else 'afterReserve'
        result = capital_reference(prices[name], shares, capital['unchangedOperatingValue'], capital[key], delta)
        check('reference identity ' + name, result['reference'] == prices[name]*shares/1000000)
        check('capital and numerator identity ' + name, result['numerator'] == D(str(capital['unchangedOperatingValue'])) + result['afterReserve'])
        check('gap identity ' + name, result['gap']+result['numerator'] == result['reference'])
        companies[name] = dict(ticker=ticker,currency=currency,amountUnit='million local currency',price=prices[name],priceDate='2026-10-16',
                               referenceShares=shares,shareBasis=basis,capitalChange=delta,originalOperatingValue=capital['unchangedOperatingValue'],
                               **result,residuals=residuals,currentShares=None,currentCapital=None,normalisedCashVerified=False)
    check('BESI known capital after trade cost only', companies['BESI']['afterReserve'] == D('-42.305153054'))
    check('CDNS known capital after gross securities only', companies['CDNS']['afterReserve'] == D('-2636.165'))
    check('DISCO claims already included, no second deduction', companies['DISCO']['capitalChange']==0 and disco['bridge']['minorityBookProxy']==352 and disco['bridge']['optionRightsBookProxy']==1197)

    out = dict(date='2026-10-19',comparisonCloseDate='2026-10-16',scope='Four priority references; no new growth or cash-reserve assumptions',
               companies=companies,priceBindings=price_bindings,
               sourceFields=dict(besiWorkbook=source,besiRepurchaseShares=buyback_shares,besiTransactionEUR=amount_eur,discoQuarter=q1,cdnsHalf=cdns,
                                 cdnsDebtSecurityRow=debt_line,cdnsEquityRow=equity_line,cdnsGrossMarketableAssets=security_gross),
               Uidentities=dict(BESI='old U_other =17.182153054+U_B; H unchanged',CDNS='old U_other =U_C-91.392',DISCO='unchanged U_D',Lasertec='unchanged A and U_L'),
               limits=['All prices are the common Oct16 close, not Oct19 latest prices; share/capital dates differ and remain explicit.',
                       'BESI transaction consideration excludes unresolved fees/tax/settlement and other share changes; do not assume no repurchases afterOct8.',
                       'CDNS gross June securities are not free cash: realization tax/fees, operational need and later value/holdings changes remain in U_C.',
                       'CDNS cash equivalents527.370 and NQDC126.317 are not added again; private investments are not assigned book value as fair value.',
                       'No old Lasertec option re-deduction or planned374 delivery included; no second DISCO minority/options deduction.',
                       'Residuals are unknown, not zero; no verified current market cap, fair value, safety margin or cross-currency sum.'],
               completionAudit=dict(recentLimitedEvidence='delivered; future checkpoints tracked',nineCards='nine six-field cards retained',
                                    cashValuation='Five priority companies now have dated reference comparisons; full cash/capital closure still incomplete',
                                    sharedStatus='update and verify with publication'),
               checks=checks,checksPassed=len(checks),originalModelsUnchanged=8,originalInputCodeFingerprintsUnchanged=19,
               sourceWorkingModelHashes={filename:sha(R/filename) for filename in filenames.values()},companyComplete=False,goalComplete=False,
               nextAction='Review the remaining material cash/tax/settlement and residual-value evidence for five priorities; do not keep adding price grids or rechecking resolved balances.')
    (R/'p14-four-capital-market.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,default=str)+'\n')
    print(f'{len(checks)} source/close-date/share/capital/comparison/fingerprint checks passed; four scoped comparisons; complete valuation unproven.')


if __name__=='__main__':
    main()
