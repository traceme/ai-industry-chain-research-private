import unittest
from p14_besi_conditional_dcf import Case,evaluate
from p14_cdns_normalization import cash_budget,cash_presentation


class AcquiredAmortCashTests(unittest.TestCase):
    def setUp(self):self.path=evaluate(100,Case('original',.1,.21,.1,.25,.12))

    def test_original_reproduced_at_same_tax_and_budget(self):
        r=cash_budget(self.path,100,20,120,1,20)
        self.assertAlmostEqual(r['conditionalOperatingValue'],self.path['conditionalOperatingValue'])
        for a,b in zip(r['years'],self.path['years']):self.assertAlmostEqual(a['fcff'],b['fcff'])

    def test_book_amort_does_not_create_cash_at_fixed_tax_basis(self):
        a=cash_presentation(140,20,10,100,130,.25)
        b=cash_presentation(140,80,10,100,130,.25)
        self.assertAlmostEqual(a,b)
        self.assertAlmostEqual(a,17.5)

    def test_budget_bridge_cannot_be_omitted_after_amort_addback(self):
        r=cash_budget(self.path,100,20,120,1,20)
        y=r['years'][0]
        self.assertGreater(y['acquiredAmortBudgetBridge'],0)
        self.assertLess(y['fcff'],y['ebita']-y['taxBudget']-y['originalNetInvestmentScaled'])

    def test_cash_sum_includes_all_budget_parts(self):
        r=cash_budget(self.path,100,20,110,.9)
        for y in r['years']:
            self.assertAlmostEqual(y['fcff']+y['taxBudget']+y['originalNetInvestmentScaled']+y['acquiredAmortBudgetBridge'],y['ebita'])

    def test_no_tax_deduction_is_a_costlier_assumption(self):
        no=cash_budget(self.path,100,20,120,1,0)
        yes=cash_budget(self.path,100,20,120,1,20)
        self.assertLess(no['conditionalOperatingValue'],yes['conditionalOperatingValue'])

    def test_terminal_investment_and_cash_are_discounted(self):
        r=cash_budget(self.path,100,20,110,.9)
        self.assertGreater(r['terminalAcquiredAmortBudgetBridge'],0)
        total=sum(y['fcff']/1.1**y['year'] for y in r['years'])+r['terminalFCFF']/.07/1.1**10
        self.assertAlmostEqual(total,r['conditionalOperatingValue'])

    def test_invalid_scales_or_taxes_are_rejected(self):
        for e,a,w,s in [(0,20,100,1),(100,-1,120,1),(100,20,120,0),(100,20,float('nan'),1)]:
            with self.assertRaises(ValueError):cash_budget(self.path,e,a,w,s)
        with self.assertRaises(ValueError):cash_presentation(100,10,10,10,100,1)
        for tax in [1,float('nan')]:
            path=dict(self.path,assumptions=dict(self.path['assumptions'],tax=tax))
            with self.assertRaises(ValueError):cash_budget(path,100,20,120,1)


if __name__=='__main__':unittest.main()
