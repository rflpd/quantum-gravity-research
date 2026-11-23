import unittest
import numpy as np
from scripts.pta_conditional_baseline import evaluate, log_rms, quantiles


class ConditionalBaselineTests(unittest.TestCase):
    def test_strain_conversion(self):
        f = np.arange(1, 15) * 1.976826457568005e-9
        a, g = np.array([-15.0]), np.array([13 / 3])
        h = 10**a[:, None] * (f * 365.25 * 86400)**((3 - g[:, None]) / 2)
        expected = h**2 / (12 * np.pi**2 * f**3 / f[0])
        np.testing.assert_allclose(10**(2 * log_rms(a, g, f)), expected, rtol=1e-13)

    def test_lookup_and_support(self):
        grid = np.linspace(-9, -4, 11)
        density = np.arange(22).reshape(2, 11).astype(float)
        values = evaluate(np.array([[-8.5, -8], [-20, -20], [-3, -8]]), grid, density)
        np.testing.assert_allclose(values[:2], [14 + 2*np.log(.5), 11 + 2*np.log(.5)])
        self.assertTrue(np.isneginf(values[2]))

    def test_uniform_quantiles(self):
        axis = (np.arange(1000) + .5) / 1000
        np.testing.assert_allclose(quantiles(axis, np.ones(1000)/1000), [.05,.5,.95])


if __name__ == '__main__':
    unittest.main()
