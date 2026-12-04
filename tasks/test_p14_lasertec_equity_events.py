from decimal import Decimal as D
import itertools
import unittest

from p14_lasertec_equity_events import event_bridge,per_share_from_million,roll_shares


class EquityEventTests(unittest.TestCase):
    def test_treasury_roll_changes_denominator_once(self):
        result=roll_shares(94286400,4655734,76000,76000,51)
        self.assertEqual(result['treasuryAfter'],4579785)
        self.assertEqual(result['ordinaryAfter'],89706615)
        self.assertEqual(result['remainingOldOptionShares'],0)

    def test_all_payment_classifications_have_same_asset_claim_value(self):
        for received,bought_paid,div_paid in itertools.product([False,True],repeat=3):
            result=event_bridge(91503,147,17657,'.076',2,remaining_old_option_shares=0,
                                exercise_received=received,repurchase_paid=bought_paid,dividend_paid=div_paid)
            self.assertEqual(result['partialBridge'],D('73697.076'))

    def test_receivable_and_cash_not_both_counted(self):
        result=event_bridge(100,0,10,3,2,remaining_old_option_shares=0,
                            exercise_received=False,repurchase_paid=False,dividend_paid=False)
        self.assertEqual(result['cash'],100)
        self.assertEqual(result['exerciseReceivable'],3)
        self.assertEqual(result['distributionAndAcquisitionPayable'],12)
        self.assertEqual(result['partialBridge'],91)

    def test_currency_unit_conversion(self):
        self.assertEqual(per_share_from_million(D(1),100),10000)
        self.assertEqual(per_share_from_million(D(-1),100),-10000)

    def test_unknown_equity_is_not_a_zero_other_capital_case(self):
        self.assertIsNone(per_share_from_million(None,100))
        with self.assertRaises(ValueError):per_share_from_million(1,0)
        with self.assertRaises(ValueError):per_share_from_million(1,True)

    def test_existing_old_options_cannot_disappear_by_default(self):
        with self.assertRaises(ValueError):
            event_bridge(100,0,0,1,0,remaining_old_option_shares=1,
                         exercise_received=True,repurchase_paid=True,dividend_paid=True)

    def test_inconsistent_or_unknown_inputs_rejected(self):
        for shares in [(100,10,20,21,0),(100,10,20,15,0),(100,10,None,0,0),(100,10,0,False,0)]:
            with self.subTest(shares=shares),self.assertRaises(ValueError):roll_shares(*shares)
        with self.assertRaises(ValueError):
            event_bridge(100,0,0,None,0,remaining_old_option_shares=0,
                         exercise_received=True,repurchase_paid=True,dividend_paid=True)

    def test_immediate_exercise_and_fair_claim_method_pair(self):
        assets=D(100000000);old_shares=100;options=20;strike=D(1)
        after_price=(assets+options*strike)/(old_shares+options)
        option_claim=options*(after_price-strike)
        before_price=(assets-option_claim)/old_shares
        self.assertAlmostEqual(before_price,after_price,places=19)
        double_counted=(assets+options*strike-option_claim)/(old_shares+options)
        self.assertLess(double_counted,after_price)


if __name__=='__main__':
    unittest.main()
