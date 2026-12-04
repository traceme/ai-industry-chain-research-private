import unittest
from p14_besi_conditional_dcf import Case,evaluate
from p14_besi_normalization import pair_budget


class NormalizationBudgetTests(unittest.TestCase):
    def setUp(self):self.path=evaluate(100,Case('original',.1,.258,.1,.2,.1))

    def test_same_business_reproduces_original(self):
        r=pair_budget(self.path,1,1)
        self.assertAlmostEqual(r['conditionalOperatingValue'],self.path['conditionalOperatingValue'])

    def test_equal_scale_preserves_margins_and_returns(self):
        r=pair_budget(self.path,.8,.8)
        self.assertAlmostEqual(r['conditionalOperatingValue'],self.path['conditionalOperatingValue']*.8)
        self.assertAlmostEqual(r['impliedTerminalReturn'],.1)

    def test_margin_compression_does_not_cut_physical_budget_with_profit(self):
        r=pair_budget(self.path,.7,.9)
        for old,new in zip(self.path['years'],r['years']):
            self.assertAlmostEqual(new['nopat'],old['nopat']*.7)
            self.assertAlmostEqual(new['netReinvestment'],old['netReinvestment']*.9)
            self.assertAlmostEqual(new['fcff']+new['netReinvestment'],new['nopat'])
        self.assertLess(r['conditionalOperatingValue'],self.path['conditionalOperatingValue']*.7)

    def test_budget_implied_return_moves_with_margin(self):
        r=pair_budget(self.path,.7,.9)
        self.assertAlmostEqual(r['years'][0]['impliedIncrementalReturn'],.2*.7/.9)
        self.assertAlmostEqual(r['impliedTerminalReturn'],.1*.7/.9)
        self.assertAlmostEqual(r['terminalNextNopat']*.03/r['impliedTerminalReturn'],r['terminalNetReinvestment'])

    def test_exact_cash_and_terminal_discount_sum(self):
        r=pair_budget(self.path,.7,.9)
        v=sum(x['fcff']/1.1**x['year'] for x in r['years'])
        v+=(r['terminalNextNopat']-r['terminalNetReinvestment'])/.07/1.1**10
        self.assertAlmostEqual(v,r['conditionalOperatingValue'])

    def test_budget_can_consume_more_than_profit(self):
        r=pair_budget(self.path,.1,2)
        self.assertLess(r['years'][0]['fcff'],0)

    def test_invalid_scales(self):
        for a,b in [(0,1),(-1,1),(1,0),(float('nan'),1),(1,float('inf'))]:
            with self.assertRaises(ValueError):pair_budget(self.path,a,b)


if __name__=='__main__':unittest.main()
