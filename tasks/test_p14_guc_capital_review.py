import unittest
from decimal import Decimal as D
from p14_guc_capital_review import dated_close, issued_reference, move_claim


class CapitalAndMarketScopeTests(unittest.TestCase):
    def payload(self, rows):
        return dict(stat='OK', date='20261019', title='115年10月3443創意',
                    fields=['日期','收盤價'], data=rows)

    def test_observed_trade_date_overrides_request_metadata(self):
        with self.assertRaises(ValueError):
            dated_close(self.payload([['115/10/16','7,480']]),'2026-10-19','3443')
        self.assertEqual(dated_close(self.payload([['115/10/19','7,830']]),'2026-10-19','3443'), D('7830'))

    def test_duplicate_date_or_wrong_issuer_is_rejected(self):
        for payload in [self.payload([['115/10/19','7830'],['115/10/19','7480']]),
                        dict(self.payload([['115/10/19','7830']]), title='2330')]:
            with self.assertRaises(ValueError):
                dated_close(payload,'2026-10-19','3443')

    def test_missing_price_or_shares_does_not_become_zero(self):
        self.assertIsNone(issued_reference(None,134011911))
        self.assertIsNone(issued_reference(7830,None))
        self.assertEqual(issued_reference(7830,134011911),D('1049313.26313'))

    def test_invalid_share_unit_is_rejected(self):
        for shares in [0,-1,'134011911.5']:
            with self.assertRaises(ValueError):
                issued_reference(7830,shares)

    def test_claim_reclassification_preserves_total_equity_expression(self):
        result=move_claim('10100.085',20000,'151936.5267597822','3.510')
        old_u, new_u = D('53.510'),D('50')
        self.assertEqual(D('151936.5267597822')+D('10100.085')-D('20000')-old_u,
                         result['numerator']-new_u)
        self.assertIsNone(result['currentFairValue'])

    def test_unknown_claim_does_not_silently_preserve_old_capital(self):
        result=move_claim('10100.085',20000,'151936.5267597822',None)
        self.assertIsNone(result['knownBridge'])
        self.assertIsNone(result['numerator'])


if __name__ == '__main__':
    unittest.main()
