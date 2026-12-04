"""Dated US bottleneck screen. Aggregator data supports screening, not valuation approval."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import math


def equity_dcf(cash: float, growth: float, discount: float, terminal: float, years=10):
    """After-interest owner cash, USD billions. No EV/debt or excess-cash adjustment."""
    if (not all(math.isfinite(v) for v in [cash, growth, discount, terminal])
            or cash <= 0 or growth <= -1 or discount <= terminal or discount <= 0
            or terminal <= -1 or not isinstance(years, int) or not 1 <= years <= 50):
        raise ValueError('Invalid cash-flow scenario')
    explicit = sum(cash * ((1 + growth)/(1 + discount))**t for t in range(1, years+1))
    residual = cash * ((1 + growth)/(1 + discount))**years * (1 + terminal)/(discount-terminal)
    return {'equityValue': explicit+residual, 'explicitValue': explicit,
            'terminalValue': residual, 'terminalShare': residual/(explicit+residual)}


def required_growth(equity: float, cash: float, discount: float, terminal: float):
    lo, hi = -.5, 1.0
    if not equity_dcf(cash,lo,discount,terminal)['equityValue'] <= equity <= equity_dcf(cash,hi,discount,terminal)['equityValue']:
        return None
    for _ in range(80):
        mid = (lo+hi)/2
        if equity_dcf(cash,mid,discount,terminal)['equityValue'] < equity: lo=mid
        else: hi=mid
    return (lo+hi)/2


def number(raw: str):
    value = raw.strip().replace(',', '').replace('%', '').replace('−', '-')
    if value in {'', '--', '-', 'N/A', 'NaN'}:
        return None
    match = re.fullmatch(r'(-?\d+(?:\.\d+)?)([KMBT]?)', value)
    return float(match[1]) * {'': 1, 'K': 1e3, 'M': 1e6, 'B': 1e9, 'T': 1e12}[match[2]] if match else None


def parse_history(text: str, start='2026-09-22', end='2026-11-20'):
    rows = {}
    for line in text.splitlines():
        cells = [x.strip() for x in line.strip().strip('|').split('|')]
        if not line.startswith('|') or len(cells) != 7:
            continue
        try:
            day = datetime.strptime(cells[0], '%b %d, %Y').date().isoformat()
        except ValueError:
            continue
        values = [number(x) for x in cells[1:]]
        if values[3] is None or values[3] <= 0:
            continue
        row = dict(zip(['open', 'high', 'low', 'close', 'adjustedClose', 'volume'], values))
        # Duplicate contradictory rows must not silently choose a price.
        if day in rows and rows[day] != row:
            raise ValueError(f'Conflicting history rows: {day}')
        rows[day] = row
    first, last = rows.get(start), rows.get(end)
    window = [(date, row) for date, row in sorted(rows.items()) if start <= date <= end]
    peak = max(window, key=lambda x: x[1]['close']) if window else None
    recent = window[-20:]
    dollar_volumes = [r['close'] * r['volume'] for _, r in recent if r['volume'] is not None]
    return {
        'startDate': start, 'endDate': end, 'startClose': first['close'] if first else None,
        'close': last['close'] if last else None,
        'priceReturn': last['close'] / first['close'] - 1 if first and last else None,
        'adjustedReturn': last['adjustedClose'] / first['adjustedClose'] - 1 if first and last and first['adjustedClose'] and last['adjustedClose'] else None,
        'windowPeakClose': peak[1]['close'] if peak else None, 'windowPeakDate': peak[0] if peak else None,
        'drawdownFromWindowPeak': last['close'] / peak[1]['close'] - 1 if last and peak else None,
        'windowObservations': len(window),
        'latestAvailableDate': max((d for d in rows if d <= end), default=None),
        'dollarVolumeMean': sum(dollar_volumes)/len(dollar_volumes) if dollar_volumes else None,
        'volumeObservationCount': len(dollar_volumes),
        'completeWindow': bool(first and last),
        'rows': {d: r for d, r in window},
    }


TABLE_FIELDS = {
    'Market Cap': 'marketCap', 'Enterprise Value': 'enterpriseValue', 'Trailing P/E': 'trailingPE',
    'Forward P/E': 'forwardPE', 'Price/Sales': 'priceSales', 'Price/Book': 'priceBook',
    'Enterprise Value/Revenue': 'evRevenue', 'Enterprise Value/EBITDA': 'evEbitda',
}
LINE_FIELDS = {
    'Revenue (ttm)': 'revenueTTM', 'Operating Cash Flow (ttm)': 'operatingCashTTM',
    'Levered Free Cash Flow (ttm)': 'vendorLeveredFcfTTM', 'Total Cash (mrq)': 'cashMRQ',
    'Total Debt (mrq)': 'debtMRQ', 'Diluted EPS (ttm)': 'epsTTM',
    'Profit Margin': 'profitMarginPct', 'Operating Margin (ttm)': 'operatingMarginPct',
    'Return on Assets (ttm)': 'roaPct', 'Return on Equity (ttm)': 'roePct',
    'Quarterly Revenue Growth (yoy)': 'revenueGrowthYoYPct',
    'Quarterly Earnings Growth (yoy)': 'earningsGrowthYoYPct',
    'Net Income Avi to Common (ttm)': 'netIncomeTTM', 'Current Ratio (mrq)': 'currentRatio',
}


def parse_statistics(text: str):
    result = {k: None for k in [*TABLE_FIELDS.values(), *LINE_FIELDS.values()]}
    raw = {}
    for line in text.splitlines():
        if line.startswith('|'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) >= 2 and cells[0] in TABLE_FIELDS:
                key = TABLE_FIELDS[cells[0]]
                result[key] = number(cells[1]); raw[key] = line
        else:
            for label, key in LINE_FIELDS.items():
                if line.startswith(label):
                    result[key] = number(line[len(label):]); raw[key] = line
    mrq = re.search(r'Most Recent Quarter \(mrq\)\s*(\d{1,2}/\d{1,2}/\d{4})', text)
    result['mostRecentQuarter'] = datetime.strptime(mrq[1], '%m/%d/%Y').date().isoformat() if mrq else None
    close = re.search(r'At close:\s*([^\n]+)', text)
    result['quoteTimestampText'] = close[1] if close else None
    # Keep regular-session quote separate from historical return coverage.
    # Yahoo omits the year in this dated snapshot; never use after-hours prices.
    quote = re.search(r'^# [^\n]+\n+([\d,]+\.\d+)[^\n]*\n+At close: November 20 at', text, re.M)
    result['regularClose'] = number(quote[1]) if quote and re.search(r'^(?:NYSE|Nasdaq|OTC)[^\n]*•USD$', text, re.M) else None
    result['regularCloseDate'] = '2026-11-20' if result['regularClose'] is not None else None
    title = re.search(r'^Title:\s*(.+)', text, re.M)
    result['pageTitle'] = title[1] if title else None
    result['validStatistics'] = result['marketCap'] is not None and mrq is not None
    result['sourceLines'] = raw
    result['boundary'] = '聚合商筛查数据；杠杆FCF不是正常化FCFF，财务币种、ADR与资本口径须原件配对。'
    return result


def build_screen(universe: dict, manifests: list[list[dict]]):
    # Later successful content supersedes earlier attempts; failures never erase evidence.
    selected = {}
    for manifest in manifests:
        for item in manifest:
            ident = re.sub(r'-retry\d+$', '', item['id'])
            if not (ident.endswith('-history') or ident.endswith('-statistics')):
                continue
            text = Path(item['path']).read_text()
            if item['status'] != '200':
                continue
            parser = parse_history if ident.endswith('-history') else parse_statistics
            parsed = parser(text)
            valid = parsed['windowObservations'] > 0 if ident.endswith('-history') else parsed['validStatistics']
            if valid:
                selected[ident] = {'data': parsed, 'source': item}
    result = []
    for company in universe['companies']:
        key = company['ticker'].lower()
        result.append({**company, 'history': selected.get(key+'-history'), 'statistics': selected.get(key+'-statistics'), 'reviewStatus': '待经营与估值复核'})
    return {'asOf': universe['priceDate'], 'windowStart': universe['returnStart'], 'companies': result,
            'coverage': {'universe': len(result), 'histories': sum(x['history'] is not None for x in result),
                         'completeWindows': sum(bool(x['history'] and x['history']['data']['completeWindow']) for x in result),
                         'statistics': sum(x['statistics'] is not None for x in result)},
            'benchmarks': {t: selected.get(t.lower()+'-history') for t in ['SPY','QQQ','SOXX']}}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('universe'); ap.add_argument('output'); ap.add_argument('manifests', nargs='+'); args=ap.parse_args()
    result=build_screen(json.loads(Path(args.universe).read_text()), [json.loads(Path(p).read_text()) for p in args.manifests])
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result['coverage']))
