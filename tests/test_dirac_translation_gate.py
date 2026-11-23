import unittest
import numpy as np
from scripts.dirac_translation_gate import (
    BETA, dissipator_kernel, predicted_difference, positive_spinor,
)


class TranslationTests(unittest.TestCase):
    def test_positive_energy_is_not_beta_diagonal(self):
        u = positive_spinor()
        alpha = np.zeros((4, 4))
        alpha[0, 2] = alpha[2, 0] = 1
        alpha[1, 3] = alpha[3, 1] = -1
        np.testing.assert_allclose((alpha+np.diag(BETA))@u, np.sqrt(2)*u, atol=1e-14)
        self.assertGreater(abs(np.outer(u, u)[0, 2]), 0.3)

    def test_full_kernel_identity(self):
        u = positive_spinor()
        rho = np.outer(u, u.conj())
        for z, zp, a in [(0., 0., .37), (.2, -.4, .37), (1., 2., -.7)]:
            actual = dissipator_kernel(rho, z+a, zp+a)-dissipator_kernel(rho, z, zp)
            np.testing.assert_allclose(actual, predicted_difference(rho, z, zp, a), atol=1e-14)

    def test_nonzero_witness(self):
        rho = np.outer(positive_spinor(), positive_spinor())
        residual = dissipator_kernel(rho, .37, .37)
        self.assertAlmostEqual(np.linalg.norm(residual), abs(np.sin(.37)))

    def test_scalar_and_beta_diagonal_controls(self):
        rho = np.outer(positive_spinor(), positive_spinor())
        for state, beta in [(rho, np.ones(4)), (np.diag(np.diag(rho)), BETA)]:
            np.testing.assert_allclose(dissipator_kernel(state, .57, -.03, beta=beta),
                                       dissipator_kernel(state, .2, -.4, beta=beta), atol=1e-14)


if __name__ == '__main__':
    unittest.main()
