import unittest

from p14_guc_liquidity import allocate_gross, interrupted_receipts_budget, stress_lease_cash, usd_million_to_ntd_million


class GucLiquidityTests(unittest.TestCase):
    def test_million_dollar_units_and_rate_direction(self):
        self.assertEqual(usd_million_to_ntd_million(25,'31.85'),796.25)
        self.assertEqual(usd_million_to_ntd_million(0,32),0)
        self.assertIsNone(usd_million_to_ntd_million(25,None))

    def test_gross_allocation_restores_da_and_holds_original_net_once(self):
        row=allocate_gross(50,10,20,2,5,8,1,4,licence_deducted_in_capital=False)
        self.assertEqual(row['totalGrossFunding'],60)
        self.assertEqual(row['otherGrossCashInvestment'],20)
        self.assertEqual(100+10-sum(row[k] for k in ['retainedCashIncrease','newROUBudget','licencePayment','packagingDepositPayment','minimumAgreementPayment','constructionPayment','otherGrossCashInvestment']),50)

    def test_operating_licence_payments_not_also_capital_debt(self):
        with self.assertRaises(ValueError):
            allocate_gross(50,10,20,2,5,8,1,4,licence_deducted_in_capital=True)

    def test_concentration_adds_remaining_fraction_not_all_payment_again(self):
        result=interrupted_receipts_budget(100,20,10,10,4,20,5,fraction='.25')
        self.assertEqual(result['cashPlanningAnnualFunding'],84)
        self.assertEqual(result['averageQuarter'],21)
        self.assertEqual(result['concentrationPremium'],15)
        self.assertEqual(result['requiredResearchEnvelope'],41)

    def test_noncash_lease_and_cash_payment_are_distinct_classifications(self):
        result=interrupted_receipts_budget(100,20,10,3,4,20,5,fraction='.25')
        self.assertEqual(result['cashPlanningAnnualFunding'],77)
        stress=stress_lease_cash(-10,10,3,4,5,30)
        self.assertEqual(stress['cashChange'],-12)
        self.assertEqual(stress['endingReserve'],18)

    def test_refund_alternative_replaces_smaller_funding_shock(self):
        normal=stress_lease_cash(-10,2,2,1,5,30)
        refund=stress_lease_cash(-10,2,2,1,25,30)
        self.assertEqual(normal['endingReserve'],14)
        self.assertEqual(refund['endingReserve'],-6)
        self.assertEqual(normal['endingReserve']-refund['endingReserve'],20)
        self.assertFalse(refund['actualSolvencyVerified'])

    def test_unknown_payment_or_customer_gap_not_zero(self):
        self.assertIsNone(allocate_gross(50,10,20,2,None,8,1,4,licence_deducted_in_capital=False))
        self.assertIsNone(interrupted_receipts_budget(100,20,10,10,4,20,None,fraction='.25'))
        self.assertIsNone(stress_lease_cash(-10,2,2,1,None,30))

    def test_invalid_budgets_and_currency_inputs_rejected(self):
        for value in [True,'bad',float('nan'),float('inf'),-1]:
            with self.subTest(value=value),self.assertRaises(ValueError):
                usd_million_to_ntd_million(value,32)
        with self.assertRaises(ValueError):
            allocate_gross(5,1,4,2,1,1,1,1,licence_deducted_in_capital=False)
        with self.assertRaises(ValueError):
            interrupted_receipts_budget(100,20,10,10,4,20,5,fraction=0)


if __name__=='__main__':
    unittest.main()
