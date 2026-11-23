import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.special import eval_jacobi

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_initial_commutator as comm


class InitialCommutatorTests(unittest.TestCase):
    def test_source_coordinate_weight(self):
        s, b, eps = 1., 2., 1e-6
        t, phi, omega = comm.boundary_map(s, b)
        jac = np.column_stack(((np.array(comm.boundary_map(s+eps, b)[:2])
                               -comm.boundary_map(s-eps, b)[:2])/(2*eps),
                              (np.array(comm.boundary_map(s, b+eps)[:2])
                               -comm.boundary_map(s, b-eps)[:2])/(2*eps)))
        self.assertAlmostEqual(np.linalg.det(jac), omega**(-2), places=9)
        self.assertAlmostEqual(omega**(-3)/(2*np.cos(t))**3, (1+b*b-s*s)**(-3), places=14)

    def test_density_support(self):
        np.testing.assert_array_equal(comm.source_density(np.array([-.1, 0., 1., 2.]), 64), np.zeros(4))
        self.assertGreater(comm.source_density(np.array([.5]), 64)[0], 0.)

    def test_jacobi_recurrence(self):
        r = .8
        basis = comm.radial_basis(r, 32)
        x, a = (1-r*r)/(1+r*r), 1+r*r
        for k in (0, 1, 3, 8, 16, 32):
            expected = (-1.)**k*(k+1)*(k+2)/2*a**(-1.5)*eval_jacobi(k, 0, 2, x)
            self.assertAlmostEqual(float(basis[0][k]), expected, places=10)

    def test_independent_pair_shell_stress(self):
        for k in (0, 1, 3, 8):
            self.assertLess(comm.shell_control(k)['relative_error'], 1e-12)

    def test_initial_time_derivative(self):
        coeff = np.exp(-np.arange(33)/3)*(1+.3j)
        eps, r = 1e-6, .8
        j = comm.scalar_jet(r, coeff)
        finite = (comm.scalar_jet(r, coeff, eps)[0, 0]-comm.scalar_jet(r, coeff, -eps)[0, 0])/(2*eps)
        self.assertLess(comm.relative(finite, j[1, 0]), 1e-8)

    def test_polynomial_lapse_quadrature(self):
        coarse, fine = comm.lapse_modes(.8, 32, 64), comm.lapse_modes(.8, 32, 96)
        self.assertLess(comm.relative(coarse, fine), 1e-10)

    def test_exact_prearrival_zero(self):
        np.testing.assert_array_equal(comm.exact_initial(.2, 64, 64), np.zeros(11))

    def test_guards(self):
        with self.assertRaises(ValueError):
            comm.moments(64, 64)
        with self.assertRaises(ValueError):
            comm.radial_basis(0., 4)
        with self.assertRaises(ValueError):
            comm.source_density(np.array([np.nan]), 64)


if __name__ == '__main__':
    unittest.main()
