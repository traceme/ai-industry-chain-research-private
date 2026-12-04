import unittest
from decimal import Decimal as D
from p14_priority_closure import cash_plan


class DatedCashPlanTests(unittest.TestCase):
    def test_half_year_and_full_year_pair_without_recharging_history(self):
        plan = cash_plan(2000, 240, '.5', '990.711', '101.448', '400.006')
        self.assertEqual(plan['remainingAfterBuybacksReference'], D('390.743'))
        self.assertEqual(plan['annualIssuerFcfReference'], D('1760'))
        self.assertEqual(plan['remainingPpeReference'], D('138.552'))

    def test_unknown_guidance_does_not_become_zero(self):
        plan = cash_plan(None, 240, '.5', '990.711', '101.448', '400.006')
        self.assertIsNone(plan['annualIssuerFcfReference'])
        self.assertIsNone(plan['remainingAfterBuybacksReference'])
        self.assertEqual(plan['remainingPpeReference'], D('138.552'))

    def test_unknown_buybacks_preserve_pre_distribution_cash_only(self):
        plan = cash_plan(2000, 240, '.5', '990.711', '101.448', None)
        self.assertEqual(plan['remainingIssuerFcfReference'], D('870.737'))
        self.assertIsNone(plan['remainingAfterBuybacksReference'])

    def test_already_exceeded_reference_does_not_invent_cash_receipt(self):
        plan = cash_plan(2000, 240, '.5', '990.711', '101.448', 1000)
        self.assertEqual(plan['signedRemainingBuybackReference'], D('-120'))
        self.assertFalse(plan['buybackReferenceNotAlreadyExceeded'])
        self.assertIsNone(plan['remainingAfterBuybacksReference'])

    def test_invalid_policy_share_is_rejected(self):
        for value in ['-.1', '1.01']:
            with self.assertRaises(ValueError):
                cash_plan(2000, 240, value, 1000, 100, 400)

    def test_plan_does_not_assert_fcff_or_current_value(self):
        plan = cash_plan(2000, 240, '.5', '990.711', '101.448', '400.006')
        for field in ['actualFutureAcquisitions', 'actualRemainingCash', 'normalizedFcff', 'currentFairValue']:
            self.assertIsNone(plan[field])
        self.assertFalse(plan['plannedBuybacksDeductedFromOperatingDcf'])


if __name__ == '__main__':
    unittest.main()
