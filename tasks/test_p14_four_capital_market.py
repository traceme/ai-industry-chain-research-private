import unittest
from decimal import Decimal as D
from p14_four_capital_market import capital_reference, close_row


class CapitalPairingTests(unittest.TestCase):
    def test_missing_close_row_does_not_use_header_or_overnight_price(self):
        with self.assertRaises(ValueError):
            close_row('Overnight:322.80\n| Oct 15, 2026 | 1 | 2 | 3 | 324.38 |','Oct 16, 2026')

    def test_actual_close_column_is_not_adjusted_close(self):
        price,_=close_row('| Oct 16, 2026 | 323.97 | 326.65 | 316.61 | 319.51 | 300.00 |','Oct 16, 2026')
        self.assertEqual(price,D('319.51'))

    def test_buyback_changes_cash_and_shares_together(self):
        before=capital_reference('155.55',80822198,1000,100,0)
        after=capital_reference('155.55',80739900,1000,100,'-17.182153054')
        self.assertEqual(after['numerator']-before['numerator'],D('-17.182153054'))
        self.assertEqual(after['reference']-before['reference'],-D(82298)*D('155.55')/1000000)

    def test_capital_reclassification_preserves_total_when_u_is_paired(self):
        before=capital_reference(100,1000000,1000,100,0)
        after=capital_reference(100,1000000,1000,100,'91.392')
        self.assertEqual(before['numerator']-D(50),after['numerator']-(D(50)+D('91.392')))

    def test_unknown_capital_change_does_not_default_to_zero(self):
        x=capital_reference(100,1000000,1000,100,None)
        self.assertEqual(x['reference'],D(100))
        self.assertIsNone(x['numerator'])
        self.assertIsNone(x['gap'])

    def test_reference_never_claims_current_fair_value(self):
        x=capital_reference(100,1000000,1000,100,0)
        self.assertIsNone(x['currentMarketCapitalization'])
        self.assertIsNone(x['currentFairValue'])
        self.assertIsNone(x['safetyMargin'])


if __name__=='__main__':
    unittest.main()
