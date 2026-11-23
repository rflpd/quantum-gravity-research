from fractions import Fraction as F
import unittest

from scripts.boson_chirp_identity import derivatives, ratio


class ChirpIdentityTests(unittest.TestCase):
    def test_linear_identity(self):
        self.assertEqual(ratio(F(-7), F(0), F(5, 2), F(3)), F(3, 2))

    def test_quadratic_identity(self):
        for b in (F(-1, 3), F(0), F(2, 5)):
            a, u, tau = F(-7), F(5, 2), F(3)
            r = b/(a*u)
            self.assertEqual(ratio(a, b, u, tau),
                             F(3, 2)*(1-r*r/(1+3*r)**2))

    def test_redshift(self):
        d1, d2, d3 = derivatives(F(-7), F(1, 3), F(2), F(3))
        zfactor = F(7, 5)
        self.assertEqual((d1/zfactor**2)*(d3/zfactor**4)/(d2/zfactor**3)**2,
                         d1*d3/d2**2)

    def test_undefined_curvature(self):
        with self.assertRaises(ValueError):
            ratio(F(3), F(-1), F(1), F(1))


if __name__ == '__main__':
    unittest.main()
