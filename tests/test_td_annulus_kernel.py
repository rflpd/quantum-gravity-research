import unittest
import numpy as np
from scipy.integrate import quad
from scipy.special import erfcx
from scripts.td_annulus_kernel import vertical_integral


class AnnulusControls(unittest.TestCase):
    def test_thin_limit(self):
        for q in (1e-5, .1, 1., 5.):
            self.assertAlmostEqual(vertical_integral(q, 0)/(np.pi*erfcx(q)/q), 1., places=13)

    def test_independent_vertical_quadrature(self):
        for q in (.2, 1., 3.):
            direct = 2*quad(lambda u: np.exp(-u*u)*np.sinc(u*.54/(2*np.pi))**2/(q*q+u*u), 0, 9)[0]
            self.assertAlmostEqual(vertical_integral(q, .54)/direct, 1., places=11)

    def test_half_duty_fourier_coefficient(self):
        n, m = 18, 54
        coefficient = sum(quad(lambda angle: np.cos(m*angle), 2*np.pi*j/n-np.pi/(2*n),
                               2*np.pi*j/n+np.pi/(2*n))[0] for j in range(n))/(2*np.pi)
        self.assertAlmostEqual(abs(coefficient), 1/(3*np.pi), places=12)
        self.assertTrue(set(range(18, 1501, 36)).isdisjoint(range(120, 1501, 240)))


if __name__ == '__main__':
    unittest.main()
