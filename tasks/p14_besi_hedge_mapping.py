"""Pair BESI hedge disclosures with cash/valuation scope; unknowns stay unknown."""
from decimal import Decimal as D, InvalidOperation
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = Path('/tmp/ai-chain-p14-besi-hedge-mapping')


def amount(value):
    if value is None:
        return None
    if isinstance(value, bool):
        raise ValueError('Boolean is not a cash amount')
    try:
        result = D(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError('Invalid cash amount') from exc
    if not result.is_finite():
        raise ValueError('Cash amount must be finite')
    return result


def hedge_cash_residual(actual_cash_cost, embedded_cash_cost, *, measurement):
    """Same-period/currency/contract PRE-TAX costs; receipts may be negative.

    Neither a P&L expense, reserve movement nor dated fair value proves cash.
    embedded_cash_cost is what the chosen base already retains, not its budget.
    """
    if measurement != 'cash':
        raise ValueError('P&L, reserve and fair value are not actual cash inputs')
    actual, embedded = map(amount, (actual_cash_cost, embedded_cash_cost))
    if actual is None or embedded is None:
        return None
    return actual - embedded


def candidate_fcff(base, operating_cash_tax, new_rou, extra_wc,
                   actual_hedge_cash_cost, embedded_hedge_cash_cost, *, measurement):
    """Tax must match the adjusted operating scope; no automatic tax shield.

    Extra WC excludes the same incremental hedge settlement; lease debt method
    deducts new ROU investment, not lease principal a second time.
    """
    base, tax, rou, wc = map(amount, (base, operating_cash_tax, new_rou, extra_wc))
    residual = hedge_cash_residual(actual_hedge_cash_cost, embedded_hedge_cash_cost,
                                   measurement=measurement)
    if rou is not None and rou < 0:
        raise ValueError('New ROU investment cannot be negative')
    if any(x is None for x in (base, tax, rou, wc, residual)):
        return None
    return base - tax - rou - wc - residual


def paired_equity(operating_value, known_bridge, after_tax_hedge_pv, other_capital,
                  *, placement, other_capital_contains_same_hedge):
    """One matched AFTER-TAX incremental PV, at one valuation date, exactly once.

    Moving that SAME PV between operating value and capital is presentation only.
    A derivative market fair value is not by itself such an incremental cash PV.
    """
    if placement not in ('operating', 'capital'):
        raise ValueError('Choose one hedge placement')
    if other_capital_contains_same_hedge is not False:
        raise ValueError('Other capital must exclude the same hedge adjustment')
    value, bridge, hedge, other = map(amount,
        (operating_value, known_bridge, after_tax_hedge_pv, other_capital))
    if any(x is None for x in (value, bridge, hedge, other)):
        return None
    operating = value - hedge if placement == 'operating' else value
    capital = bridge - other - (hedge if placement == 'capital' else D(0))
    return dict(operatingValueAfterHedge=operating, capitalBridgeAfterHedge=capital,
                equityValue=operating + capital)


def main():
    from pypdf import PdfReader
    annual_path = SOURCE_DIR / 'annual.pdf'
    half_path = Path('/tmp/ai-chain-p14-besi-normalization/half.pdf')
    checks = []

    def check(label, condition):
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    fingerprints = {
        'annual': (annual_path, 'b022bfcac53ccb9f6554e8ddf3de353b49f39c5868f9ebf81708044d34398b28'),
        'half': (half_path, '78dc23e51c10a9223c7b56217025907841161fa3cb990ddba2a97383c69da735'),
    }
    for name, (path, expected) in fingerprints.items():
        check(name + ' official PDF fingerprint', hashlib.sha256(path.read_bytes()).hexdigest() == expected)
    annual, half = PdfReader(annual_path), PdfReader(half_path)
    compact = lambda value: re.sub(r'\s+', ' ', value)
    text = lambda doc, page: compact(doc.pages[page-1].extract_text())
    bindings = [
        ('financial hedge cost, not interest', text(annual, 233), 'Net cost of hedging (8,551) (6,858)'),
        ('net finance added back in annual cash flow', text(annual, 198), 'Financial expense, net 29 19,108 7,071'),
        ('annual other WC not a hedge-only line', text(annual, 198), 'Changes in other working capital 3,684 (7,399)'),
        ('annual operating cash total', text(annual, 198), 'Net cash provided by operating activities 178,141 201,083'),
        ('hedge recycling already in revenue', text(annual, 239), 'recycled from equity in revenue'),
        ('reserve opening', text(annual, 239), 'Balance at January 1 (2,838) 4,675'),
        ('reserve OCI movement', text(annual, 239), 'Amount recognized in equity (2,258) (7,153)'),
        ('reserve recycling amount', text(annual, 239), 'Amount recycled in Consolidated Statement of Operations 7,535 (338)'),
        ('ineffectiveness gain', text(annual, 239), 'gain of € 338 in 2025 and € 22 in 2024'),
        ('derivative assets and liabilities both retained', text(annual, 239), 'Fair value 779 727 581 9,825'),
        ('derivatives in other receivable/payable captions', text(annual, 240), 'other receivables and the other payables'),
        ('expected settlement is forward-looking', text(annual, 240), 'are expected to occur as follows'),
        ('expected gross proceeds', text(annual, 240), 'Proceeds 420,945 359,462'),
        ('expected gross payments', text(annual, 240), 'Payments (420,893) (368,706)'),
        ('June forward asset', text(half, 15), 'Forward foreign currency exchange contracts 793 793'),
        ('June forward liability', text(half, 15), 'Forward foreign currency exchange contracts 9,969 9,969'),
        ('half-year net finance added back', text(half, 12), 'Financial expense, net 11,517 8,653'),
        ('half-year other WC', text(half, 12), 'Changes in other working capital 21,038 (75)'),
        ('half-year operating cash totals', text(half, 12), 'Net cash provided by (used in) operating activities 140,739 70,433'),
    ]
    for label, source, phrase in bindings:
        check(label, phrase in source)
    jina = (SOURCE_DIR / 'half-jina.txt').read_text()
    check('fresh Jina official half-year body binds June balances',
          'URL Source: https://www.besi.com/' in jina and
          all(phrase in compact(jina) for phrase in [
              'Forward foreign currency exchange contracts 793 793',
              'Forward foreign currency exchange contracts 9,969 9,969']))
    archive = json.loads((ROOT / 'tasks/results/p13-fiftieth-batch-besi.json').read_text())
    check('June balances were already recorded in P13, not new balance facts',
          archive['balance']['fxAsset'] == 793 and archive['balance']['fxLiability'] == 9969)
    tax = json.loads((ROOT / 'tasks/results/p14-besi-tax-bridge.json').read_text())
    normal = json.loads((ROOT / 'tasks/results/p14-besi-normalization.json').read_text())
    check('reported-line cash base preserved', D(tax['unleveredPretaxAfterSbcBase']) == D('226.169'))
    reserve_close = sum(map(D, ['-2.838', '-2.258', '7.535', '-.338']))
    december_net = D('.779') - D('.727')
    june_net = D('.793') - D('9.969')
    check('reserve roll is not derivative fair value', reserve_close == D('2.101') and reserve_close != december_net)
    check('expected net settlement matches dated December value', D('420.945')-D('420.893') == december_net)
    check('June net derivative and change are balance measures', june_net == D('-9.176') and june_net-december_net == D('-9.228'))
    classified_ebit = D('173.056')-D('8.551')
    check('recycling not deducted again from EBIT', classified_ebit == D('164.505'))
    known_bridge = sum(map(D, ['349.094', '160', '-361.288', '-2.384', '-10.545']))
    check('financing-only bridge remains unchanged', known_bridge == D('134.877'))
    baseline = json.loads((ROOT / 'tasks/results/p14-valuation-acceptance.json').read_text())
    for group in ['artifactFingerprints', 'checkedInputAndCodeFingerprints']:
        for name, expected in baseline[group].items():
            check('unchanged: ' + name, hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == expected)

    out = dict(date='2026-10-19', unit='million EUR unless stated',
        scope='Hedge earnings/cash/capital mapping, no new quote or reporting period',
        sourcePages=dict(annual=[198, 233, 239, 240], half=[12, 15]),
        sourceFingerprints={k:v[1] for k,v in fingerprints.items()},
        sourceJinaSHA256=hashlib.sha256((SOURCE_DIR/'half-jina.txt').read_bytes()).hexdigest(),
        sourceChecks=checks, checksPassed=len(checks),
        annual=dict(revenueRecycling='7.535', financialHedgeCost='8.551',
                    reserveOpen='-2.838', reserveOCIChange='-2.258', reserveRecycling='7.535',
                    reserveIneffectivenessReclassification='-.338', reserveClose=reserve_close,
                    derivativeAsset='.779', derivativeLiability='.727', derivativeNet=december_net,
                    expectedFutureGrossReceipt='420.945', expectedFutureGrossPayment='420.893',
                    expectedFutureNet=december_net, reportedEBIT='173.056',
                    operatingReclassifiedProfit=classified_ebit),
        june=dict(derivativeAsset='.793', derivativeLiability='9.969', derivativeNet=june_net,
                  netBalanceChange=june_net-december_net, alreadyKnownInP13=True),
        cashFlowRows=dict(periodOrder=['FY2025', 'H12025', 'H12026'],
            netFinanceAddback=['19.108', '8.653', '11.517'],
            otherWorkingCapital=['3.684', '-.075', '21.038'],
            operatingCash=['178.141', '70.433', '140.739']),
        historical=dict(reportedLineCashBase='226.169',
            qualification='Net finance addback includes hedge cost; neither actual hedge cash nor its retained amount is separately identified.',
            actualHedgeSettlement=None, hedgeCashAlreadyRetainedInBase=None,
            incrementalPretaxHedgeCash=None, matchedOperatingCashTax=None,
            actualFCFF=candidate_fcff('226.169', None, None, None, None, None, measurement='cash'),
            formula='226.169 - T_op - L - W_ex_hedge - H_hist'),
        forward=dict(workingOperatingValue=normal['paired']['conditionalOperatingValue'],
            workingBaseHedgeBudget='9.750', knownFinancingBridge=known_bridge,
            policy='Operating treatment; match existing-contract incremental cash to the forecast budget; exclude the same adjustment from other capital U.',
            residualAfterTaxHedgePV=None, otherCapitalU=None,
            currentEquityValue=paired_equity(normal['paired']['conditionalOperatingValue'],
                known_bridge, None, None, placement='operating', other_capital_contains_same_hedge=False),
            formula='1714.858 + 134.877 - PV(H_forward_after_tax) - U_cap'),
        requiredNextInputs=['Actual net hedge settlement and its cash-flow classification/amount retained in the base',
                            'Same-contract/date/FX scope and matched operating cash tax',
                            'TTM new ROU, additional WC excluding duplicate hedges, and current other capital'],
        originalModelValuesChanged=False, companyComplete=False, goalComplete=False,
        limits=['Reserve recycling and net financial hedge expense are different disclosures; neither is cash.',
                'Gross expected currency exchanges are not extra operating expense or debt.',
                'June fair value movement is not H1 cash settlement; December maturity statement is not a June tenor disclosure.',
                'Market derivative FV is not automatically an after-tax WACC-discounted incremental operating cash PV.',
                'Historical pre-tax residual and forward after-tax residual have different scopes; never substitute one for the other.',
                'No automatic hedge tax shield; T_op and forward after-tax cash must use the same operating scope.',
                'Known cash bridge excludes derivatives; operating treatment does not erase the obligation.',
                'Unknown residuals and U do not default to zero; original model JSONs remain historical/conditional.'])
    encode = lambda x:str(x) if isinstance(x, D) else x
    (ROOT/'tasks/results/p14-besi-hedge-mapping.json').write_text(json.dumps(out, ensure_ascii=False, indent=2, default=encode)+'\n')
    print(len(checks), 'checks; reserve', reserve_close, 'June derivative net', june_net,
          '; actual FCFF and current equity remain null')


if __name__ == '__main__':
    main()
