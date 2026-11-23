import sys
import unittest
from pathlib import Path

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_trace import traces


class CapTraceTests(unittest.TestCase):
    def test_pair_identity(self):
        t, z, x, u, a, v, b = s.symbols('t z x u a v b', real=True)
        D = z*z+(x-u)**2+(s.I*t-a)**2
        E = z*z+(x-v)**2+(s.I*t-b)**2
        q = s.Rational(3, 2)
        def gradients(V, h, j):
            return [-2*q*s.I*(s.I*t-j)/V, q/z-2*q*z/V, -2*q*(x-h)/V]
        U, V = gradients(D, u, a), gradients(E, v, b)
        dot = z*z*(-U[0]*V[0]+U[1]*V[1]+U[2]*V[2])
        self.assertEqual(s.factor(dot-q*q*(1-2*z*z*((u-v)**2+(a-b)**2)/(D*E))), 0)

    def test_zero_and_positive_heat(self):
        self.assertLess(max(abs(v) for v in traces((0., .2, .1), 0., source=12, order=1)), 1e-12)
        direct, paired = traces((0., .2, .1), .02, source=12, order=24)
        self.assertLess(abs(direct-paired), 1e-12)
        self.assertGreater(abs(direct), 1e-9)


if __name__ == '__main__':
    unittest.main()
