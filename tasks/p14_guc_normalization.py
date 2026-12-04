"""GUC working earnings and customer-funding budget; not a current fair value."""
from copy import deepcopy
from decimal import Decimal as D
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from p14_besi_normalization import pair_budget

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def add_funding_investment(path, shocks):
    """Additional working-capital investment beyond the existing total budget.

    No automatic later release or tax deduction; the original terminal budget
    remains. This is a conditional financing mismatch, not a revenue forecast.
    """
    if not isinstance(shocks, dict):
        raise ValueError('Year-specific funding investment required')
    rows = path['years']
    valid_years = {row['year'] for row in rows}
    for year, value in shocks.items():
        if type(year) is not int or year not in valid_years:
            raise ValueError('Unknown cash-flow year')
        if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value) or value < 0:
            raise ValueError('Finite nonnegative funding investment required')
    result = deepcopy(path)
    total_present_cost = 0
    for old, row in zip(rows, result['years']):
        extra = shocks.get(row['year'], 0)
        # Recover the actual discount factor, rather than hard-code a WACC.
        factor = row.get('discountFactor')
        if factor is None:
            raise ValueError('Explicit discount factors required')
        if not math.isfinite(factor) or factor <= 0:
            raise ValueError('Invalid discount factor')
        row['extraFundingInvestment'] = extra
        row['netReinvestment'] = old['netReinvestment'] + extra
        row['fcff'] = old['fcff'] - extra
        row['presentValue'] = old['presentValue'] - extra * factor
        total_present_cost += extra * factor
    result['fundingPresentCost'] = total_present_cost
    result['conditionalOperatingValue'] -= total_present_cost
    return result


def source_values(body, label, count, page, bindings, key):
    compact = re.sub(r'\s+', ' ', body)
    matches = list(re.finditer(label, compact))
    if len(matches) != 1:
        raise ValueError(f'Ambiguous source label: {key}')
    tail = compact[matches[0].end():]
    tokens = re.findall(r'\(\s*\d[\d,]*(?:\.\d+)?\s*\)|\d[\d,]*(?:\.\d+)?|(?<!\S)-(?!\S)', tail)[:count]
    if len(tokens) != count:
        raise ValueError(f'Missing source cells: {key}')
    values = [None if token == '-' else D(re.sub(r'\s+', '', token).replace(',', '').replace('(', '-').replace(')', '')) / 1000 for token in tokens]
    bindings[key] = dict(pdfPage=page, labelRegex=label, excerpt=compact[matches[0].start():matches[0].end()+220], tokens=tokens, unitDivisor=1000)
    return values


def main():
    archive = json.loads((ROOT/'tasks/results/p13-fifty-sixth-batch-guc.json').read_text())
    sources, pages, checks, bindings = {}, {}, [], {}
    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
    for key in ['fy25', 'q2']:
        item = dict(archive['sources'][key])
        check(key+' verified original PDF', sha(item['path']) == item['sha256'])
        text = subprocess.check_output(['pdftotext', '-layout', item['path'], '-']).decode()
        pages[key] = text.split('\f')
        sources[key] = item
    reader = Path('/tmp/ai-chain-p14-guc-normalization/half-jina.txt')
    old_reader = json.loads((ROOT/'tasks/results/p14-priority-source-recheck.json').read_text())['gucReader']
    check('fresh Jina matches verified half text', sha(reader) == old_reader['sha256'])
    sources['freshReader'] = dict(path=str(reader), url=old_reader['url'], sha256=sha(reader), accessDate='2026-10-19')
    def get(src, page, label, count, key, scope=None, end=None):
        body = pages[src][page-1]
        if scope:
            body = body.split(scope, 1)[1]
        if end:
            body = body.split(end, 1)[0]
        return source_values(body, label, count, page, bindings, src+':'+key)
    labels = dict(revenue=r'NET REVENUE \(Notes \d+ and \d+\)', cost=r'COST OF REVENUE \(Notes \d+ and \d+\)',
                  grossProfit='GROSS PROFIT', marketing=r'Sales and marketing \(Notes \d+ and \d+\)',
                  admin=r'General and administrative \(Notes \d+ and \d+\)',
                  rd=r'Research and development \(Notes \d+ and \d+\)', ebit='INCOME FROM OPERATIONS')
    income = {}
    for key, label in labels.items():
        annual = get('fy25', 8, label, 4, key)
        half = get('q2', 5, label, 8, key)
        check(key+' annual and half amount columns', all(v is not None for v in [annual[0], half[0], half[4], half[6]]))
        income[key] = dict(FY2025=str(annual[0]), Q22026=str(half[0]), H12026=str(half[4]), H12025=str(half[6]), TTM=str(annual[0]+half[4]-half[6]))
    value = lambda key, period='H12026': D(income[key][period])
    check('TTM full operating cost bridge', value('revenue','TTM')-value('cost','TTM')-sum(value(k,'TTM') for k in ['marketing','admin','rd']) == value('ebit','TTM'))
    credit_a = get('fy25',8,r'Expected credit impairment loss \(gain\) \(Note 7\)',4,'creditGain')
    credit_h = get('q2',5,r'Expected credit impairment gain \(Note 7\)',8,'creditGain')
    check('old credit gain already outside TTM', credit_a[0] == D('-146.023') and credit_h[4] is None and credit_h[6] == D('-146.023'))
    cash_labels = dict(ocf=r'Net cash generated from \(used in\) operating activities', cashGenerated=r'Cash generated from \(used in\) operations',
                       tax='Income tax paid', depreciation='Depreciation', amortization='Amortization',
                       capex='Property, plant and equipment', intangible='Intangible assets',
                       inventory='Inventories', purchasePrepay='Prepayment for purchases', contractFunding='Contract liabilities',
                       receivables=r'Accounts receivable, net \(including related parties\)', otherCurrent='Other current assets',
                       payables=r'Accounts payable \(including related parties\)', bonus=r'Accrued employees’ compensation and remuneration to directors',
                       accrued='Accrued expenses and other current liabilities', pension='Net defined benefit liabilities',
                       depositPaid='Refundable deposits paid', depositRefunded='Refundable deposits refunded')
    cash = {key: get('q2',7,re.escape(label) if key not in ['ocf','cashGenerated','receivables','payables'] else label,2,key,
                     scope='Acquisitions of:' if key in ['capex','intangible'] else None,
                     end='Proceeds from disposal of:' if key in ['capex','intangible'] else None)
            for key,label in cash_labels.items()}
    check('cash tax reconciliation', cash['cashGenerated'][0]+cash['tax'][0] == cash['ocf'][0])
    wc_keys = ['inventory','purchasePrepay','contractFunding','receivables','otherCurrent','payables','bonus','accrued','pension']
    wc = sum(cash[key][0] for key in wc_keys)
    inventory_prepay = cash['inventory'][0]+cash['purchasePrepay'][0]
    inventory_after_customer = inventory_prepay+cash['contractFunding'][0]
    check('nine working capital rows support1466.784', wc == D('1466.784'))
    check('inventory and procurement consume6212.475', inventory_prepay == D('-6212.475'))
    check('customer funding does not fully cover those uses', inventory_after_customer == D('-336.640'))
    check('reported OCF5223.546', cash['ocf'][0] == D('5223.546'))
    check('supplier financing1993.199', cash['payables'][0] == D('1993.199'))
    rou = get('q2',14,'Additions',4,'newROU',scope='12. LEASE ARRANGEMENTS')[3]
    rou_dep = get('q2',14,'Depreciation',4,'rouDep',scope='12. LEASE ARRANGEMENTS')[3]
    check('ROU addition50.310 and depreciation47.986', rou == D('50.310') and rou_dep == D('47.986'))
    check('all depreciation includes ROU', cash['depreciation'][0]-rou_dep == D('132.340'))
    net_fixed = -cash['capex'][0]-cash['intangible'][0]+rou-cash['depreciation'][0]-cash['amortization'][0]
    check('net fixed/intangible/ROU investment795.117', net_fixed == D('795.117'))
    net_investment_after_wc = net_fixed-wc
    check('historical funding distorts net investment', net_investment_after_wc == D('-671.667'))
    lease_adjusted = cash['ocf'][0]+cash['capex'][0]+cash['intangible'][0]-rou
    check('historical cash after cash capex and newROU4023.346', lease_adjusted == D('4023.346'))
    deposit_net = -cash['depositPaid'][0]-cash['depositRefunded'][0]
    check('deposit net74.432 remains separate', deposit_net == D('74.432'))
    zero_contract_support = cash['ocf'][0]-cash['contractFunding'][0]
    check('static zero contract support OCF minus652.289', zero_contract_support == D('-652.289'))
    quarter_expenses = sum(value(k,'Q22026') for k in ['marketing','admin','rd'])
    check('latest quarterly expenses1317.671', quarter_expenses == D('1317.671'))
    revenue, margin = D('60000'), D('.22')
    working_ebit = revenue*margin-quarter_expenses*4
    check('working EBIT7929.316', working_ebit == D('7929.316'))
    original_path = ROOT/'tasks/results/p14-priority-conditional-dcf.json'
    original = json.loads(original_path.read_text())['companies']['GUC']
    check('TTM source agrees original model', abs(D(str(original['baseEBIT']))-value('ebit','TTM'))<D('.000000001'))
    base_case = next(c for c in original['cases'] if c['name']=='B 持续增长')
    result = pair_budget(base_case, float(working_ebit)/original['baseEBIT'], float(revenue/value('revenue','TTM')))
    for row in result['years']:
        row['discountFactor'] = 1/(1+base_case['assumptions']['wacc'])**row['year']
    funding_stress = cash['contractFunding'][0]*D('.20')
    stressed = add_funding_investment(result, {1:float(funding_stress)})
    check('cash identity and extra funding', all(math.isclose(y['fcff']+y['netReinvestment'], y['nopat'], abs_tol=1e-8) for y in stressed['years']))
    check('funding cost enters once at first year', math.isclose(result['conditionalOperatingValue']-stressed['conditionalOperatingValue'], float(funding_stress)/1.1, abs_tol=1e-8))
    check('terminal budget not erased by stress', result['terminalNetReinvestment'] == stressed['terminalNetReinvestment'])
    check('unknown fair value retained', result['currentFairValue'] is None and stressed['currentFairValue'] is None)
    artifact = dict(date='2026-10-19',unit='million TWD',sources=sources,bindings=bindings,checks=checks,checksPassed=len(checks),income=income,
        halfCash={key:[str(v) if v is not None else None for v in vals] for key,vals in cash.items()},
        funding=dict(workingCapitalCashSupport=str(wc),inventoryAndProcurementUse=str(-inventory_prepay),contractNetSupport=str(cash['contractFunding'][0]),
                     inventoryAfterContract=str(inventory_after_customer),netFixedIncludingROU=str(net_fixed),newROU=str(rou),ROUDepreciation=str(rou_dep),
                     netInvestmentAfterWorkingCapital=str(net_investment_after_wc),cashAfterCapexAndNewROU=str(lease_adjusted),depositNet=str(deposit_net),
                     staticZeroContractSupportOCF=str(zero_contract_support),actualGrossCustomerCashReceived=None),
        chosenWorkingBase=dict(revenue=str(revenue),grossMargin=str(margin),quarterExpenses=str(quarter_expenses),annualizedQuarterExpenses=str(quarter_expenses*4),workingEBIT=str(working_ebit)),
        originalCase=base_case['name'],originalAssumptions=base_case['assumptions'],revenueScale=float(revenue/value('revenue','TTM')),result=result,
        fundingStress=dict(assumedFraction='.20',reference='H12026 net contract-liability cash support;not gross customer receipts',year=1,extraInvestment=str(funding_stress),result=stressed,
                           policy='Additional capital beyond the original total budget;no automatic release;not a Q3 cash forecast or probability.'),
        capital=dict(originalKnownBridge=original['bridge']['knownNetAssetBridge'],balanceDate='2026-06-30',necessaryCash=None,remainingU=None,currentFairValue=None),
        originalModelSHA256=sha(original_path),originalModelsChanged=False,workingBaseSelected=True,actualNormalizedEarningsVerified=False,
        actualOperatingCashTax=None,actualQ3Cash=None,productMargins=None,companyComplete=False,goalComplete=False,
        limits=['Current quarterly expenses include employee compensation;no blanket recurring expense addback.',
                'NRE & Others monthly data are not independently disclosed product margins or Q3 cash.',
                'Debt method retains ROU depreciation and includes new ROU;lease financing principal/interest not charged again.',
                'Original total investment budget covers fixed,intangible,ROU,working capital and deposit needs;do not automatically add the same historical uses again.',
                'Cash tax20% and original growth20% are scenarios;June cash bridge remains subject to actual required cash and later claims.',
                'Remaining USD25m packaging deposit,license payments and construction require timing and overlap checks;not automatic debt or a second total-budget charge.'])
    (ROOT/'tasks/results/p14-guc-normalization.json').write_text(json.dumps(artifact,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'tasks/results/p14-guc-normalization-source-check.json').write_text(json.dumps(dict(date='2026-10-19',passed=len(checks),checks=checks,sources=sources),ensure_ascii=False,indent=2)+'\n')
    print(len(checks),'source/funding checks passed')
    for title,case in [('paired',result),('funding stress',stressed)]:
        print(title,'first investment/FCFF/value',*[round(v,3) for v in [case['years'][0]['netReinvestment'],case['years'][0]['fcff'],case['conditionalOperatingValue']]])


if __name__ == '__main__':
    main()
