"""Recompute archived conditional scenarios. Never promotes a cash proxy to FCFF."""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = [
    ('BESI-AS', 'p13-fiftieth-batch-besi.json', 'cap', 'million EUR'),
    ('6146-T', 'p13-fifty-fifth-batch-disco.json', 'scenarios', 'billion JPY'),
    ('3443-TW', 'p13-fifty-sixth-batch-guc.json', 'scenarios', 'million TWD'),
    ('6920-T', 'p13-forty-ninth-batch-lasertec.json', 'cap', 'million JPY'),
    ('CDNS', 'p13-forty-fourth-batch-cdns.json', 'cap', 'billion USD'),
]


def implied_years(ev, cash, growth, discount, terminal):
    if any(value is None for value in [ev, cash, growth, discount, terminal]):
        return None, 'missing_input'
    if not all(math.isfinite(value) for value in [ev, cash, growth, discount, terminal]):
        raise ValueError('Non-finite valuation input')
    if ev <= 0 or discount <= terminal or min(growth, discount, terminal) <= -1:
        raise ValueError('Unsupported valuation domain')
    if cash <= 0:
        return None, 'nonpositive_cash_cannot_support_positive_ev'
    q = (1 + growth) / (1 + discount)
    b = (1 + terminal) / (discount - terminal)
    k = ev / cash
    if math.isclose(q, 1, rel_tol=0, abs_tol=1e-12):
        years = k - b
    else:
        a = q / (q - 1)
        denominator = a + b
        if denominator == 0 or (k + a) / denominator <= 0:
            return None, 'no_finite_solution'
        years = math.log((k + a) / denominator) / math.log(q)
    return (years, 'conditional') if years >= 0 else (None, 'no_nonnegative_solution')


def present_value(cash, growth, discount, terminal, years):
    q = (1 + growth) / (1 + discount)
    high = years if math.isclose(q, 1, rel_tol=0, abs_tol=1e-12) else q * (q ** years - 1) / (q - 1)
    return cash * (high + (1 + terminal) / (discount - terminal) * q ** years)


def main():
    # Domain checks exercise missing data, loss-making cash and the equal-growth limit.
    assert implied_years(100, None, .2, .1, .03)[1] == 'missing_input'
    assert implied_years(100, -1, .2, .1, .03)[0] is None
    assert implied_years(100, 0, .2, .1, .03)[0] is None
    ev = present_value(10, .1, .1, .03, 5)
    assert abs(implied_years(ev, 10, .1, .1, .03)[0] - 5) < 1e-10
    try:
        implied_years(100, 1, .2, .03, .03)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid terminal assumption accepted')
    rows = []
    for ticker, filename, key, unit in SPECS:
        path = ROOT / 'tasks/results' / filename
        data = json.loads(path.read_text())
        for row in data[key]:
            ev = row.get('EVMillion', row.get('EV'))
            cash = row.get('F0Million', row.get('F0', row.get('F')))
            if cash is None and 'R' in row and 'f' in row:
                cash = row['R'] * row['f']
            years, status = implied_years(ev, cash, row['g'], row['r'], row['h'])
            assert years is not None, (ticker, row)
            residual = present_value(cash, row['g'], row['r'], row['h'], years) - ev
            assert abs(residual) / ev < 1e-10
            assert abs(years - row['N']) < 1e-7
            rows.append(dict(ticker=ticker, scenario=row.get('scenario', row.get('name', row.get('version'))),
                             unit=unit, EV=ev, cashProxy=cash, g=row['g'], r=row['r'], h=row['h'],
                             N=years, residual=residual, status=status, source=filename,
                             sourceSha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                             actualFCFFVerified=False, currentValuationVerified=False))
    out = dict(reviewDate='2026-10-18', inputDates='Archived 2026-10-08/14/15 quotes and original financial periods; no new quote',
               meaning='Arithmetic reproducibility only; unadjusted cash proxies are not validated FCFF. Not current fair values.',
               count=len(rows), rows=rows)
    (ROOT / 'tasks/results/p14-valuation-reproduction.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(rows)} archived scenarios independently recomputed; no promotion to complete valuation')


if __name__ == '__main__':
    main()
