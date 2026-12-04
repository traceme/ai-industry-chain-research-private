import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('project_cash', Path(__file__).with_name('p14_project_cash.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class ProjectCashTests(unittest.TestCase):
    def test_stub_uses_observation_date_not_one_year(self):
        w = m.payment_window('2026-08-31', [('2027-05-31',100)], .10)
        self.assertAlmostEqual(w['rows'][0]['years'], 273/365)
        self.assertAlmostEqual(w['selectedContractPaymentPV'], 100/1.1**(273/365))

    def test_calendar_delay_preserves_nominal_and_end_of_month(self):
        a = m.payment_window('2026-08-31', [('2027-05-31',100)], .10)
        b = m.payment_window('2026-08-31', [('2027-05-31',100)], .10, 6)
        self.assertEqual(b['rows'][0]['assumedReceiptDate'], '2027-11-30')
        self.assertEqual(a['nominalSelectedBuckets'], b['nominalSelectedBuckets'])
        self.assertGreater(a['selectedContractPaymentPV'], b['selectedContractPaymentPV'])
        self.assertIsNone(b['tailPaymentPV'])

    def test_unknown_necessary_cost_prevents_cash_result(self):
        rows = m.normalized_periods(0)
        rows[2]['construction'] = None
        self.assertIsNone(m.cash_budget(20,rows))
        self.assertIsNone(m.cash_budget(None,m.normalized_periods(0)))

    def test_unfunded_gap_is_not_silent_borrowing_or_common_cash(self):
        r = m.cash_budget(20,m.normalized_periods(1))
        self.assertFalse(r['fundingSatisfied'])
        self.assertEqual(r['peakPreInjectionDeficit'],13)
        self.assertEqual(r['assumedAdditionalSponsorEquity'],0)
        self.assertIsNone(r['sponsorNetCashOverBudget'])
        self.assertTrue(all(p['sponsorDistribution']==0 for p in r['rows'][2:]))

    def test_explicit_equity_injection_is_subtracted_from_sponsor_cash(self):
        r = m.cash_budget(20,m.normalized_periods(1),True)
        self.assertEqual(r['assumedAdditionalSponsorEquity'],13)
        self.assertEqual(sum(p['sponsorDistribution'] for p in r['rows']),42)
        self.assertEqual(r['sponsorNetCashOverBudget'],29)
        self.assertIsNone(r['equityValue'])

    def test_each_period_conserves_cash(self):
        for delay in [0,1,2]:
            result = m.cash_budget(20,m.normalized_periods(delay),True)
            for p in result['rows']:
                incoming = p['openingCash']+p['rent']+p['otherReceipts']+p['debtDraw']+p['sponsorContribution']+p['assumedAdditionalSponsorEquity']
                outgoing = sum(p[k] for k in ['operatingCosts','construction','tax','debtService','reserveAddition','preferredCash','sponsorDistribution','closingCash'])
                self.assertAlmostEqual(incoming,outgoing)

    def test_distribution_restriction_retains_cash(self):
        rows = m.normalized_periods(0)
        for p in rows:
            p['sponsorDistributionCap']=0
        r=m.cash_budget(20,rows)
        self.assertEqual(r['sponsorNetCashOverBudget'],0)
        self.assertEqual(r['closingCash'],54)

    def test_preferred_component_not_simple_interest_or_full_redemption(self):
        self.assertEqual(m.semiannual_component(100,.1275,1),106.375)
        self.assertAlmostEqual(m.semiannual_component(100,.1275,2),113.15640625)
        self.assertGreater(m.semiannual_component(100,.1275,2),112.75)

    def test_invalid_timing_and_cash_inputs(self):
        with self.assertRaises(ValueError):
            m.payment_window('2026-08-31',[('2026-08-31',100)],.1)
        with self.assertRaises(ValueError):
            m.payment_window('2026-08-31',[('2027-05-31',100)],.1,1.5)
        with self.assertRaises(ValueError):
            m.cash_budget(20,[dict(m.normalized_periods(0)[0], debtDraw=-1)])
        with self.assertRaises(ValueError):
            m.semiannual_component(100,.1275,.5)


if __name__=='__main__':
    unittest.main()
