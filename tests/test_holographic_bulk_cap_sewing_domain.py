"""Spectral normalization of the gap-controlled join tangent."""
import unittest
import sympy as s


class SewingDomainTests(unittest.TestCase):
    def test_gap_trace_bound(self):
        r,d,M = s.symbols('r d M',positive=True)
        angle = s.symbols('angle',real=True)
        bound = 2*M/(2*s.pi)*s.integrate(s.cos(angle)**2,(angle,-s.pi/2,s.pi/2))*s.integrate(r*r*s.exp(-d*r),(r,0,s.oo))
        self.assertEqual(s.simplify(bound-M/d**3),0)


if __name__ == '__main__':
    unittest.main()
