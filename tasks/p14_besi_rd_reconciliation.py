"""BESI R&D presentation/cash invariance, with rounding and tax-basis differences."""
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path
import re

import fitz

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-19'
DOWNLOAD = Path('/tmp/ai-chain-p14-besi-rd')


def number(value):
    value = D(str(value))
    if not value.is_finite():
        raise ValueError('Nonfinite financial input')
    return value


def rd_bridge(ebit, da, other_capex, cash_development, wc_cash, book_capitalization,
              related_amortization, cash_tax=None, new_lease=None, extra_wc=None,
              source_residual=0):
    """Changing presentation does not create cash or an automatic tax deduction.

    The book-capitalization/cash-payment difference is a necessary reconciliation,
    not evidence of a disclosed actual accrual. Retain SBC inside reported EBIT.
    """
    raw = (ebit, da, other_capex, cash_development, wc_cash, book_capitalization,
           related_amortization, source_residual)
    if any(x is None for x in raw):
        return None
    e, dep, k, x, wc, c, a, residual = map(number, raw)
    if min(dep, k, x, c, a) < 0 or a > dep:
        raise ValueError('Unsupported expense/investment inputs')
    adjusted_ebit = e-c+a
    adjusted_da = dep-a
    capitalization_cash_difference = c-x
    original = e+dep-k-x+wc+residual
    adjusted = adjusted_ebit+adjusted_da-k+wc+capitalization_cash_difference+residual
    assert original == adjusted
    actual = None
    if all(v is not None for v in (cash_tax, new_lease, extra_wc)):
        t, lease, w = map(number, (cash_tax, new_lease, extra_wc))
        if lease < 0:
            raise ValueError('Negative new lease investment')
        actual = original-t-lease-w
    return dict(originalEbit=e, originalDA=dep, otherCashCapex=k,
                workingCapitalCash=wc, sourceResidual=residual, bookCapitalization=c,
                cashDevelopment=x, relatedAmortization=a,
                adjustedEbit=adjusted_ebit, adjustedDA=adjusted_da,
                capitalizationLessCash=capitalization_cash_difference,
                originalPretaxCash=original, adjustedPretaxCash=adjusted,
                erroneousCashIfDevelopmentDeductedAgain=adjusted-x,
                exactFCFF=actual)


def tax_basis_reconciliation(ebit, c, a, rate):
    """Restore the SAME assumed tax base; this is not an actual deferred-tax item."""
    e, cap, amort, t = map(number, (ebit, c, a, rate))
    if not D('0') <= t <= D('1'):
        raise ValueError('Invalid assumed tax rate')
    delta = cap-amort
    return dict(originalAssumedTax=e*t, adjustedEbit=e-delta,
                naiveTaxFromRestatedEbit=(e-delta)*t,
                requiredBasisAdjustment=delta*t,
                reconciledAssumedTax=(e-delta)*t+delta*t,
                actualOperatingTax=None)


def rounded_net_interval(capitalization, amortization, decimals=1):
    if len(capitalization) != len(amortization) or not capitalization:
        raise ValueError('Mismatched quarterly series')
    if not isinstance(decimals, int) or decimals < 0:
        raise ValueError('Invalid precision')
    center = sum(map(number, capitalization))-sum(map(number, amortization))
    error = len(capitalization)*D(10)**(-decimals)  # Two independently rounded fields per quarter.
    return dict(center=center, conservativeLower=center-error, conservativeUpper=center+error,
                roundingOnly=True, exactBookAdjustment=None,
                assumption='Each field independently rounded to nearest EUR0.1m when decimals=1; closed bounds are conservative')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    archive = json.loads((ROOT/'tasks/results/p13-fiftieth-batch-besi.json').read_text())
    tax = json.loads((ROOT/'tasks/results/p14-besi-tax-bridge.json').read_text())
    sources, checks = {}, []

    def check(label, condition):
        assert condition, label
        checks.append(label)

    for key in ['annual','half','q2']:
        item = dict(archive['sources'][key])
        check(key+' archived original hash', sha(item['path'])==item['sha256'])
        item.update(reviewDate=DATE, freshDownload=False)
        sources[key] = item
    check('Fresh Q2 official PDF matches archived binary', sha(DOWNLOAD/'q2.pdf')==sources['q2']['sha256'])
    sources['q2'].update(path=str(DOWNLOAD/'q2.pdf'), freshDownload=True,
                         currentAccess='Jina HTTP200 and direct official PDF HTTP200; web tool PDF open failed')
    doc = fitz.open(sources['q2']['path'])
    text = doc[7].get_text()
    rd = text.split('Research and development expenses:',1)[1].split('Financial expense',1)[0]
    labels = ['As reported','Capitalization of R&D charges','Amortization of intangibles**','R&D expenses as adjusted']
    values = {}
    for i, label in enumerate(labels):
        body = rd.split(label,1)[1]
        if i+1 < len(labels):
            body = body.split(labels[i+1],1)[0]
        tokens = re.findall(r'\(?-?\d+(?:\.\d+)?\)?%?', body)
        amounts = [number(t.replace('(','-').replace(')','')) for t in tokens if not t.endswith('%')]
        check(label+' six amount cells', len(amounts)==6)
        values[label] = amounts
    check('Q4 impairment included in amortization row', 'Q4-2025 includes € 0.3 million impairment loss' in text)
    quarters = ['2026Q2','2026Q1','2025Q4','2025Q3','2025Q2','2025Q1']
    rows=[]
    for i, quarter in enumerate(quarters):
        reported = values[labels[0]][i]
        cap = values[labels[1]][i]
        amort = -values[labels[2]][i]
        adjusted = values[labels[3]][i]
        check(quarter+' R&D bridge', reported+cap-amort==adjusted)
        rows.append(dict(quarter=quarter, reportedRD=reported, capitalization=cap,
                         amortizationIncludingImpairment=amort, adjustedRD=adjusted,
                         netCapitalizationAdjustment=cap-amort))
    last_four=rows[:4]
    interval=rounded_net_interval([x['capitalization'] for x in last_four],
                                 [x['amortizationIncludingImpairment'] for x in last_four])
    check('Rounded TTM net capitalization', interval['center']==D('.3'))
    check('Rounding interval retained', interval['conservativeLower']==D('-.1') and interval['conservativeUpper']==D('.7'))
    ebit=number(tax['ttm']['ebit'])
    da=number(tax['ttm']['da'])
    wc=number(tax['ttm']['wcCash'])
    other_capex=-number(tax['cashInputsTTMMillionEUR']['capex'])
    cash_dev=-number(tax['cashInputsTTMMillionEUR']['development'])
    cap=sum(x['capitalization'] for x in last_four)
    amort=sum(x['amortizationIncludingImpairment'] for x in last_four)
    cash=rd_bridge(ebit,da,other_capex,cash_dev,wc,cap,amort,
                   source_residual=number(tax['sourceLineResidual']))
    check('Original cash base preserved', cash['originalPretaxCash']==D('226.169'))
    check('R&D presentation does not create cash', cash['adjustedPretaxCash']==cash['originalPretaxCash'])
    check('No development double deduction', cash['originalPretaxCash']-cash['erroneousCashIfDevelopmentDeductedAgain']==D('23.750'))
    check('Actual missing tax/lease inputs not zero', cash['exactFCFF'] is None)
    tax_basis=tax_basis_reconciliation(ebit,cap,amort,D('.20'))
    check('Same tax base reconciles', tax_basis['originalAssumedTax']==tax_basis['reconciledAssumedTax'])
    check('Restatement does not prove cash tax saving', tax_basis['actualOperatingTax'] is None)
    annual=fitz.open(sources['annual']['path'])
    annual_rd=annual[50].get_text()
    check('Annual gross R&D context', '87.7' in annual_rd and '78.7' in annual_rd)
    annual_intro=annual[214].get_text()
    check('Audited development inputs', all(x in annual_intro for x in ['25,994','18,946','288']))
    result=dict(reviewDate=DATE, unit='million EUR', sources=sources, checks=checks,
        sourcePages={'quarterRDBridge':8,'annualRDNarrative':51,'annualIntangibles':215,
                     'annualCF':198,'halfCF':12},
        inputArtifacts={'taxBridge':'tasks/results/p14-besi-tax-bridge.json',
                        'taxBridgeSha256':sha(ROOT/'tasks/results/p14-besi-tax-bridge.json')},
        quarters=rows, ttmReportedRD=sum(x['reportedRD'] for x in last_four),
        ttmAdjustedRD=sum(x['adjustedRD'] for x in last_four), ttmBookCapitalizationRounded=cap,
        ttmRelatedAmortizationRounded=amort, ttmNetCapitalizationRoundingInterval=interval,
        ebitProxyAfterRDRestatement=dict(center=ebit-interval['center'],
            lower=ebit-interval['conservativeUpper'],upper=ebit-interval['conservativeLower'],
            actualNormalizedEBIT=None),
        cashPresentationReconciliation=cash, assumedTaxBasisReconciliation=tax_basis,
        meanings={'amortization':'Company supplemental R&D intangible-amortization line; includes Q4 impairment. Not asserted to be precise development-only amortization.',
                  'precision':'Quarter amounts rounded independently to EUR0.1m; interval is rounding arithmetic, not economic uncertainty or a valuation range.',
                  'cashDifference':'Rounded book capitalization minus exact published development cash; source rounding/accrual cause unverified, not an actual cash release.',
                  'tax':'Fixed-basis 20% illustration only; no actual operating tax or extra deduction inferred.',
                  'budget':'Restated earnings require matching amortization, reinvestment and capital-base definitions; do not rerun old RONIC paths by only changing EBIT.'},
        missingInputs={'actualOperatingCashTax':None,'ttmNewROUInvestment':None,
                       'normalWorkingCapital':None,'completeCurrentCapitalBridge':None,
                       'productCash':None},
        currentFairValue=None, companyComplete=False, coreComplete=False, goalComplete=False)
    (ROOT/'tasks/results/p14-besi-rd-reconciliation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,
        default=lambda v:str(v) if isinstance(v,D) else v)+'\n')
    print(f'{len(checks)} source/cash checks; six R&D quarters reconciled; cash base 226.169 unchanged; missing FCFF inputs retained')


if __name__=='__main__':
    main()
