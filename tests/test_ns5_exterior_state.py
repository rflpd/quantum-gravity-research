from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.linalg import eigh_tridiagonal

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_exterior_state as control


class ExteriorStateTests(unittest.TestCase):
    def test_symbolic_action_map_zero_modes(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_potential_limits(self):
        np.testing.assert_allclose(control.potential(np.array([-100., 0., 100.])), [0, .75, 1], atol=1e-14)

    def test_coordinate_dilaton(self):
        u, v = np.meshgrid(np.linspace(0, .5, 11), np.linspace(0, .5, 11))
        _, x, X = control.coordinates(u, v)
        np.testing.assert_allclose(X, control.parent.cubic.base.vacuum(u, v)[0], atol=1e-14)
        np.testing.assert_allclose(X, 1+np.exp(2*x), atol=1e-14)

    def test_receiver_normalization(self):
        for order in (48, 64):
            self.assertLess(abs(control.receiver_quadrature(order)['constant']-1), 1e-9)

    def test_free_massive_box_normalization(self):
        # Analytic Dirichlet sine modes detect a missing dx or factor of two.
        B, dx = 2., .02
        x = np.linspace(-B, B, 201)[1:-1]
        eigenvalues, vectors = eigh_tridiagonal(np.full(199, 2/dx**2+1), np.full(198, -1/dx**2))
        omega = np.sqrt(eigenvalues)
        actual = control.box_receiver(x, omega, vectors, 64)['variance']
        modes = np.arange(1, 200)
        q = control.receiver_quadrature(64)
        expected = 0.
        for i, n in enumerate(modes):
            normalized = np.sin((x+B)*np.pi*n/(2*B))/np.sqrt(B)
            profile = np.interp(q['x'], x, normalized)
            overlap = np.sum(q['weights']*profile*np.exp(-1j*omega[i]*q['t'])/np.sqrt(q['X']))
            expected += abs(overlap)**2/(2*omega[i])
        self.assertLess(abs(actual-expected), 1e-12)

    def test_subgap_reflection_and_ir(self):
        q = control.receiver_quadrature(64)
        analytic = np.sum(q['weights']*np.logaddexp(0, -2*q['x']))**2/(4*np.pi)
        actual = control.subgap_case((1/128, 12))
        self.assertLess(abs(actual['reflection_probability']-1), 1e-12)
        self.assertLess(control.relative(actual['density_over_E'], analytic), .002)

    def test_subgap_jacobian(self):
        E, weights = control.subgap_nodes(48)
        self.assertAlmostEqual(float(weights.sum()), 1., places=13)
        self.assertAlmostEqual(float(weights@E), .5, places=13)

    def test_subgap_outside_domain_rejected(self):
        for E in (0., 1., 2.):
            with self.assertRaises(ValueError):
                control.subgap_mode(E, 12, np.array([0.]))


if __name__ == '__main__':
    unittest.main()
