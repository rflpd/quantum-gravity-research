from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.special import roots_legendre

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_observer_reconstruction import inverse


class ObserverInverseTest(unittest.TestCase):
    def test_constant_spectrum(self):
        omega, weights = roots_legendre(128)
        time = np.array([0., .5, 5., 100.])
        z = np.ones((128, 3), dtype=complex)
        result = inverse(omega, weights, z, np.ones(128), time)
        expected = 2*np.sinc(time/np.pi)
        np.testing.assert_allclose(result, np.tile(expected, (3, 1)), atol=1e-12)

    def test_observer_factor_and_linearity(self):
        omega = np.array([-.7, .2, 1.])
        weights = np.array([.2, .3, .5])
        z = np.array([[1+2j, 3, 2], [2, 4j, 3], [1, 2, 4j]])
        time = np.array([0., 3., 12.])
        factor = np.array([.4, .3, .2])/np.sqrt(2*np.pi)
        expected = sum(weights[i]*factor[i]*z[i, :, None]
                       * np.exp(-1j*omega[i]*time) for i in range(3))
        np.testing.assert_allclose(inverse(omega, weights, z, factor, time), expected, atol=1e-14)


if __name__ == '__main__':
    unittest.main()
