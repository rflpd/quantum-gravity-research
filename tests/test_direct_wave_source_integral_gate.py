from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_source_integral_gate import window


class SourceWindowTest(unittest.TestCase):
    def test_support_and_plateau(self):
        np.testing.assert_array_equal(window(np.array([0., 60., 100., 100.]),
                                             np.array([0., 0., -20., -75.])), [0., 1., 1., 0.])

    def test_polynomial_convention(self):
        x = np.linspace(0, 1, 31)
        expected = 35*x**4-84*x**5+70*x**6-20*x**7
        np.testing.assert_allclose(window(x*60, np.zeros_like(x)), expected, atol=2e-14)


if __name__ == '__main__':
    unittest.main()
