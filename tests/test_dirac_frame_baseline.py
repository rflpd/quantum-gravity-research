import unittest
from scripts.dirac_frame_baseline import compare


class FrameBaselineTests(unittest.TestCase):
    def test_shared_conservative_limit(self):
        row = compare(.001, 1000.)
        self.assertGreater(row['conservative_origin_residual'], 0)
        self.assertLess(row['residual_after_baseline_subtraction'],
                        .001*row['conservative_origin_residual'])

    def test_subtracted_residual_decreases(self):
        rows = [compare(.001, ell) for ell in (10., 100., 1000.)]
        for a, b in zip(rows, rows[1:]):
            self.assertAlmostEqual(a['residual_after_baseline_subtraction']/
                                   b['residual_after_baseline_subtraction'], 10., places=2)

    def test_finite_coupling_not_pure_hamiltonian(self):
        self.assertLess(compare(.001, 1.)['local_purity_rate_change'], 0.)
        self.assertEqual(compare(0., 1.)['conservative_origin_residual'], 0.)


if __name__ == '__main__':
    unittest.main()
