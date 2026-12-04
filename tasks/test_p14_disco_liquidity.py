from decimal import Decimal as D
import unittest

from p14_disco_liquidity import allocate_retention, gross_project_diagnostic, reserve_capital


class DiscoLiquidityTests(unittest.TestCase):
    def test_cash_growth_is_inside_original_total_not_an_extra_deduction(self):
        result = allocate_retention(400000, 460000, 69645, 110000, 400000)
        self.assertEqual(result['retainedCashIncrease'], 16500)
        self.assertEqual(result['otherNetInvestment'], 53145)
        self.assertEqual(120000 - result['retainedCashIncrease'] - result['otherNetInvestment'], 50355)

    def test_full_initial_reserve_is_not_deducted_each_year(self):
        self.assertEqual(reserve_capital(282343, 110000), 172343)
        self.assertEqual(allocate_retention(400000, 400000, 10000, 110000, 400000)['retainedCashIncrease'], 0)

    def test_gross_project_cash_restores_depreciation_once(self):
        result = gross_project_diagnostic(70, 15, 16, 31, charged_in_capital=False)
        self.assertEqual(result['grossFundingBudget'], 85)
        self.assertEqual(result['remainingGrossOtherInvestment'], 38)
        self.assertEqual(120 + 15 - result['retainedCashIncrease'] - result['hypotheticalGrossProjectPayments'] - result['remainingGrossOtherInvestment'], 50)

    def test_same_project_cannot_also_be_deducted_from_capital(self):
        with self.assertRaises(ValueError):
            gross_project_diagnostic(70, 15, 16, 31, charged_in_capital=True)
        with self.assertRaises(ValueError):
            gross_project_diagnostic(10, 0, 5, 6, charged_in_capital=False)

    def test_diagnostic_does_not_fabricate_current_payable_or_schedule(self):
        result = gross_project_diagnostic(70, 15, 16, 31, charged_in_capital=False)
        self.assertTrue(result['diagnosticOnly'])
        self.assertIsNone(result['currentProjectPayable'])
        self.assertIsNone(gross_project_diagnostic(70, 15, 16, None, charged_in_capital=False))

    def test_budget_shortfall_is_not_funded_by_assumed_cash_release(self):
        for args in [(100, 110, 1, 30, 100), (100, 90, 20, 30, 100)]:
            with self.assertRaises(ValueError):
                allocate_retention(*args)

    def test_unknown_inputs_remain_unknown(self):
        self.assertIsNone(allocate_retention(100, 110, None, 30, 100))
        self.assertIsNone(reserve_capital(None, 110000))

    def test_invalid_financial_amounts_rejected(self):
        for value in [True, 'bad', float('nan'), float('inf'), -1]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                allocate_retention(100, 110, value, 30, 100)


if __name__ == '__main__':
    unittest.main()
