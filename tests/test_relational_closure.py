import itertools
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import relational_closure as r


class RelationalClosureTests(unittest.TestCase):
    def test_states_and_marginals(self):
        for eta in r.ETAS:
            rho = r.state(eta)
            self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(), -r.TOL)
            np.testing.assert_allclose(np.trace(rho), 1, atol=r.TOL)
            np.testing.assert_allclose(rho, rho.conj().T, atol=r.TOL)
            for pair in r.PAIRS:
                np.testing.assert_allclose(r.marginal(rho, pair),
                                           np.diag([.5, 0, 0, .5]), atol=r.TOL)

    def test_completion_sees_only_identical_inputs(self):
        for eta in r.ETAS:
            data = {pair: r.marginal(r.state(eta), pair) for pair in r.PAIRS}
            np.testing.assert_array_equal(r.completion(data), r.state(0))
            self.assertLessEqual(r.entropy(r.state(eta)), r.entropy(r.completion(data)) + r.TOL)
        with self.assertRaises(ValueError):
            r.completion({pair: np.eye(4) / 4 for pair in r.PAIRS})
        with self.assertRaises(ValueError):
            r.completion({})

    def test_commutators_and_heisenberg_solution(self):
        np.testing.assert_allclose(r.A @ r.O - r.O @ r.A, -2j * r.B, atol=r.TOL)
        np.testing.assert_allclose(r.A @ r.B - r.B @ r.A, 2j * r.O, atol=r.TOL)
        for tau in r.TIMES:
            u = expm(-1j * tau * r.A)
            np.testing.assert_allclose(u.conj().T @ r.O @ u,
                np.cos(2*tau)*r.O + np.sin(2*tau)*r.B, atol=r.TOL)

    def test_all_frozen_probabilities(self):
        for eta, tau in itertools.product(r.ETAS, r.TIMES):
            rho = r.evolve(r.state(eta), tau)
            self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(), -r.TOL)
            p = r.probabilities(rho)
            np.testing.assert_allclose(p, r.analytic(eta, tau), atol=r.TOL)
            self.assertAlmostEqual(p.sum(), 1)
            np.testing.assert_allclose(r.marginal(rho, (2,)), r.I/2, atol=r.TOL)

    def test_endpoint_distinguishability_and_prediction_bound(self):
        tau = np.pi/4
        p, q = [r.probabilities(r.evolve(r.state(eta), tau)) for eta in (-1, 1)]
        self.assertAlmostEqual(np.sum(abs(p-q))/2, 1)
        for distribution in (p, q):
            self.assertAlmostEqual(np.sum(abs(distribution-.25))/2, .5)

    def test_composition_and_no_postselection(self):
        u = expm(-1j * np.pi/8 * r.A)
        np.testing.assert_allclose(u @ u, expm(-1j*np.pi/4*r.A), atol=r.TOL)
        np.testing.assert_allclose(u.conj().T @ u, np.eye(8), atol=r.TOL)
        np.testing.assert_allclose(sum(r.PROJECTORS), np.eye(8), atol=r.TOL)

    def test_simultaneous_relabelling(self):
        rho = r.state(1)
        u = expm(-1j*np.pi/4*r.A)
        baseline = r.probabilities(u @ rho @ u.conj().T)
        for order in itertools.permutations(range(3)):
            axes = order + tuple(k+3 for k in order)
            def permute(matrix):
                return matrix.reshape((2,)*6).transpose(axes).reshape(8, 8)
            up = expm(-1j*np.pi/4*permute(r.A))
            evolved = up @ permute(rho) @ up.conj().T
            p = [np.trace(evolved @ permute(projector)).real for projector in r.PROJECTORS]
            np.testing.assert_allclose(p, baseline, atol=r.TOL)

    def test_invalid_inputs(self):
        for eta in (1.1, -1.1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                r.state(eta)
        with self.assertRaises(ValueError):
            r.marginal(r.state(0), (1, 1))


if __name__ == "__main__":
    unittest.main()
