import unittest
import numpy as np
from scripts.dirac_translation_gate import BETA, positive_spinor, dissipator_kernel
from scripts.dirac_split_gate import split_kernel


class SplitTests(unittest.TestCase):
    def setUp(self):
        u = positive_spinor()
        self.rho = np.outer(u, u.conj()).astype(complex)

    def test_split_covariance(self):
        np.testing.assert_allclose(split_kernel(self.rho, .57, -.03),
                                   split_kernel(self.rho, .2, -.4), atol=1e-14)

    def test_beta_diagonal_agreement(self):
        mask = BETA[:, None] == BETA[None, :]
        diagonal = self.rho*mask
        np.testing.assert_allclose(split_kernel(diagonal, .2, -.4),
                                   dissipator_kernel(diagonal, .2, -.4), atol=1e-14)

    def test_coherence_damping_grows(self):
        for ell in (1., 10., 100.):
            result = split_kernel(self.rho, 0., 0., ell, ell)
            self.assertAlmostEqual(result[0, 2], -ell*self.rho[0, 2])
            self.assertGreater(np.linalg.norm(result), .49*ell)


if __name__ == '__main__':
    unittest.main()
