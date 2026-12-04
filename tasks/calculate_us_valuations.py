"""Reproduce authored owner-cash scenarios; never infer inputs from vendor P/E."""
import argparse
import json
from pathlib import Path
from us_equity_review import equity_dcf, required_growth


def calculate(data):
    rows=[]
    for company in data['companies']:
        price=company['price']; shares=company['shareBillions']; equity=price*shares
        if min(price,shares)<=0:raise ValueError('Missing positive capital basis')
        cases={}
        for label,inputs in company['scenarios'].items():
            result=equity_dcf(**inputs)
            cases[label]={**inputs,**result,'valuePerShare':result['equityValue']/shares,
                'marginToValue':1-equity/result['equityValue'],
                'valueWith20PercentBuffer':result['equityValue']/shares*.8}
        base=company['scenarios']['基准']
        rows.append({**company,'equityBillions':equity,'scenarios':cases,
            'requiredGrowth':required_growth(equity,base['cash'],base['discount'],base['terminal']),
            'ownerCashYield':base['cash']/equity})
    return {**data,'companies':rows}


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('output');args=ap.parse_args()
    result=calculate(json.loads(Path(args.input).read_text()))
    Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for c in result['companies']:
        s=c['scenarios'];print(c['ticker'],f"现价{c['price']:.2f}",'/'.join(f"{s[k]['valuePerShare']:.1f}" for k in s),f"余量{s['基准']['marginToValue']:.1%}",f"要求增长{c['requiredGrowth']:.1%}")
