"""Tax changes cannot manufacture investment savings or cash from tax assets."""
import unittest
from p14_besi_conditional_dcf import Case, evaluate
from p14_besi_tax_duration import tax_change


class TaxExposureTests(unittest.TestCase):
    def setUp(self):
        self.path=evaluate(100,Case('fixed pretax productivity',.2,.15,.10,.30,.15))

    def test_zero_change_reproduces_original(self):
        r=tax_change(self.path,0)
        self.assertAlmostEqual(r['operatingValueChange'],0)
        self.assertEqual(r['terminalNetReinvestment'],self.path['terminalNetReinvestment'])

    def test_tax_does_not_create_investment_releases(self):
        r=tax_change(self.path,.20)
        for old,new in zip(self.path['years'],r['years']):
            self.assertEqual(new['netReinvestment'],old['netReinvestment'])
            self.assertAlmostEqual(new['cashChange'],-new['ebit']*.20)
            self.assertAlmostEqual(new['fcff']+new['netReinvestment'],new['nopat'])

    def test_terminal_only_does_not_reprice_explicit_cash(self):
        r=tax_change(self.path,.01,True)
        for old,new in zip(self.path['years'],r['years']):
            self.assertAlmostEqual(old['fcff'],new['fcff'])
        ebit=self.path['terminalNextNopat']/.85
        self.assertAlmostEqual(r['operatingValueChange'],-ebit*.01/.07/1.1**10)

    def test_unit_exposure_matches_independent_pretax_cash_sum(self):
        r=tax_change(self.path,.01)
        exposure=sum(y['nopat']/.85/1.1**y['year'] for y in self.path['years'])
        exposure+=self.path['terminalNextNopat']/.85/.07/1.1**10
        self.assertAlmostEqual(r['operatingValueChange'],-.01*exposure)

    def test_tax_exposure_is_linear_at_fixed_physical_budget(self):
        a=tax_change(self.path,.01)['operatingValueChange']
        b=tax_change(self.path,.02)['operatingValueChange']
        self.assertAlmostEqual(2*a,b)

    def test_terminal_return_and_tax_move_together(self):
        r=tax_change(self.path,.10)
        self.assertAlmostEqual(r['terminalReturn'],.15*.75/.85)
        self.assertAlmostEqual(r['terminalNextNopat']*.03/r['terminalReturn'],r['terminalNetReinvestment'])

    def test_invalid_tax_rates_and_nonfinite_changes(self):
        for delta in [float('nan'),float('inf'),-.16,.85]:
            with self.assertRaises(ValueError):tax_change(self.path,delta)


if __name__ == '__main__':
    unittest.main()
