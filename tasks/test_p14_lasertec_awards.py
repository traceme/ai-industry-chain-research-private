from decimal import Decimal as D
import unittest

from p14_lasertec_awards import bonus_bridge, net_award_adjustment, retain_award_cost, rs_contribution


class AwardMeasurementTests(unittest.TestCase):
    def test_retains_cost_without_claiming_settlement_cash(self):
        self.assertEqual(retain_award_cost(89952, 1742, 84, measure='cash_flow_addback'), 88126)
        self.assertEqual(retain_award_cost(100, -10, 2, measure='cash_flow_addback'), 108)
        for measure in ['book_provision', 'deferred_tax_asset']:
            with self.assertRaises(ValueError):
                retain_award_cost(89952, 2551, 692, measure=measure)

    def test_unknowns_are_not_zero(self):
        self.assertIsNone(retain_award_cost(89952, None, 84, measure='cash_flow_addback'))
        self.assertIsNone(net_award_adjustment(100, None, matched_scope=True))
        self.assertIsNone(net_award_adjustment(None, 100, matched_scope=True))
        self.assertIsNone(bonus_bridge(100, None, paid=False, measure='approved_gross_bonus'))

    def test_fixed_bonus_once_as_cash_or_payable(self):
        for paid in [False, True]:
            result = bonus_bridge('73697.076', '818.295969', paid=paid, measure='approved_gross_bonus')
            self.assertEqual(result['partialBridge'], D('72878.780031'))
            self.assertEqual(result['bonusPayable'], 0 if paid else D('818.295969'))
        with self.assertRaises(ValueError):
            bonus_bridge(100, 2551, paid=False, measure='book_provision')

    def test_same_grant_cost_only_offsets_same_grant_claim(self):
        self.assertEqual(net_award_adjustment(120, 100, matched_scope=True), 20)
        self.assertEqual(net_award_adjustment(100, 100, matched_scope=True), 0)
        self.assertEqual(net_award_adjustment(80, 100, matched_scope=True), -20)
        with self.assertRaises(ValueError):
            net_award_adjustment(120, 100, matched_scope=False)

    def test_rs_receivable_contribution_is_not_bank_cash(self):
        result = rs_contribution(374, 39780, contribution='remuneration_receivable')
        self.assertEqual(result['contributionMillionJPY'], D('14.877720'))
        self.assertEqual(result['bankCashIncreaseForThisInKindLeg'], 0)
        with self.assertRaises(ValueError):
            rs_contribution(374, 39780, contribution='cash_subscription')

    def test_cash_claim_and_share_settlement_are_alternative_presentations(self):
        equity, old_shares, new_shares = D(1000), 100, 20
        after_price = equity / (old_shares + new_shares)
        claim = new_shares * after_price
        self.assertAlmostEqual((equity - claim) / old_shares, after_price, places=24)
        self.assertLess((equity - claim) / (old_shares + new_shares), after_price)

    def test_invalid_measures_cannot_silently_enter_financial_output(self):
        for invalid in [True, float('nan'), float('inf'), 'bad', [], {}]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                retain_award_cost(100, invalid, 2, measure='cash_flow_addback')
        for count in [True, -1, 0, 1.5, None]:
            with self.subTest(count=count), self.assertRaises(ValueError):
                rs_contribution(count, 1, contribution='remuneration_receivable')
        with self.assertRaises(ValueError):
            bonus_bridge(100, -1, paid=False, measure='approved_gross_bonus')


if __name__ == '__main__':
    unittest.main()
