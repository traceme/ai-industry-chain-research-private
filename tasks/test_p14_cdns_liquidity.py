from decimal import Decimal as D
import unittest

from p14_cdns_liquidity import acquisition_gap, cash_use_cases, stress_liquidity


class CadenceLiquidityTests(unittest.TestCase):
    def test_full_cash_and_equity_remittance_are_alternatives(self):
        result = cash_use_cases(100, 20, 30, 10, 8)
        self.assertEqual(result['cashSettledAnnualUse'], 88)
        self.assertEqual(result['equitySettledAnnualUse'], 68)
        self.assertEqual(result['cashSettledQuarter'], 22)
        self.assertEqual(result['equitySettledQuarter'], 17)
        self.assertEqual(result['economicFcffUnchanged'], 20)

    def test_remittance_above_expense_budget_is_not_silently_capped(self):
        result = cash_use_cases(100, 20, 10, 30, 0)
        self.assertEqual(result['cashSettledQuarter'], 20)
        self.assertEqual(result['equitySettledQuarter'], 25)

    def test_unknown_remittance_keeps_other_classification_calculable(self):
        result = cash_use_cases(100, 20, 30, None, 8)
        self.assertEqual(result['cashSettledAnnualUse'], 88)
        self.assertIsNone(result['equitySettledAnnualUse'])
        self.assertIsNone(result['equitySettledQuarter'])
        self.assertFalse(result['actualGrantCohortMatched'])

    def test_repeat_deal_charges_only_excess_over_same_budget(self):
        result = acquisition_gap(15, 12, 2)
        self.assertEqual(result['maximumGrossBudgetForAcquisitions'], 10)
        self.assertEqual(result['minimumExtraInvestment'], 5)
        self.assertFalse(result['historicalCashChargedAgain'])
        self.assertEqual(acquisition_gap(8, 12, 2)['minimumExtraInvestment'], 0)

    def test_missing_future_budget_is_not_a_zero_current_deal(self):
        self.assertIsNone(acquisition_gap(None, 12, 2))
        self.assertIsNone(acquisition_gap(15, None, 2))
        self.assertIsNone(acquisition_gap(15, 12, 2)['actualFutureAcquisition'])

    def test_liquidity_debt_service_does_not_change_operating_valuation(self):
        result = stress_liquidity(-10, 5, 2, 1, 4, 20, 8)
        self.assertEqual(result['cashSettledFundingChange'], -15)
        self.assertEqual(result['equitySettledFundingChange'], -12)
        self.assertEqual(result['cashSettledEndingReserve'], 5)
        self.assertEqual(result['equitySettledEndingReserve'], 8)
        self.assertEqual(result['cashSettledEndingWithRepeat'], -3)
        self.assertFalse(result['financingFlowsAddedToOperatingValuation'])
        self.assertFalse(result['actualCurrentSolvencyVerified'])

    def test_unknown_debt_service_cannot_be_assumed_zero(self):
        self.assertIsNone(stress_liquidity(-10, 5, 2, 1, None, 20, 8))

    def test_invalid_inputs_and_infeasible_budgets_rejected(self):
        for value in [True, 'bad', float('nan'), float('inf'), -1]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                cash_use_cases(100, 20, value, 10, 8)
        with self.assertRaises(ValueError):
            acquisition_gap(5, 10, 11)


if __name__ == '__main__':
    unittest.main()
