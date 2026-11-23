import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.linalg import expm, expm_frechet

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_nonuniform_trace as subject


class NonuniformTraceTests(unittest.TestCase):
    def test_divided_difference(self):
        ell = .16
        energies = np.array([0., .7, 2.])
        perturbation = np.array([[.3, .2, -.1], [.2, -.2, .4], [-.1, .4, .1]])
        _, expected = expm_frechet(-np.diag(energies)/2, perturbation)
        value = subject.divided(energies[:, None], energies[None, :], ell)*2/ell**2*perturbation
        np.testing.assert_allclose(value, expected, rtol=1e-13, atol=1e-14)

    def test_uniform_transverse(self):
        ky = np.array([0., .2, 2., 20.])
        s, y = subject.source.transverse(ky, .16)
        kernels = subject.transverse(ky, .16, 0., .04, 144)
        np.testing.assert_allclose(kernels[0], 2*s-y, rtol=1e-6)
        np.testing.assert_allclose(kernels[1], 2*s, rtol=1e-6)
        np.testing.assert_allclose(kernels[2], -s, rtol=1e-6)
        np.testing.assert_allclose(kernels[3], 0., atol=1e-10)

    def test_heat_derivative_direct_matrix(self):
        modes = np.arange(-3, 4.)
        squared = modes*modes+.7**2
        omega = (abs(modes[:, None]-modes[None, :]) == 1)/2
        a = .16**2/2
        delta_lap = (squared[:, None]+squared[None, :])*omega
        predicted = expm_frechet(-a*np.diag(squared), a*delta_lap, compute_expm=False)
        step = 1e-5
        actual = (expm(a*(-np.diag(squared)+step*delta_lap))-expm(a*(-np.diag(squared)-step*delta_lap)))/(2*step)
        np.testing.assert_allclose(actual, predicted, atol=1e-10, rtol=1e-8)


if __name__ == '__main__':
    unittest.main()
