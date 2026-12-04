"""Financial invariants, independent of any saved output snapshots."""
import unittest
from p14_besi_conditional_dcf import Case, evaluate, terminal_value


class ConditionalCashTests(unittest.TestCase):
    def test_terminal_reinvestment_is_not_free(self):
        value=terminal_value(100,.03,.10,.20)
        self.assertAlmostEqual(value,(100-15)/.07)
        self.assertLess(value,100/.07)

    def test_zero_excess_return_terminal_identity(self):
        for growth in [0,.01,.03,.06]:
            self.assertAlmostEqual(terminal_value(100,growth,.10,.10),100/.10)

    def test_fixed_growth_lower_return_needs_more_capital(self):
        low=evaluate(100,Case('low',.2,.2,.1,.25,.12))
        high=evaluate(100,Case('high',.2,.2,.1,.50,.12))
        self.assertGreater(low['years'][0]['netReinvestment'],high['years'][0]['netReinvestment'])
        self.assertLess(low['conditionalOperatingValue'],high['conditionalOperatingValue'])

    def test_high_growth_can_require_external_funding(self):
        row=evaluate(100,Case('funding',.4,.2,.1,.2,.15))['years'][0]
        self.assertLess(row['fcff'],0)
        self.assertAlmostEqual(row['fcff']+row['netReinvestment'],row['nopat'])

    def test_contraction_does_not_invent_asset_liquidation(self):
        row=evaluate(100,Case('shock',0,.2,.1,.2,.1,first_growth=-.3))['years'][0]
        self.assertAlmostEqual(row['nopat'],56)
        self.assertEqual(row['netReinvestment'],0)

    def test_timing_fade_and_discount_sum(self):
        case=Case('timing',.2,.2,.1,.3,.15)
        result=evaluate(100,case)
        self.assertAlmostEqual(result['years'][4]['growth'],.2)
        self.assertAlmostEqual(result['years'][-1]['growth'],.03)
        self.assertAlmostEqual(result['years'][-1]['incrementalReturn'],.15)
        self.assertAlmostEqual(result['conditionalOperatingValue'],sum(r['fcff']/1.1**r['year'] for r in result['years'])+result['terminalValue']/1.1**10)

    def test_invalid_terminal_and_nonfinite_inputs(self):
        for args in [(100,.1,.1,.2),(100,.03,.1,.02),(100,.03,.1,float('nan'))]:
            with self.assertRaises(ValueError):terminal_value(*args)
        with self.assertRaises(ValueError):evaluate(100,Case('invalid',.1,1,.1,.2,.15))


if __name__ == '__main__':
    unittest.main()
