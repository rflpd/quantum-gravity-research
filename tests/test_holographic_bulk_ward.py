import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_ward as ward


class WardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local = ward.local_controls()
        cls.currents = ward.current_controls()
        cls.slabs = [[ward.slab_integrals(n, *reg) for n in ward.ORDERS]
                     for reg in ward.REGULATORS]

    def test_archived_euclidean_coefficients(self):
        self.assertTrue(all(r['relative_error'] < 1e-9 for r in self.local['euclidean_coefficients']))

    def test_current_source_receipts(self):
        self.assertEqual(len(ward.source_receipts()['receipts']), 4)

    def test_direct_hypergeometric_failure_retained(self):
        row = self.local['euclidean_coefficients'][-1]
        self.assertEqual(row['x'], '5')
        self.assertGreater(row['original_direct_relative_error'], 1e-9)

    def test_independent_complete_tensor(self):
        self.assertTrue(all(r['high_precision_relative_error'] < 1e-8 for r in self.local['local']))

    def test_nonzero_tensors(self):
        self.assertTrue(all(r['kernel_norm'] > 1e-8 for r in self.local['local']))

    def test_trace(self):
        self.assertTrue(all(r['trace_relative_error'] < 1e-8 for r in self.local['local']))

    def test_transverse(self):
        self.assertTrue(all(r['divergence_relative_error'] < 1e-8 for r in self.local['local']))

    def test_scalar_equation(self):
        self.assertTrue(all(r['scalar_equation_relative_error'] < 1e-8 for r in self.local['local']))

    def test_bulk_boundary_pairing(self):
        self.assertTrue(all(rows[-1]['relative_error'] < 1e-6 for rows in self.slabs))

    def test_quadrature_convergence(self):
        for rows in self.slabs:
            self.assertTrue(all(a['relative_error'] > b['relative_error'] for a, b in zip(rows, rows[1:])))

    def test_time_faces_are_required(self):
        self.assertTrue(all(rows[-1]['omitted_time_relative_error'] > 1e-6 for rows in self.slabs))

    def test_time_orientation_is_required(self):
        self.assertTrue(all(rows[-1]['reversed_time_relative_error'] > 1e-6 for rows in self.slabs))

    def test_six_faces_retained(self):
        for rows in self.slabs:
            faces = rows[-1]['faces']
            self.assertEqual(set(faces), {a+'_'+b for a in ('time', 'radial', 'transverse')
                                         for b in ('lower', 'upper')})
            self.assertTrue(all(abs(value) > 1e-8 for value in faces.values()))
            self.assertGreater(abs(sum(faces.values())), 1e-8)

    def test_causal_order(self):
        k = ward.kernel(ward.POINTS[0], .2)
        np.testing.assert_allclose(ward.causal_kernel(ward.POINTS[0], .2), 1j*(k-k.conj()))
        f, df, h = ward.scalar_jet(ward.POINTS[0], .15)
        for actual, ordered in zip(ward.causal_jet(ward.POINTS[0], .15), (f, df, h)):
            np.testing.assert_allclose(actual, 1j*(ordered-np.conj(ordered)))

    def test_regulator_domain(self):
        for epsilon in (0., -1., np.inf, np.nan):
            with self.assertRaises(ValueError):
                ward.kernel(ward.POINTS[0], epsilon)
            with self.assertRaises(ValueError):
                ward.scalar_jet(ward.POINTS[0], epsilon)
        with self.assertRaises(ValueError):
            ward.kernel((0, 1, 0), .2)

    def test_vectorization(self):
        points = np.array(ward.POINTS).T
        expected = np.array([ward.kernel(point, .2) for point in ward.POINTS])
        np.testing.assert_allclose(ward.kernel(points, .2), expected)

    def test_grid_measures(self):
        _, weights = ward.grid(12)
        self.assertAlmostEqual(float(np.sum(weights)), .8*.7*1.1)
        for axis in range(3):
            for side in range(2):
                point, weights = ward.grid(12, (axis, side))
                self.assertTrue(np.all(point[axis] == ward.BOUNDS[axis][side]))
                self.assertAlmostEqual(float(np.sum(weights)), np.prod([
                    b-a for j, (a, b) in enumerate(ward.BOUNDS) if j != axis]))

    def test_canonical_tt_current(self):
        self.assertTrue(all(r['tt_identity_relative_error'] < 1e-30 for r in self.currents))
        self.assertTrue(all(r['current_norm'] > 1e-8 for r in self.currents))

    def test_symplectic_improvement_required(self):
        self.assertTrue(all(r['omitted_improvement_relative_error'] > 1e-6 for r in self.currents))

    def test_conformal_current(self):
        self.assertTrue(all(r['conformal_relative_error'] < 1e-30 for r in self.currents))

    def test_descendant_exact_current(self):
        self.assertTrue(all(r['descendant_relative_error'] < 1e-30 for r in self.currents))


if __name__ == '__main__':
    unittest.main()
