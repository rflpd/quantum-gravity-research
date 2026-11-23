import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from matched_gravity import (G, HBAR, I, X, Y, Z, density, energies, negativity,
                             probabilities, solve, support_bound, trace_distance)


class MatchedGravityTests(unittest.TestCase):
    def setUp(self):
        self.a = np.array([[-25e-6, 0, 0], [25e-6, 0, 0]])
        self.b = self.a + [200e-6, 0, 0]
        self.e, self.d = energies(1e-14, 1e-14, self.a, self.b)

    def test_analytic_matrix_and_separability(self):
        for time in (0, .1, 1, 10, 100):
            q, c, exact, theta = solve(self.e, time)
            np.testing.assert_allclose(q, exact, atol=1e-13, rtol=0)
            np.testing.assert_allclose(c, np.full(4, .5), atol=1e-13, rtol=0)
            self.assertAlmostEqual(negativity(density(q)), abs(np.sin(2*theta))/2, places=12)
            self.assertLess(negativity(density(c)), 1e-13)
            self.assertAlmostEqual(trace_distance(density(q), density(c)), abs(np.sin(theta)), places=12)

    def test_probabilities_and_independent_amplitudes(self):
        q, c, _, theta = solve(self.e, 1)
        for first in ("X", "Y", "Z"):
            for second in ("X", "Y", "Z"):
                for state in (q, c):
                    p = probabilities(density(state), first, second)
                    self.assertGreaterEqual(p.min(), -1e-14)
                    self.assertAlmostEqual(p.sum(), 1.)
        p = probabilities(density(q), "Y", "Z")
        np.testing.assert_allclose(p, (1 + np.array([1,-1,-1,1])*np.sin(2*theta))/4,
                                   atol=1e-14, rtol=0)
        np.testing.assert_allclose(probabilities(density(q), "Z", "Z"), .25)

    def test_zero_and_pure_local_energies(self):
        for e in (np.zeros((2,2)), HBAR*np.array([[1,2],[3,4]])):
            q, c, _, theta = solve(e, 1)
            self.assertAlmostEqual(theta, 0.)
            np.testing.assert_allclose(density(q), density(c), atol=1e-14)

    def test_local_phase_invariance(self):
        altered = self.e + HBAR*(np.array([.3, -.7])[:,None] + np.array([.2,.9])[None,:])
        q, _, _, theta = solve(self.e, 1)
        other, _, _, theta_other = solve(altered, 1)
        self.assertAlmostEqual(theta, theta_other)
        np.testing.assert_allclose(density(q), density(other), atol=1e-14)

    def test_witness_and_product_bound(self):
        q, _, _, theta = solve(self.e, 1)
        sign = np.sign(np.sin(2*theta))
        o = np.kron(X,X)+sign*(np.kron(Y,Z)+np.kron(Z,Y))
        self.assertAlmostEqual(np.trace(density(q)@o).real, 1+2*abs(np.sin(2*theta)))
        # The correlation matrix is orthogonal, so its largest singular value is 1.
        matrix = np.array([[1,0,0],[0,0,sign],[0,sign,0]])
        np.testing.assert_allclose(np.linalg.svd(matrix, compute_uv=False), 1)

    def test_support_bound_and_scaling(self):
        bound = support_bound(1e-14, 1e-14, self.d, 1e-9, 1)
        eps = bound["quantum_trace_distance_upper"]
        near = self.d.min()
        exact_worst = G*1e-28/HBAR*(1/(near-2e-9)-1/near)
        self.assertAlmostEqual(eps, exact_worst, delta=1e-14)
        self.assertEqual(support_bound(1e-14,1e-14,self.d,0,1)["quantum_trace_distance_upper"],0)
        self.assertEqual(support_bound(1e-14,1e-14,self.d,1e-9,0)["quantum_trace_distance_upper"],0)
        self.assertAlmostEqual(support_bound(1e-14,1e-14,self.d,1e-9,2)["quantum_trace_distance_upper"],2*eps)

    def test_geometry_units_and_mass_scaling(self):
        np.testing.assert_allclose(self.d, [[200e-6,250e-6],[150e-6,200e-6]])
        e, _ = energies(2e-14,1e-14,self.a,self.b)
        np.testing.assert_allclose(e,2*self.e,rtol=1e-14,atol=0)
        self.assertTrue(np.all(self.e < 0))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            solve(self.e,-1)
        with self.assertRaises(ValueError):
            energies(-1,1,self.a,self.b)
        with self.assertRaises(ValueError):
            energies(1,1,self.a,self.a)
        with self.assertRaises(ValueError):
            support_bound(1,1,self.d,self.d.min()/2,1)
        with self.assertRaises(ValueError):
            solve(np.full((2,2),np.nan),1)


if __name__ == "__main__":
    unittest.main()
