import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_heat_mode import position_kernel, fourier_kernel


class HeatModeTests(unittest.TestCase):
    def test_independent_fourier_integral(self):
        for p in ((.7, 1.1), (-1.3, .2), (0., 0.)):
            position = position_kernel((.2, -.1), (.05, -.3), p, .3)
            fourier = fourier_kernel((.2, -.1), (.05, -.3), p, .3)
            self.assertLess(abs(position-fourier), 1e-10)

    def test_translation_phase(self):
        x, b = np.array([.2, -.1]), np.array([.05, -.3])
        p, shift = np.array([.7, 1.1]), np.array([.3, -.2])
        value = position_kernel(x, b, p, .3)
        shifted = position_kernel(x+shift, b+shift, p, .3)
        self.assertLess(abs(shifted-np.exp(1j*(p@shift))*value), 1e-12)

    def test_uniform_weyl(self):
        u = np.array([.15, .2])
        ell = .3
        heat = np.exp(-(u@u)/(2*ell*ell))/(2*np.pi*ell*ell)
        expected = (2-(u@u)/(ell*ell))*heat
        self.assertAlmostEqual(position_kernel(u, (0., 0.), (0., 0.), ell).real,
                               expected, places=12)


if __name__ == '__main__':
    unittest.main()
