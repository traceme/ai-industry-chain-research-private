"""Dated option exercise, treasury-share roll and per-share unit pairing.

The old option's August exercise is a fact. Contract consideration is not a
bank balance; all other capital/tax/operating inputs retain their own gaps.
"""
from decimal import Decimal as D
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess
import unicodedata

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def amount(value):
    if isinstance(value,bool) or not isinstance(value,(int,float,str,D)):
        raise ValueError('Explicit numeric input required')
    result=D(str(value))
    if not result.is_finite() or result<0:
        raise ValueError('Finite nonnegative input required')
    return result


def roll_shares(issued,treasury,old_option_shares,exercised,acquired):
    values=[issued,treasury,old_option_shares,exercised,acquired]
    if any(type(v) is not int or v<0 for v in values) or issued<=0:
        raise ValueError('Explicit nonnegative integer share counts required')
    end_treasury=treasury-exercised+acquired
    if not 0<=end_treasury<issued or treasury>=issued or exercised>old_option_shares or exercised>treasury:
        raise ValueError('Inconsistent treasury/option roll')
    return dict(issued=issued,treasuryBefore=treasury,treasuryAfter=end_treasury,
                ordinaryBefore=issued-treasury,ordinaryAfter=issued-end_treasury,
                remainingOldOptionShares=old_option_shares-exercised,
                ordinaryIncrease=exercised-acquired)


def event_bridge(cash,lease,dividend,exercise_due,repurchase_due,*,remaining_old_option_shares,
                 exercise_received,repurchase_paid,dividend_paid):
    if type(remaining_old_option_shares) is not int or remaining_old_option_shares!=0:
        raise ValueError('This post-exercise method requires the old grant to be fully exercised')
    if any(type(x) is not bool for x in [exercise_received,repurchase_paid,dividend_paid]):
        raise ValueError('Explicit illustrative payment classifications required')
    cash,lease,dividend,exercise_due,repurchase_due=map(amount,[cash,lease,dividend,exercise_due,repurchase_due])
    local_cash=cash+(exercise_due if exercise_received else 0)-(repurchase_due if repurchase_paid else 0)-(dividend if dividend_paid else 0)
    receivable=D(0) if exercise_received else exercise_due
    payable=(D(0) if repurchase_paid else repurchase_due)+(D(0) if dividend_paid else dividend)
    return dict(cash=local_cash,exerciseReceivable=receivable,distributionAndAcquisitionPayable=payable,
                partialBridge=local_cash+receivable-payable-lease)


def per_share_from_million(value,shares):
    if type(shares) is not int or shares<=0:
        raise ValueError('Positive actual ordinary share count required')
    if value is None:
        return None
    # Equity can be negative; unknown equity must remain None.
    if isinstance(value,bool):
        raise ValueError('Numeric equity required')
    equity=D(str(value))
    if not equity.is_finite():
        raise ValueError('Finite equity required')
    return equity*D(1000000)/shares


def compact(text):
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',text))


def main():
    checks=[];bindings={}
    def check(name,condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
    original=json.loads((ROOT/'tasks/results/p13-forty-ninth-batch-lasertec.json').read_text())['sources']['annual']
    pdf=Path(original['path']);check('annual original fingerprint',sha(pdf)==original['sha256'])
    pages=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode().split('\f')
    reader=Path('/tmp/ai-chain-p14-lasertec-equity-events/annual-jina.txt')
    fresh=compact(reader.read_text())
    check('fresh official annual body',original['url'] in reader.read_text() and reader.stat().st_size>100000)
    p23,p29,p82=map(compact,[pages[22],pages[28],pages[81]])
    def bind(name,page,pattern):
        body={23:p23,29:p29,82:p82}[page]
        match=re.search(pattern,body)
        check(name+' original row',match is not None)
        bindings[name]=dict(pdfPage=page,pattern=pattern,matchedText=match.group(0))
        return match
    bind('issued shares unchanged',23,r'普通株式94,286,40094,286,400')
    bind('95 warrants become zero',23,r'新株予約権の数\(個\)※95\[0\]')
    bind('76000 shares become zero',23,r'普通株式76,000\[0\]')
    bind('exercise price1 per ordinary share',23,r'払込金額\(円\)※1株当たり1')
    bind('all exercised August20',23,r'当新株予約権は、2026年8月20日に全て行使されました')
    bind('brackets August31 cutoff',23,r'2026年8月31日')
    bind('treasury exercise disposal',29,r'その他\(新株予約権の行使\)76,00021')
    bind('oddlot acquisition',29,r'当期間における取得自己株式512')
    bind('treasury count before after',29,r'保有自己株式数4,655,734−4,579,785')
    bind('post Aug31 exclusions',29,r'2026年9月1日から')
    bind('June option balance76000',82,r'未行使残76,000')
    bind('June price confirmation',82,r'権利行使価格\(円\)1')
    check('fresh full-exercise statement','2026年8月20日に全て行使されました' in fresh)
    check('fresh ordinary and treasury values',all(v in fresh for v in ['94,286,400','4,655,734','4,579,785','76,000']))
    roll=roll_shares(94286400,4655734,76000,76000,51)
    check('treasury arithmetic matches source',roll['treasuryAfter']==4579785)
    check('ordinary counts89630666 to89706615',roll['ordinaryBefore']==89630666 and roll['ordinaryAfter']==89706615)
    check('old grant explicitly zero',roll['remainingOldOptionShares']==0)
    check('net new ordinary75949',roll['ordinaryIncrease']==75949)
    exercise_due=D(76000)*D(1)/D(1000000)
    check('contract exercise consideration0.076 not21',exercise_due==D('.076') and exercise_due!=21)
    normalized_path=ROOT/'tasks/results/p14-lasertec-normalization.json'
    audit=json.loads((ROOT/'tasks/results/p14-lasertec-normalization-audit.json').read_text())
    check('prior working model preserved',sha(normalized_path)==audit['evidenceHashes'][normalized_path.name])
    working=json.loads(normalized_path.read_text())
    figures=working['capital']
    cases=[]
    for received,bought_paid,div_paid in itertools.product([False,True],repeat=3):
        case=event_bridge(working['balances']['cash']['FY2026'],147,17657,exercise_due,2,
                         remaining_old_option_shares=roll['remainingOldOptionShares'],exercise_received=received,
                         repurchase_paid=bought_paid,dividend_paid=div_paid)
        case.update(exerciseReceivedIllustration=received,repurchasePaidIllustration=bought_paid,dividendPaidIllustration=div_paid)
        cases.append(case)
    bridge=cases[0]['partialBridge']
    check('all payment classifications same partial bridge',all(x['partialBridge']==D('73697.076') for x in cases))
    check('old book bridge diff19.076 not value claim',bridge-D(str(figures['partialKnownBridgeAfterDistribution']))==D('19.076'))
    operating_value=D(str(working['result']['conditionalOperatingValue']))
    known_numerator=operating_value+bridge
    sensitivity=per_share_from_million(D(1000),roll['ordinaryAfter'])
    check('one billion JPY adjustment11.14745 per share',D('11.1474')<sensitivity<D('11.1475'))
    check('unknown equity remains unknown',per_share_from_million(None,roll['ordinaryAfter']) is None)
    source=dict(original,reviewDate='2026-10-19',freshJina=dict(path=str(reader),sha256=sha(reader)),pdfPages=[23,29,82])
    out=dict(date='2026-10-19',units=dict(capital='million JPY',shares='ordinary shares',exercisePrice='JPY per ordinary share'),
             source=source,bindings=bindings,checks=checks,checksPassed=len(checks),exerciseDate='2026-08-20',shareCutoff='2026-08-31',filingDate='2026-09-24',
             shareRoll=roll,exercisePriceJPY='1',contractExerciseConsideration=str(exercise_due),reportedTreasuryDisposalValue='21',
             reportedOddlotAcquisitionConsideration='2',reportedJuneOptionBookProxy='21',
             paymentClassifications=cases,paymentClassificationsAreAccountingIllustrations=True,
             partialCapitalBridge=str(bridge),oldPartialBookBridge=str(figures['partialKnownBridgeAfterDistribution']),
             bridgeDifference=str(bridge-D(str(figures['partialKnownBridgeAfterDistribution']))),
             operatingValueUnchanged=str(operating_value),knownEquityNumeratorIntercept=str(known_numerator),
             perShareExpression=f'({known_numerator} - U_other)*1000000/{roll["ordinaryAfter"]}',
             capitalAdjustmentPerSharePerBillionJPY=str(sensitivity),
             unknownOtherCapital=None,conditionalPerShareValue=None,actualCurrentCash=None,actualPaymentCash=None,actualCurrentShares=None,
             oldGrantFairValueStillInOtherU=False,otherAwardsResolved=False,originalWorkingModelSHA256=sha(normalized_path),
             originalWorkingModelValuesChanged=False,currentFairValue=None,companyComplete=False,goalComplete=False,
             limits=['Reported21 treasury disposal value is not contractual exercise cash0.076;no reconciliation to a new bank receipt is claimed.',
                     'Reported2 acquisition consideration and June capital lines are rounded to millionJPY;computed decimals do not create statement precision.',
                     'Dated August ordinary shares are not an October current count or annual EPS weighted-average shares.',
                     'The exercised old grant is removed from option claims and not added again to the already-expanded ordinary denominator.',
                     'Other employee/director awards,new grants,remaining distributions and post-balance flows remain in U as applicable.',
                     'Do not carry the previous option fair-value residual unchanged into the new ordinary-pool definition.',
                     'Eight payment classifications are accounting equivalences,not probabilities,growth models or bank evidence.'])
    encode=lambda x:str(x) if isinstance(x,D) else x
    (ROOT/'tasks/results/p14-lasertec-equity-events.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,default=encode)+'\n')
    (ROOT/'tasks/results/p14-lasertec-equity-events-source-check.json').write_text(json.dumps(dict(date='2026-10-19',passed=len(checks),checks=checks,source=source),ensure_ascii=False,indent=2)+'\n')
    print(len(checks),'source/share/capital checks;partial bridge',bridge,'ordinary shares',roll['ordinaryAfter'])
    print('known numerator',known_numerator,'JPY per share per billion other capital',sensitivity)


if __name__=='__main__':
    main()
