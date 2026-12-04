"""Audit the frozen 2026-11-22 screen and reproduce its priced cash scenarios."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import statistics
from calculate_us_valuations import calculate
from us_equity_review import parse_history, parse_statistics

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'sources/archive/2026-11-22-us-review'


def read(name):
    return json.loads((ARCHIVE / name).read_text())


def audit():
    universe = read('universe.json')
    review = read('review-data.json')
    market = read('market-screen.json')
    models = read('valuation-calculations.json')
    rows = review['companies']
    tickers = [r['ticker'] for r in rows]
    assert len(tickers) == len(set(tickers)) == 152
    assert set(tickers) == {r['ticker'] for r in universe['companies']}
    assert models == calculate(read('valuation-inputs.json')), 'Valuation output cannot be reproduced'
    assert len(models['companies']) == 11
    hashes = 0
    manifest = read('manifest.json')
    for item in [*manifest['attempts'], *read('issuer-search-results.json'), *manifest.get('webVerification', []), manifest['priorSource']]:
        path = ROOT / item['path']
        assert path.is_relative_to(ROOT / 'sources'), path
        assert path.is_file(), path
        assert hashlib.sha256(path.read_bytes()).hexdigest() == item['sha256'], path
        hashes += 1
    market_by_ticker = {r['ticker']: r for r in market['companies']}
    for row in rows:
        assert all(row[k] for k in ['rationale', 'counterevidence', 'decision', 'evidenceStatus'])
        if row.get('sourceFile'):
            assert (ROOT / row['sourceFile']).is_file()
        source = market_by_ticker[row['ticker']]
        for key, parser in [('history', parse_history), ('statistics', parse_statistics)]:
            item = source.get(key)
            if item:
                assert parser((ROOT / item['source']['path']).read_text()) == item['data'], (row['ticker'], key)
        hist = source['history']['data'] if source.get('history') else {}
        stat = source['statistics']['data'] if source.get('statistics') else {}
        expected_price = hist.get('close') if hist.get('close') is not None else stat.get('regularClose')
        assert row['price'] == expected_price, row['ticker']
        assert row['priceReturn'] == hist.get('priceReturn')
        assert row['completeWindow'] == bool(hist.get('completeWindow'))
        if row['price'] is not None:
            assert row['priceDate'] == '2026-11-20' and row['price'] > 0
    summary = review['summary']
    assert summary['currentQuotes'] == sum(r['price'] is not None for r in rows) == 147
    assert summary['completeWindows'] == sum(r['completeWindow'] for r in rows) == 145
    assert summary['noQuote'] == [r['ticker'] for r in rows if r['price'] is None]
    assert summary['noWindow'] == [r['ticker'] for r in rows if not r['completeWindow']]
    assert summary['medianPriceReturn'] == statistics.median(r['priceReturn'] for r in rows if r['completeWindow'])
    assert summary['decisions'] == dict(Counter(r['decision'] for r in rows))
    coverage = review['constraintCoverage']
    assert len(coverage) == 84 and len({r['id'] for r in coverage}) == 84
    assert {r['id'] for r in coverage} == {r['id'] for r in read('register.json')}
    assert sum(bool(r['tickers']) for r in coverage) == 68
    for c in coverage:
        assert set(c['tickers']) == {r['ticker'] for r in rows if c['id'] in r['constraints']}
    by_ticker = {r['ticker']: r for r in rows}
    assert 'GM' not in by_ticker and by_ticker['ASX']['constraints'] == ['C12']
    assert 'C49' not in by_ticker['ABBNY']['constraints']
    assert 'C49' not in by_ticker['SBGSY']['constraints']
    for c in models['companies']:
        assert c['price'] == by_ticker[c['ticker']]['price']
        assert c['scenarios']['保守']['valuePerShare'] < c['scenarios']['基准']['valuePerShare'] < c['scenarios']['积极']['valuePerShare']
    return {'status': 'passed', 'sourceHashes': hashes, 'companies': 152,
            'currentQuotes': 147, 'completeWindows': 145, 'constraints': 84,
            'withUsVehicle': 68, 'reproducedScenarios': 11,
            'boundary': 'Arithmetic, frozen coverage and provenance audit; not an independent audit of issuer claims.'}


if __name__ == '__main__':
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
