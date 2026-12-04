import copy
import math
import unittest

from p14_guc_normalization import add_funding_investment


class CustomerFundingTests(unittest.TestCase):
    def setUp(self):
        self.path = dict(years=[dict(year=y,nopat=100,netReinvestment=30,fcff=70,
                                    discountFactor=1/1.1**y,presentValue=70/1.1**y) for y in range(1,11)],
                         conditionalOperatingValue=1000,terminalNetReinvestment=25,currentFairValue=None)

    def test_one_time_funding_cost_is_discounted_once(self):
        result = add_funding_investment(self.path,{1:55})
        self.assertAlmostEqual(result['conditionalOperatingValue'],950)
        self.assertEqual(result['years'][0]['fcff'],15)
        self.assertEqual(result['years'][1]['fcff'],70)

    def test_separate_years_use_their_actual_discount_factor(self):
        result = add_funding_investment(self.path,{1:11,4:14.641})
        self.assertAlmostEqual(result['fundingPresentCost'],20)

    def test_cash_identity_and_terminal_budget_preserved(self):
        result = add_funding_investment(self.path,{1:125})
        self.assertLess(result['years'][0]['fcff'],0)
        for row in result['years']:
            self.assertAlmostEqual(row['fcff']+row['netReinvestment'],row['nopat'])
        self.assertEqual(result['terminalNetReinvestment'],25)
        self.assertIsNone(result['currentFairValue'])

    def test_source_path_not_mutated(self):
        before=copy.deepcopy(self.path)
        add_funding_investment(self.path,{1:55})
        self.assertEqual(self.path,before)
        self.assertEqual(add_funding_investment(self.path,{})['conditionalOperatingValue'],1000)

    def test_unknown_or_invalid_funding_not_silently_zero(self):
        for shocks in [None,{1:None},{1:-1},{1:math.nan},{1:math.inf},{0:2},{11:2},{True:2},{1:True}]:
            with self.subTest(shocks=shocks),self.assertRaises(ValueError):
                add_funding_investment(self.path,shocks)

    def test_missing_discount_factor_rejected(self):
        del self.path['years'][0]['discountFactor']
        with self.assertRaises(ValueError):
            add_funding_investment(self.path,{1:5})


if __name__ == '__main__':
    unittest.main()
