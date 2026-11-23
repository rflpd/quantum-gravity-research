from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_source as source


class BulkSourceTests(unittest.TestCase):
    def test_primary_normalization(self):
        self.assertEqual(source.coefficient(0, 0), 1)
        self.assertEqual(source.coefficient(1, 1), mp.mpf('1.5'))

    def test_spin_selection(self):
        self.assertEqual(source.pair_kernel((1, 0), (1, 0)), 0)
        self.assertLess(source.pair_kernel((1, 0), (0, 1)), 0)

    def test_symmetric_pair_and_range(self):
        with mp.workdps(45):
            self.assertEqual(source.pair_kernel((0, 0), (2, 2)), source.pair_kernel((2, 2), (0, 0)))
            left = source.pair_kernel((0, 0), (2, 2))/source.coefficient(2, 2)
            right = source.pair_kernel((1, 1), (1, 1))/source.coefficient(1, 1)**2
            self.assertLess(abs(left/right-1), mp.mpf('1e-40'))

    def test_moment_integral(self):
        with mp.workdps(45):
            self.assertLess(abs(source.moment_integral(5)/source.moment(5)-1), mp.mpf('1e-40'))

    def test_norm_tail(self):
        with mp.workdps(45):
            residual = mp.fsum(source.norm_term(k) for k in range(5, 13))
            self.assertLess(residual, source.norm_tail(4))
            self.assertLess(source.norm_tail(8), source.norm_tail(4))

    def test_tail_requires_valid_ratio(self):
        with self.assertRaises(ValueError):
            source.norm_tail(0, gap=mp.mpf('.01'))

    def test_identical_pair_factor(self):
        with mp.workdps(45):
            row = source.fock_control(0)
            self.assertLess(row['unordered_error'], 1e-40)
            self.assertAlmostEqual(row['wrong_identical_factor_error'], 1.)

    def test_bulk_mode_norm_and_equation(self):
        with mp.workdps(45):
            row = source.mode_control(1, 2)
            self.assertLess(max(row['norm_error'], row['boundary_error'], row['kg_residual']), 1e-38)

    def test_boundary_norm(self):
        with mp.workdps(30):
            total = float(mp.fsum(source.norm_term(k) for k in range(17)))
        self.assertLess(abs(source.boundary_norm(128)/total-1), 1e-8)

    def test_invalid_inputs(self):
        for n in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                source.coefficient(n, 0)
        for energy in (0, -1, mp.inf, mp.nan):
            with self.assertRaises(ValueError):
                source.moment(energy)
        with self.assertRaises(ValueError):
            source.boundary_norm(1)

    def test_replay_scope_guard(self):
        with self.assertRaises(AssertionError):
            source.verify_report({'physical_order_G_matched': False}, {'physical_order_G_matched': True})

    def test_compact_profile_bound(self):
        with mp.workdps(35):
            for energy in (3, 7):
                self.assertGreater(source.compact_moment(energy), 0)
                self.assertLess(source.compact_moment(energy), source.moment(energy))

    def test_compact_boundary_norm(self):
        with mp.workdps(35):
            total = mp.fsum((mp.mpf((k+1)*(k+2))/2)**2*source.compact_moment(3+2*k)**2
                            for k in range(17))
        self.assertLess(abs(source.boundary_norm(128, cutoff=2., compact=True)/float(total)-1), 1e-8)

    def test_cayley_weight_and_support(self):
        with mp.workdps(35):
            rows = source.cayley_control()
        for row in rows:
            self.assertLess(row['derivative_error'], 1e-30)
            self.assertLess(row['source_weight_error'], 1e-30)
            self.assertGreaterEqual(row['distance_to_cut'], row['distance_lower_bound'])
            self.assertLessEqual(row['radius'], row['radius_upper_bound'])
        self.assertGreater(rows[0]['wrong_inverse_weight_error'], .001)


if __name__ == '__main__':
    unittest.main()
