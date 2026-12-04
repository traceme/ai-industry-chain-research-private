import math
import unittest

from p14_lasertec_normalization import capital_after_distribution


class EffectiveDistributionTests(unittest.TestCase):
    def test_payment_changes_classification_not_equity_value(self):
        paid=capital_after_distribution(91503,147,21,17657,paid=True)
        unpaid=capital_after_distribution(91503,147,21,17657,paid=False)
        self.assertEqual(paid['knownBridge'],73678)
        self.assertEqual(paid['knownBridge'],unpaid['knownBridge'])
        self.assertNotEqual(paid['cashAfterIllustratedPayment'],unpaid['cashAfterIllustratedPayment'])

    def test_dividend_is_never_charged_twice(self):
        for paid in [True,False]:
            case=capital_after_distribution(100,10,2,15,paid=paid)
            self.assertEqual(100-case['cashAfterIllustratedPayment']+case['distributionPayable'],15)
            self.assertEqual(case['knownBridge'],73)

    def test_partial_claim_reclassification_does_not_create_value(self):
        old_u=25000
        new_u=old_u-17678
        bridge=capital_after_distribution(91503,147,21,17657,paid=False)['knownBridge']
        self.assertEqual(91356-old_u,bridge-new_u)

    def test_missing_or_nonfinite_input_not_filled_zero(self):
        for v in [None,math.nan,math.inf,-1,True]:
            with self.subTest(v=v),self.assertRaises(ValueError):
                capital_after_distribution(100,10,v,15,paid=True)

    def test_actual_unknown_payment_cannot_be_a_paid_scenario(self):
        for v in [None,0,1,'paid']:
            with self.subTest(v=v),self.assertRaises(ValueError):
                capital_after_distribution(100,10,2,15,paid=v)

    def test_funding_shortfall_is_visible(self):
        paid=capital_after_distribution(10,0,0,15,paid=True)
        unpaid=capital_after_distribution(10,0,0,15,paid=False)
        self.assertLess(paid['cashAfterIllustratedPayment'],0)
        self.assertEqual(paid['knownBridge'],unpaid['knownBridge'])


if __name__ == '__main__':
    unittest.main()
