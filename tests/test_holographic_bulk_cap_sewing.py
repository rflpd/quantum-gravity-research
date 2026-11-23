import sys
from pathlib import Path
import unittest
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_sewing import oscillator


class CapSewingTests(unittest.TestCase):
    def test_conditional_mean_is_required(self):
        row = oscillator(.7)
        self.assertLess(row['inverse_difference_error'],1e-7)
        self.assertLess(row['tangent_error'],1e-12)
        self.assertGreater(row['omitted_mean_error'],1e-3)

    def test_ket_bra_covariance_factor(self):
        omega,Q,t = s.symbols('omega Q t',positive=True)
        variance = 1/(2*(omega+s.sqrt(2)*t*Q))
        C = 1/(2*omega)
        self.assertEqual(s.simplify(s.diff(variance,t).subs(t,0)+2*s.sqrt(2)*C*Q*C),0)


if __name__ == '__main__':
    unittest.main()
