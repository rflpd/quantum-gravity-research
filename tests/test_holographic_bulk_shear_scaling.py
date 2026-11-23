import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_shear import profile


class ShearScalingTests(unittest.TestCase):
    def test_exact_finite_scaling(self):
        for filtered in (False, True):
            for s in (-.2, .15):
                actual = profile(.16, 32., 8192, .3, s, filtered)[0]
                scaled = np.exp(3*s)*profile(.16*np.exp(s), 32., 8192, .3,
                                             filtered=filtered)[0]
                self.assertAlmostEqual(actual/scaled, 1., delta=1e-12)

    def test_derivative_scaling(self):
        ell, step = .16, 1e-5
        base = profile(ell, 32., 8192, .3)
        width_derivative = (profile(ell*np.exp(step), 32., 8192, .3)[0]
                            -profile(ell*np.exp(-step), 32., 8192, .3)[0])/(2*step)
        self.assertAlmostEqual(base[3], 3*base[0]+width_derivative,
                               delta=1e-7)


if __name__ == '__main__':
    unittest.main()
