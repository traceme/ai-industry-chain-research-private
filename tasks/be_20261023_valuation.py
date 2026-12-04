"""Frozen BE research arithmetic; USD millions except shares and per-share data.

Run from any directory. Inputs are sourced in the accompanying evidence JSON.
These are conditional expectations tests, not a normalized cash-flow valuation.
"""
import json
from pathlib import Path


def calculate():
    price = 217.77  # 2026-10-22 regular-session close, before Q3 release.
    shares = 295.537217  # Actual outstanding at 2026-09-30, not diluted average.
    diluted = 324.289  # Q3 weighted average; scenario seed only.
    equity = price * shares
    debt = 2473.499 + 2.950
    financing = 42.783 + 142.212
    cash = 2486.702  # Excludes restricted cash.
    nci = 30.233
    ev_proxy = equity + debt + financing + nci - cash
    quarters = [
        dict(period='2026Q1', ocf=73.610, capex=26.182, deposits=89.539),
        dict(period='2026Q2', ocf=226.432, capex=51.641, deposits=211.693),
        dict(period='2026Q3', ocf=-27.147, capex=153.487, deposits=309.333),
    ]
    for row in quarters:
        row['ocf_less_capex'] = row['ocf'] - row['capex']
        row['ex_deposit_sensitivity_not_normalized_fcf'] = row['ocf_less_capex'] - row['deposits']
    ytd = {k: sum(q[k] for q in quarters) for k in quarters[0] if k != 'period'}
    reverse = []
    for terminal_pe in (25, 35, 45):
        eps = price * 1.10**5 / terminal_pe
        future_shares = diluted * 1.02**5
        ni = eps * future_shares
        reverse.append(dict(terminal_pe=terminal_pe, required_year5_eps=eps,
                            growth_vs_2026_adjusted_eps_midpoint=(eps / 3.25)**0.2 - 1,
                            illustrative_year5_diluted_shares=future_shares,
                            required_year5_net_income=ni,
                            revenue_at_20pct_net_margin=ni / 0.20,
                            revenue_at_15pct_net_margin=ni / 0.15))
    scenarios = []
    for eps, pe in ((5, 25), (8, 35), (12, 45)):
        pv = eps * pe / 1.10**5
        scenarios.append(dict(year5_eps=eps, terminal_pe=pe,
                              discounted_terminal_price=pv,
                              gap_to_reference_price=pv / price - 1))
    stress = []
    for gm in ((417.104 / 1235.837), 0.25):
        revenue = 1235.837 * 0.70
        ebit = revenue * gm - 191.655
        stress.append(dict(revenue_decline=0.30, gross_margin=gm,
                           fixed_quarter_opex=191.655, quarterly_ebit=ebit))
    return dict(
        as_of='2026-10-23', units='USD millions except prices, EPS and ratios; shares in millions',
        price_as_of='2026-10-22 16:00 America/New_York', price=price,
        financial_release='2026-10-22 after regular-session close; quarter ended 2026-09-30',
        shares_outstanding=shares, market_cap=equity,
        book_debt=debt, financing_obligations=financing, cash=cash,
        minority_interest_book_value=nci, enterprise_value_book_proxy=ev_proxy,
        ev_limitations='Unconverted book-debt proxy, not fair-value EV; operating leases excluded. Do not add diluted weighted-average shares to this debt basis.',
        forward_ps_range=[equity / 4600, equity / 4400],
        forward_adjusted_pe_range=[price / 3.40, price / 3.10],
        forward_adjusted_pe_midpoint=price / 3.25,
        ev_to_guided_adjusted_ebit_range=[ev_proxy / 1030, ev_proxy / 960],
        quarterly_cash=quarters, nine_month_cash=ytd,
        q3_service_gross_margin=(67.557 - 55.508) / 67.557,
        q3_product_revenue_share=1073.610 / 1235.837,
        q3_effective_tax_rate=0.817 / 249.793,
        q3_ebit_interest_coverage=225.449 / 7.525,
        outstanding_share_growth_ytd=shares / 280.045459 - 1,
        quarterly_stress=stress,
        reverse_assumptions=dict(years=5, annual_required_return=0.10, dividends=0,
                                annual_share_growth=0.02, eps_2026_adjusted_midpoint=3.25,
                                note='Year-5 EPS must be after dilution, economic stock compensation and normalized tax; comparison with 2026 non-GAAP is not a constant-accounting GAAP forecast. Five years approximates FY2031.'),
        reverse_earnings=reverse, conditional_scenarios=scenarios,
        owner_earnings=None, normalized_roic=None, intrinsic_value=None,
        unknown_reason='Maintenance/growth capex, steady-state working capital, customer/site cash and durable economic margins not separately verified.'
    )


if __name__ == '__main__':
    target = Path(__file__).resolve().parent / 'results/be-2026-10-23-valuation.json'
    target.write_text(json.dumps(calculate(), ensure_ascii=False, indent=2) + '\n')
    print(target)
