import unittest
from scripts.dirac_packet_gate import check


class PacketTests(unittest.TestCase):
    def test_positive_energy_and_localization(self):
        row = check(512, 80.)
        self.assertAlmostEqual(row['norm'], 1.)
        self.assertLess(row['negative_free_energy_weight'], 1e-28)
        self.assertLess(row['edge_probability'], 1e-12)

    def test_dense_agrees_with_analytic(self):
        row = check(128, 80., dense=True)
        self.assertAlmostEqual(row['dense_norm'], row['analytic'], places=12)
        self.assertAlmostEqual(row['residual_hilbert_schmidt'], row['analytic'], places=12)

    def test_refinement_and_zero_shift(self):
        coarse = check(512, 80.)
        fine = check(1024, 120.)
        self.assertAlmostEqual(coarse['analytic'], fine['analytic'], places=10)
        self.assertEqual(check(512, 80., shift=0.)['analytic'], 0.)


if __name__ == '__main__':
    unittest.main()
