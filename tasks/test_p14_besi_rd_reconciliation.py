import importlib.util
from decimal import Decimal as D
from pathlib import Path
import unittest

spec=importlib.util.spec_from_file_location('rd',Path(__file__).with_name('p14_besi_rd_reconciliation.py'))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class RDBridgeTests(unittest.TestCase):
    def bridge(self,c=24,a=20,**kwargs):
        return m.rd_bridge(100,30,10,23,-5,c,a,**kwargs)

    def test_book_capitalization_need_not_equal_cash_payment(self):
        r=self.bridge()
        self.assertEqual(r['capitalizationLessCash'],1)
        self.assertEqual(r['originalPretaxCash'],92)
        self.assertEqual(r['adjustedPretaxCash'],92)

    def test_any_related_amortization_cancels_when_cash_matched(self):
        for a in [0,10,20,30]:
            self.assertEqual(self.bridge(a=a)['adjustedPretaxCash'],92)

    def test_development_deducted_twice_is_full_cash_payment_error(self):
        r=self.bridge()
        self.assertEqual(r['adjustedPretaxCash']-r['erroneousCashIfDevelopmentDeductedAgain'],23)

    def test_missing_lease_tax_or_wc_prevents_actual_fcff(self):
        self.assertIsNone(self.bridge(cash_tax=10,new_lease=None,extra_wc=0)['exactFCFF'])
        self.assertIsNone(self.bridge(cash_tax=None,new_lease=0,extra_wc=0)['exactFCFF'])
        self.assertIsNone(self.bridge(cash_tax=10,new_lease=0,extra_wc=None)['exactFCFF'])
        self.assertEqual(self.bridge(cash_tax=10,new_lease=2,extra_wc=3)['exactFCFF'],77)

    def test_tax_basis_adjustment_preserves_tax_for_both_signs(self):
        for c,a in [(24,20),(20,24)]:
            r=m.tax_basis_reconciliation(100,c,a,'.2')
            self.assertEqual(r['originalAssumedTax'],r['reconciledAssumedTax'])
            self.assertEqual(r['requiredBasisAdjustment'],D(c-a)*D('.2'))
            self.assertIsNone(r['actualOperatingTax'])

    def test_four_independently_rounded_quarters_can_reverse_sign(self):
        r=m.rounded_net_interval(['6.1','5.7','5.6','6.4'],['5.9','5.9','6.1','5.6'])
        self.assertEqual(r['center'],D('.3'))
        self.assertEqual(r['conservativeLower'],D('-.1'))
        self.assertEqual(r['conservativeUpper'],D('.7'))
        self.assertIsNone(r['exactBookAdjustment'])

    def test_invalid_inputs_and_missing_book_data(self):
        with self.assertRaises(ValueError):self.bridge(a=31)
        with self.assertRaises(ValueError):self.bridge(c='NaN')
        with self.assertRaises(ValueError):m.rounded_net_interval([1],[1,2])
        with self.assertRaises(ValueError):m.tax_basis_reconciliation(100,1,1,1.1)
        self.assertIsNone(m.rd_bridge(100,30,10,23,-5,None,20))


if __name__=='__main__':unittest.main()
