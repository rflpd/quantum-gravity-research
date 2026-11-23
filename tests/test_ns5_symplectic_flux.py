from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_symplectic_flux as audit


class NS5SymplecticTests(unittest.TestCase):
    def test_variational_identities(self):
        self.assertTrue(audit.symbolic()['all_zero'])

    def test_canonical_pairs(self):
        norm = audit.normalization()
        target = np.kron(np.eye(2), [[0, 1], [-1, 0]])
        np.testing.assert_allclose(norm['normalized'], target, atol=1e-13)
        self.assertTrue(all(value > 0 for value in norm['integrals']))

    def test_isotropic_cross_leg_inputs(self):
        self.assertEqual(audit.linear_case(48)['cross_leg_initial'], 0)

    def test_gram_flux_antisymmetry(self):
        x = np.linspace(1, 2, 31)
        modes = np.column_stack((x**2, x**3, np.sin(x)))
        matrix = audit.gram_flux(modes, x, 1/30)
        np.testing.assert_allclose(matrix, -matrix.T, atol=1e-13)
        np.testing.assert_allclose(np.diag(matrix), 0, atol=1e-13)

    def test_full_current_antisymmetry(self):
        rng = np.random.default_rng(924)
        background, first, second = rng.normal(size=(3, 41, 3))
        forward = audit.edge_current(background, first, second, .01)
        reverse = audit.edge_current(background, second, first, .01)
        for key in forward:
            self.assertAlmostEqual(forward[key], -reverse[key], places=12)
        self.assertEqual(audit.edge_current(background, first, first, .01)['total'], 0)

    def test_full_current_matches_fixed_vacuum_limit(self):
        grid = np.linspace(0, .5, 97)
        x, y, _, _ = audit.pulse.vacuum(grid, .5)
        background = np.column_stack((x, y, np.zeros_like(x)))
        f, g = audit.paired_profiles(grid)
        first, second = np.zeros_like(background), np.zeros_like(background)
        first[:, 2], second[:, 2] = f, g
        full = audit.edge_current(background, first, second, .5/96)
        gram = audit.gram_flux(np.column_stack((f, g)), x, .5/96)
        self.assertAlmostEqual(full['total'], gram[0, 1], places=13)
        self.assertEqual(full['gravity'], 0)

    def test_linear_flux_refines(self):
        coarse, fine = audit.linear_case(64), audit.linear_case(128)
        self.assertLess(fine['future_error'], coarse['future_error'])


if __name__ == '__main__':
    unittest.main()
