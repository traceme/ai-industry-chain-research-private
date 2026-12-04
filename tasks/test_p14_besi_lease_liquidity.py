from decimal import Decimal as D
import unittest

from p14_besi_lease_liquidity import allocate_net_budget, cash_usage_budget, reserve_from_bridge, forward_funding_usage


class LeaseLiquidityTests(unittest.TestCase):
    def test_net_budget_allocates_changes_and_preserves_cash(self):
        row=allocate_net_budget(100,110,20,'.02',10,100)
        self.assertEqual(row['netLeaseCapital'],D('.2'))
        self.assertEqual(row['increaseInRequiredCash'],1)
        self.assertEqual(row['otherNetInvestment'],D('18.8'))
        self.assertEqual(50-sum(row[k] for k in ['netLeaseCapital','increaseInRequiredCash','otherNetInvestment']),30)

    def test_zero_growth_does_not_recharge_initial_cash_or_lease_stock(self):
        row=allocate_net_budget(100,100,5,'.02',10,100)
        self.assertEqual(row['netLeaseCapital'],0)
        self.assertEqual(row['increaseInRequiredCash'],0)
        self.assertEqual(row['otherNetInvestment'],5)

    def test_contraction_can_release_existing_capacity_and_cash(self):
        row=allocate_net_budget(100,90,5,'.02',10,100)
        self.assertEqual(row['netLeaseCapital'],D('-.2'))
        self.assertEqual(row['increaseInRequiredCash'],-1)
        self.assertEqual(row['otherNetInvestment'],D('6.2'))

    def test_insufficient_budget_cannot_silently_invent_other_asset_release(self):
        with self.assertRaises(ValueError):allocate_net_budget(100,110,1,'.02',10,100)
        with self.assertRaises(ValueError):allocate_net_budget(650,715,95,23,110,650)

    def test_liquidity_proxy_removes_non_cash_costs_only_for_cash_use(self):
        self.assertEqual(cash_usage_budget(100,'.6',10,10,2,5,3,4,6),64)
        self.assertIsNone(cash_usage_budget(100,'.6',10,10,None,5,3,4,6))

    def test_unknown_reserve_and_investment_are_not_zero(self):
        self.assertIsNone(reserve_from_bridge(100,None))
        self.assertIsNone(allocate_net_budget(100,110,None,'.02',10,100))

    def test_initial_cash_reserve_moves_capital_euro_for_euro(self):
        self.assertEqual(reserve_from_bridge(100,10),90)
        self.assertEqual(reserve_from_bridge(100,11),89)
        self.assertEqual(reserve_from_bridge(-100,10),-110)

    def test_full_forward_funding_includes_investment_and_scenario_tax_once(self):
        self.assertEqual(forward_funding_usage(100,20,10,3),87)
        self.assertEqual(forward_funding_usage(100,20,15,3),92)
        self.assertEqual(forward_funding_usage(100,18,10,3),89)
        self.assertIsNone(forward_funding_usage(100,None,10,3))

    def test_invalid_amounts_and_dimensions_are_rejected(self):
        for bad in [True,'NaN','Infinity','bad']:
            with self.subTest(bad=bad),self.assertRaises(ValueError):reserve_from_bridge(100,bad)
        with self.assertRaises(ValueError):allocate_net_budget(0,110,20,'.02',10,100)
        with self.assertRaises(ValueError):reserve_from_bridge(100,-1)
        with self.assertRaises(ValueError):cash_usage_budget(100,'1.1',10,10,2,5,3,4,6)
        with self.assertRaises(ValueError):cash_usage_budget(100,'.6',10,10,2,5,3,-4,6)


if __name__ == '__main__':
    unittest.main()
