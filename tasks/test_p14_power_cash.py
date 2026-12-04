"""Financial timing and unknown-input invariants for finite cash windows."""
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
from p14_power_cash import cash_window, evaluate_complete_window


class CashWindowTests(unittest.TestCase):
    def test_two_year_cash_paid_at_year_end(self):
        w=cash_window(100,2,.10)
        self.assertAlmostEqual(evaluate_complete_window(w,[0,0],0,[0,0]),100/1.1+100/1.21)

    def test_terminal_value_is_discounted_once(self):
        w=cash_window(0,2,.10)
        self.assertAlmostEqual(evaluate_complete_window(w,[0,0],121,[0,0]),100)

    def test_assigned_receipt_is_not_reduced_by_operating_stress(self):
        w=cash_window(100,1,.10,True)
        self.assertAlmostEqual(evaluate_complete_window(w,[0],0,[100]),-30/1.1)

    def test_unknown_cash_and_terminal_do_not_become_zero(self):
        w=cash_window(100,2,.10)
        self.assertIsNone(evaluate_complete_window(w,None,0,[0,0]))
        self.assertIsNone(evaluate_complete_window(w,[0,0],None,[0,0]))
        self.assertIsNone(evaluate_complete_window(w,[0,None],0,[0,0]))
        self.assertIsNone(evaluate_complete_window(w,[0,0],0,None))

    def test_explicit_zero_rate_and_negative_cash(self):
        w=cash_window(-100,2,0)
        self.assertEqual(evaluate_complete_window(w,[0,0],0,[0,0]),-200)

    def test_schedule_length_must_match_window(self):
        with self.assertRaises(ValueError):
            evaluate_complete_window(cash_window(100,2,.10),[0],0,[0,0])

    def test_transfer_at_same_discount_is_value_neutral_before_costs(self):
        w=cash_window(0,2,.10)
        proceeds=750/1.1+750/1.21
        self.assertAlmostEqual(proceeds+evaluate_complete_window(w,[0,0],0,[750,750]),0)

    def test_invalid_inputs_are_rejected(self):
        for args in [(100,0,.10),(100,2,-.1),(math.inf,2,.1)]:
            with self.assertRaises(ValueError):
                cash_window(*args)


if __name__=='__main__':
    unittest.main()
