import importlib.util
from pathlib import Path
from decimal import Decimal as D
import unittest

spec=importlib.util.spec_from_file_location('lease_tax',Path(__file__).with_name('p14_cdns_lease_tax.py'))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class LeaseTaxTests(unittest.TestCase):
    def test_ttm_keeps_signed_cash_adjustments(self):
        self.assertEqual(m.ttm('6.016','1.072','2.629'),D('4.459'))
        self.assertEqual(m.ttm(-2,1,3),-4)

    def test_replacing_lease_timing_does_not_double_add(self):
        self.assertEqual(m.replace_lease_adjustment('1703.323','4.459','4.459'),D('1703.323'))
        self.assertEqual(m.replace_lease_adjustment('1703.323','4.459',0),D('1698.864'))
        self.assertIsNone(m.replace_lease_adjustment('1703.323','4.459',None))

    def test_expense_method_does_not_need_lease_stock_for_intercept(self):
        self.assertEqual(m.known_capital_intercept('1440.443',2468,'expense'),D('-1027.557'))
        self.assertEqual(m.known_capital_intercept('1440.443',2468,'expense',999),D('-1027.557'))

    def test_debt_method_requires_total_lease_and_deducts_once(self):
        self.assertIsNone(m.known_capital_intercept(100,30,'debt'))
        self.assertEqual(m.known_capital_intercept(100,30,'debt',20),50)

    def test_fair_value_replacement_not_second_debt_deduction(self):
        old=m.known_capital_intercept('1440.443',2500)
        new=m.known_capital_intercept('1440.443',2468)
        self.assertEqual(new-old,32)
        self.assertIsNone(m.complete_equity_value(10000,new,None))

    def test_tax_provision_does_not_become_cash_or_operating_tax(self):
        d=m.tax_diagnostic('446.087','138.996','426.304')
        self.assertEqual(d['provisionLessDeferredAdjustment'],D('307.091'))
        self.assertEqual(d['cashLessProvisionMinusDeferred'],D('119.213'))
        self.assertIsNone(d['normalizedOperatingCashTax'])

    def test_moving_debt_difference_out_of_u_creates_no_value(self):
        old=m.known_capital_intercept('1440.443',2500)
        new=m.known_capital_intercept('1440.443',2468)
        new_u=D(100)
        old_u=new_u-D(32)
        self.assertEqual(m.complete_equity_value(10000,old,old_u),
                         m.complete_equity_value(10000,new,new_u))

    def test_missing_and_nonfinite_capital(self):
        self.assertIsNone(m.known_capital_intercept(None,100))
        with self.assertRaises(ValueError):m.ttm('NaN',1,2)
        with self.assertRaises(ValueError):m.known_capital_intercept(100,30,'unknown')


if __name__=='__main__':unittest.main()
