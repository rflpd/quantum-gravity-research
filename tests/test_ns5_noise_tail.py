from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_noise_tail as control


class NoiseTailTests(unittest.TestCase):
    def test_pair_measure(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_transform_even(self):
        frequencies = np.array([0., 3., 16., 160.])
        plus = control.transforms(frequencies, 192)
        minus = control.transforms(-frequencies, 192)
        np.testing.assert_allclose(plus, minus, atol=1e-14)
        self.assertAlmostEqual(plus[0][0], 1., places=12)

    def test_norms_positive_and_refined(self):
        first, second = control.norms(384), control.norms(512)
        for key in ('a0', 'a1', 'a4', 'M0', 'M2', 'Z'):
            self.assertGreater(second[key], 0)
            self.assertLess(control.parent.exterior.relative(first[key], second[key]), 1e-6)

    def test_panel_quadrature(self):
        x, w = control.panel_quadrature(160., 256., 24)
        self.assertAlmostEqual(float(w.sum()), 96., places=12)
        self.assertAlmostEqual(float(w@x), (256**2-160**2)/2, places=9)

    def test_two_channel_normalization(self):
        mode = control.radial_case((2., 8))
        self.assertLess(mode['flux_I_error'], 1e-8)
        self.assertLess(mode['flux_H_error'], 1e-8)
        density = control.exact_density(mode, mode, 64)
        self.assertGreater(density['total'], 0)
        self.assertAlmostEqual(density['HI'], density['IH'], places=12)

    def test_complex_profile_roundtrip(self):
        values = np.array([[1+2j, 3-4j], [.1j, 7]])
        np.testing.assert_array_equal(control.unpack(control.pack(values)), values)


if __name__ == '__main__':
    unittest.main()
