import unittest
from us_equity_review import parse_history, parse_statistics, number, equity_dcf, required_growth

class ReviewParserTest(unittest.TestCase):
    def test_dcf_constant_growth_matches_perpetuity_and_reverse(self):
        self.assertAlmostEqual(equity_dcf(2,.03,.1,.03)['equityValue'],2*1.03/.07)
        value=equity_dcf(3,.12,.11,.025)['equityValue']
        self.assertAlmostEqual(required_growth(value,3,.11,.025),.12)
        with self.assertRaises(ValueError):equity_dcf(1,.05,.03,.03)
        with self.assertRaises(ValueError):equity_dcf(-1,.05,.1,.03)
    def test_window_prices_dividends_and_peak(self):
        text='''| Date | Open | High | Low | Close | Adj Close | Volume |
| Nov 20, 2026 | 78 | 82 | 77 | 80 | 80 | 1,000 |
| Oct 1, 2026 | 110 | 125 | 108 | 120 | 118 | 500 |
| Sep 22, 2026 | 99 | 101 | 98 | 100 | 95 | 200 |
| Oct 2, 2026 | 1 Dividend |'''
        x=parse_history(text)
        self.assertAlmostEqual(x['priceReturn'],-.2);self.assertAlmostEqual(x['adjustedReturn'],80/95-1)
        self.assertAlmostEqual(x['drawdownFromWindowPeak'],-1/3);self.assertEqual(x['windowPeakDate'],'2026-10-01')
        self.assertEqual(x['windowObservations'],3)
    def test_missing_end_and_conflict(self):
        x=parse_history('| Nov 19, 2026 | 1 | 1 | 1 | 1 | 1 | 0 |')
        self.assertIsNone(x['close']);self.assertIsNone(x['priceReturn']);self.assertFalse(x['completeWindow'])
        with self.assertRaises(ValueError):parse_history('| Nov 20, 2026 | 1 | 1 | 1 | 1 | 1 | 0 |\n| Nov 20, 2026 | 2 | 2 | 2 | 2 | 2 | 0 |')
    def test_statistics_boundaries_and_bad_response(self):
        x=parse_statistics('''Title: Example (ABC) Statistics
| Market Cap | 2.50B | 7B |
| Forward P/E | -- | 20 |
Most Recent Quarter (mrq)9/30/2026
Operating Cash Flow (ttm)-50M
Levered Free Cash Flow (ttm)--
Profit Margin-4.1%''')
        self.assertEqual(x['marketCap'],2.5e9);self.assertIsNone(x['forwardPE']);self.assertEqual(x['operatingCashTTM'],-50e6)
        self.assertIsNone(x['vendorLeveredFcfTTM']);self.assertEqual(x['mostRecentQuarter'],'2026-09-30')
        self.assertFalse(parse_statistics('captcha')['validStatistics']);self.assertIsNone(number('--'))
    def test_quote_fallback_does_not_use_after_hours_or_stale_day(self):
        text='NYSE - Delayed Quote•USD\n\n# nVent Electric plc (NVT)\n\n101.84-6.26(-5.79%)\n\nAt close: November 20 at 4:00:02 PM EST\n\n104.51+2.67(+2.62%)\n\nAfter hours: November 20 at 7:21:55 PM EST'
        self.assertEqual(parse_statistics(text)['regularClose'],101.84)
        self.assertIsNone(parse_statistics(text.replace('At close: November 20','At close: November 19'))['regularClose'])
        self.assertIsNone(parse_statistics(text.replace('Quote•USD','Quote•EUR'))['regularClose'])

if __name__=='__main__':unittest.main()
