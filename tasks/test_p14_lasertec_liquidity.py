from decimal import Decimal as D
import unittest

from p14_lasertec_liquidity import allocate_cash, draw_credit, fixed_cost_stress, funding_envelope, reserve_capital


class LiquidityBudgetTests(unittest.TestCase):
    def test_future_cash_growth_allocated_inside_original_total(self):
        result = allocate_cash(100, 110, 20, '.5', 30, 100)
        self.assertEqual(result['selectedWorkingCapitalIncrease'], 5)
        self.assertEqual(result['retainedOperatingCashIncrease'], 3)
        self.assertEqual(result['otherNetInvestment'], 12)
        self.assertEqual(40 - sum(result[k] for k in ['selectedWorkingCapitalIncrease', 'retainedOperatingCashIncrease', 'otherNetInvestment']), 20)

    def test_initial_reserve_once_not_full_balance_each_year(self):
        self.assertEqual(reserve_capital('72878.780031', 80000), D('-7121.219969'))
        self.assertEqual(allocate_cash(100, 100, 10, '.5', 30, 100)['retainedOperatingCashIncrease'], 0)

    def test_no_unverified_asset_release_to_fill_inadequate_budget(self):
        for args in [(100, 110, 2, '.5', 30, 100), (100, 90, 20, '.5', 30, 100)]:
            with self.assertRaises(ValueError):
                allocate_cash(*args)

    def test_funding_envelope_has_full_tax_and_reinvestment_once(self):
        result = funding_envelope(100, 30, 10, '.25', 5, 1)
        self.assertEqual(result['annualFundingEnvelope'], 80)
        self.assertEqual(result['combinedFundingEnvelope'], 26)

    def test_undrawn_credit_never_increases_net_assets(self):
        result = draw_credit(100, 10, 20, 40, availability_verified=True)
        self.assertEqual(result['cashAfter'], 120)
        self.assertEqual(result['debtAfter'], 30)
        self.assertEqual(result['cashAfter'] - result['debtAfter'], 90)
        self.assertEqual(result['unusedAfter'], 20)
        with self.assertRaises(ValueError):
            draw_credit(100, 10, 41, 40, availability_verified=True)

    def test_decline_holds_costs_and_target_without_releasing_reserve(self):
        result = fixed_cost_stress(100, '.3', 40, 20, '.3', 20, 3, 5, 1, 30)
        self.assertEqual(result['revenue'], 70)
        self.assertEqual(result['nopat'], 7)
        self.assertEqual(result['investmentExcludingCashRetention'], 17)
        self.assertEqual(result['fundingCashChange'], -16)
        self.assertEqual(result['endingCashReserve'], 14)
        self.assertEqual(result['shortfallToUnchangedReserveTarget'], 16)
        self.assertFalse(result['negativeCash'])
        self.assertFalse(result['actualSolvencyVerified'])

    def test_negative_earnings_do_not_manufacture_cash_tax_refund(self):
        result = fixed_cost_stress(100, '.8', 40, 20, '.3', 20, 3, 5, 1, 30)
        self.assertEqual(result['ebit'], -40)
        self.assertEqual(result['taxBudget'], 0)
        self.assertTrue(result['negativeCash'])

    def test_unknowns_and_invalid_measurements_cannot_be_silent_zero(self):
        self.assertIsNone(reserve_capital(None, 80))
        self.assertIsNone(allocate_cash(100, 110, None, '.5', 30, 100))
        self.assertIsNone(draw_credit(100, 10, 20, 40, availability_verified=None))
        self.assertIsNone(funding_envelope(100, None, 10, '.25', 5, 1))
        for invalid in [True, 'bad', float('nan'), float('inf'), -1]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                reserve_capital(100, invalid)


if __name__ == '__main__':
    unittest.main()
