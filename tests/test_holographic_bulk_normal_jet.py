import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_normal_jet as jet


class NormalJetTests(unittest.TestCase):
    def test_scaled_e1(self):
        for x in (.1, 49., 51., 1000.):
            expected = quad(lambda t: np.exp(-t)/(x+t), 0, np.inf, epsabs=1e-13)[0]
            self.assertAlmostEqual(jet.scaled_e1(x)/expected, 1., delta=1e-11)

    def test_zero_metric_deformation(self):
        value, _ = jet.warped_dn(3., 0.)
        self.assertAlmostEqual(value, 3., delta=1e-9)

    def test_large_momentum_coefficient(self):
        r = 1e6
        expected = -(3+1/.04)/2
        self.assertAlmostEqual(r*(jet.born(r)-.5)/expected, 1., delta=2e-5)


if __name__ == '__main__':
    unittest.main()
