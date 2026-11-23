import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_outer_heat_limit as limit


class OuterHeatLimitTests(unittest.TestCase):
    def test_independent_loop(self):
        np.testing.assert_allclose(limit.elliptic(1.,.04),limit.polar(1.,.04),rtol=1e-7)

    def test_scaling(self):
        np.testing.assert_allclose(limit.elliptic(2.,.03),2*limit.elliptic(1.,.06),rtol=1e-13)

    def test_asymptotic_coefficients(self):
        np.testing.assert_allclose(limit.elliptic(1.,1e-6),limit.PREDICTION,rtol=2e-6)


if __name__=='__main__':
    unittest.main()
