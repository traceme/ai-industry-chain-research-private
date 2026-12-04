from decimal import Decimal as D
import unittest

from p14_besi_hedge_mapping import candidate_fcff, hedge_cash_residual, paired_equity


class HedgeMappingTests(unittest.TestCase):
    def test_unknown_cash_and_embedded_amount_do_not_become_zero(self):
        for actual, embedded in [(None, None), (2, None), (None, 2)]:
            self.assertIsNone(hedge_cash_residual(actual, embedded, measurement='cash'))
            self.assertIsNone(candidate_fcff(100, 10, 2, 3, actual, embedded, measurement='cash'))

    def test_non_cash_disclosures_cannot_be_used_as_settlement(self):
        for measure in ['pnl', 'fair_value', 'reserve', 'expected_gross_cash']:
            with self.subTest(measure=measure), self.assertRaises(ValueError):
                hedge_cash_residual('9.176', 0, measurement=measure)

    def test_already_retained_cash_is_not_charged_again(self):
        self.assertEqual(candidate_fcff(100, 10, 2, 3, 8, 8, measurement='cash'), 85)
        self.assertEqual(candidate_fcff(100, 10, 2, 3, 8, 5, measurement='cash'), 82)

    def test_incremental_cost_and_receipt_change_cash_euro_for_euro(self):
        self.assertEqual(hedge_cash_residual(8, 5, measurement='cash'), 3)
        self.assertEqual(hedge_cash_residual(-2, 0, measurement='cash'), -2)
        self.assertEqual(candidate_fcff(100, 10, 2, 3, -2, 0, measurement='cash'), 87)

    def test_matched_tax_is_explicit_not_an_automatic_hedge_tax_shield(self):
        a = candidate_fcff(100, 10, 2, 3, 8, 5, measurement='cash')
        b = candidate_fcff(100, 9, 2, 3, 8, 5, measurement='cash')
        self.assertEqual(b-a, 1)
        self.assertIsNone(candidate_fcff(100, None, 2, 3, 8, 5, measurement='cash'))

    def test_operating_and_capital_presentations_use_same_pv_once(self):
        for cost in [D(5), D(-5)]:
            values = [paired_equity(100, 20, cost, 7, placement=p,
                other_capital_contains_same_hedge=False) for p in ['operating', 'capital']]
            self.assertEqual([v['equityValue'] for v in values], [D(113)-cost]*2)
            self.assertEqual(values[0]['operatingValueAfterHedge'], D(100)-cost)
            self.assertEqual(values[0]['capitalBridgeAfterHedge'], 13)
            self.assertEqual(values[1]['operatingValueAfterHedge'], 100)
            self.assertEqual(values[1]['capitalBridgeAfterHedge'], D(13)-cost)

    def test_duplicate_and_unknown_capital_are_not_hidden(self):
        with self.assertRaises(ValueError):
            paired_equity(100, 20, 5, 7, placement='operating', other_capital_contains_same_hedge=True)
        for hedge, other in [(None, 7), (5, None)]:
            self.assertIsNone(paired_equity(100, 20, hedge, other, placement='operating',
                                           other_capital_contains_same_hedge=False))

    def test_invalid_financial_inputs_are_rejected(self):
        for value in [True, 'NaN', 'Infinity', 'bad']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                hedge_cash_residual(value, 0, measurement='cash')
        with self.assertRaises(ValueError):
            candidate_fcff(100, 10, -1, 3, 8, 5, measurement='cash')
        with self.assertRaises(ValueError):
            paired_equity(100, 20, 5, 7, placement='both', other_capital_contains_same_hedge=False)


if __name__ == '__main__':
    unittest.main()
