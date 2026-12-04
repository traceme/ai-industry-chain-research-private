from decimal import Decimal as D
import unittest
from p14_disco_normalization import capital_decomposition,cash_before_operating_tax,remaining_project


class CashCapitalTests(unittest.TestCase):
    def test_tax_is_replaced_not_paid_twice(self):
        pre=cash_before_operating_tax(100,20,3,2,30)
        self.assertEqual(pre,D('85'))
        self.assertEqual(pre-D('25'),D('60'))

    def test_financial_receipts_and_subsidies_do_not_become_core_cash(self):
        base=cash_before_operating_tax(100,20,0,0,30)
        adjusted=cash_before_operating_tax(100,20,3,2,30)
        self.assertEqual(base-adjusted,D('5'))

    def test_project_uses_only_remaining_amount(self):
        self.assertEqual(remaining_project('100.1','40.2'),D('59.9'))

    def test_invalid_project_snapshots(self):
        for a,b in [(10,11),(-1,0),(1,-1),('NaN',0)]:
            with self.assertRaises(ValueError):remaining_project(a,b)

    def test_unknown_residual_cannot_become_zero_capital(self):
        r=capital_decomposition(100,20)
        self.assertIsNone(r['remainingU'])
        self.assertIsNone(r['conditionalNetAssets'])

    def test_reserve_reclassification_creates_no_value(self):
        # Original U=20+7; the same7 remains after moving20 into known buffer.
        r=capital_decomposition(100,20,7)
        self.assertEqual(D(r['conditionalNetAssets']),D(100)-D(27))

    def test_buffer_may_exceed_cash_without_clipping(self):
        r=capital_decomposition(10,20,0)
        self.assertEqual(D(r['conditionalNetAssets']),D('-10'))


if __name__=='__main__':unittest.main()
