"""Constants in the ordinary-Fourier candidate's inner-charge bound."""
import unittest
import sympy as s


class DirichletChargeTests(unittest.TestCase):
    def test_remainder_envelope_integral(self):
        p,r,z = s.symbols('p r z',positive=True)
        integrand = 4*s.pi*r*s.exp(-z*(p/2+r))*(z*(p+2*r)+1)/(2*s.pi)**3
        result = s.integrate(s.integrate(integrand,(p,0,s.oo)),(r,0,s.oo))
        self.assertEqual(s.simplify(result-7/(s.pi**2*z**3)),0)

    def test_spatial_exhaustion_bound(self):
        x,L = s.symbols('x L',positive=True)
        f = s.exp(-x*x/(2*L*L))
        second = s.diff(f,x,2)
        norm = 2*(-s.integrate(second,(x,0,L))+s.integrate(second,(x,L,s.oo)))
        self.assertEqual(s.simplify(norm-4*s.exp(-s.Rational(1,2))/L),0)


if __name__ == '__main__':
    unittest.main()
