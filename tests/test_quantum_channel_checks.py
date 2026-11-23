import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from quantum_channel_checks import (
    classical_mixture, density, direct_quantum_interaction, local_evolution, negativity)


class QuantumChannelControls(unittest.TestCase):
    def test_product_and_bell_states(self):
        self.assertAlmostEqual(negativity(density([1, 0, 0, 0])), 0., places=14)
        self.assertAlmostEqual(negativity(density([1, 0, 0, 1])), .5, places=14)

    def test_exact_local_matrix_exponential_equals_tensor_product(self):
        for theta in (0., .01, .1, .3, 1.2):
            exact, independent, _ = local_evolution(theta)
            np.testing.assert_allclose(exact, independent, atol=1e-14)
            self.assertLess(negativity(density(exact)), 1e-14)

    def test_truncation_artifact_matches_determinant(self):
        for theta in (.01, .1, .3):
            _, _, truncated = local_evolution(theta)
            rho = density(truncated)
            self.assertAlmostEqual(negativity(rho),theta**2/(1+2*theta**2),places=14)

    def test_direct_quantum_interaction_entangles(self):
        for theta in (0., .1, np.pi/8, np.pi/4):
            self.assertAlmostEqual(negativity(density(direct_quantum_interaction(theta))),abs(np.sin(2*theta))/2,places=14)

    def test_classical_mixture_of_product_operations(self):
        self.assertLess(negativity(classical_mixture()), 1e-14)

    def test_reject_unphysical_inputs(self):
        for bad in (np.eye(4), np.diag([2.,-1.,0.,0.]), np.full((4,4),np.nan)):
            with self.assertRaises(ValueError):
                negativity(bad)
        with self.assertRaises(ValueError):
            density([0,0,0,0])


if __name__ == "__main__":
    unittest.main()
