import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_shear as shear


class ShearTests(unittest.TestCase):
    def test_transverse_moment_derivative(self):
        for a in (.1, 1., 5.):
            step = 1e-5
            splus = shear.source.transverse(np.array([a*np.exp(step)]), .16)[0][0]
            sminus = shear.source.transverse(np.array([a*np.exp(-step)]), .16)[0][0]
            y = shear.source.transverse(np.array([a]), .16)[1][0]
            self.assertAlmostEqual((splus-sminus)/(2*step), y, delta=1e-7)

    def test_momentum_jacobian(self):
        ell, mode, s = .16, .7, .2
        direct = quad(lambda k: np.exp(-ell**2*np.exp(-2*s)*k*k)
            *np.sqrt(np.exp(-2*s)*k*k+np.exp(2*s)*mode*mode)/np.pi,
            0., np.inf, epsabs=1e-10)[0]
        reduced = np.exp(s)*shear.source.transverse(np.array([np.exp(s)*mode]), ell)[0][0]
        self.assertAlmostEqual(direct, reduced, delta=1e-9)

    def test_profile_derivative(self):
        base = shear.profile(.16, 32., 8192, .3)
        step = .0005
        fd = (shear.profile(.16, 32., 8192, .3, step)[0]
              -shear.profile(.16, 32., 8192, .3, -step)[0])/(2*step)
        self.assertLess(abs(fd-base[3])/base[0], 1e-5)

    def test_odd_grid_rejected(self):
        with self.assertRaises(ValueError):
            shear.profile(.16, 32., 8191, .3)


if __name__ == '__main__':
    unittest.main()
