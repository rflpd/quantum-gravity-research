from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_geometric_noise as control


class GeometricNoiseTests(unittest.TestCase):
    def test_symbolic_geometry_and_ward(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_bump_support(self):
        np.testing.assert_allclose(control.bump(np.array([-2, -1, 0, 1, 2])), [0, 0, 1, 0, 0])

    def test_fourier_normalization_and_evenness(self):
        omega = np.array([0., .3, 2., 50.])
        np.testing.assert_allclose(control.fourier(omega, 192), control.fourier(-omega, 192), atol=1e-14)
        self.assertAlmostEqual(control.fourier(omega, 192)[0], 1., places=12)

    def test_transform_interpolation(self):
        _, checks = control.temporal_table(800.)
        self.assertLess(checks['interpolation_error'], 1e-9)
        self.assertLess(checks['temporal_order_error'], 1e-9)

    def test_pair_counting_and_direct_wick(self):
        grid, omega, vectors = control.eigensystem(2, .04)
        mask = omega <= 4
        modes = control.mode_profiles(grid, omega[mask], vectors[:, mask], 12)
        pair = control.pair_sum(omega[mask], modes, lambda sums: control.fourier(sums, 12))
        wick = control.direct_wick(omega[mask], modes, 12)
        for first, second in zip(pair['correlations'], wick['correlations']):
            self.assertLess(abs(complex(first['real']-second['real'], first['imag']-second['imag'])), 1e-10*pair['variance'])
        self.assertAlmostEqual(sum(pair['subgap_mode_counts']), pair['variance'], places=11)
        self.assertLessEqual(abs(complex(pair['correlations'][1]['real'], pair['correlations'][1]['imag'])), pair['variance'])

    def test_uniform_normalization_scales(self):
        grid, omega, vectors = control.eigensystem(2, .04)
        mask = omega <= 4
        modes = control.mode_profiles(grid, omega[mask], vectors[:, mask], 12)
        reference = control.pair_sum(omega[mask], modes, lambda sums: control.fourier(sums, 12))
        modes['h'] *= 2
        modes['hx'] *= 2
        scaled = control.pair_sum(omega[mask], modes, lambda sums: control.fourier(sums, 12))
        self.assertAlmostEqual(scaled['variance']/reference['variance'], 16., places=12)


if __name__ == '__main__':
    unittest.main()
