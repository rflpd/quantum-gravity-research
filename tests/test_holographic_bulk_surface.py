import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_surface as surface


class SurfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = surface.controls()

    def test_independent_source_jets(self):
        self.assertTrue(all(r['relative_error'] < 1e-10 for r in self.result['source_jets']))

    def test_time_reflection(self):
        self.assertTrue(all(r['reflection_error'] < 1e-20 for r in self.result['source_jets']))

    def test_charge_grid_convergence(self):
        self.assertLess(self.result['charge_last_relative_change'], 1e-5)

    def test_charge_orientation(self):
        self.assertTrue(all(r['increasing_y_charge_over_G'] < 0 for r in self.result['charge_grids']))

    def test_charge_tails(self):
        rows = self.result['tails']
        self.assertLess(abs(rows[-1]['increasing_y_charge_over_G']/rows[-2]['increasing_y_charge_over_G']-1), 1e-8)

    def test_full_p_current_against_charge(self):
        self.assertLess(self.result['shells'][-1]['relative_error'], 1e-6)

    def test_shell_convergence(self):
        rows = self.result['shells']
        self.assertTrue(all(a['relative_error'] > b['relative_error'] for a, b in zip(rows, rows[1:])))

    def test_codazzi_current(self):
        self.assertTrue(all(r['max_codazzi_current_relative_error'] < 1e-8 for r in self.result['shells']))

    def test_source_scalar_equations(self):
        self.assertLess(self.result['scalar_equation_max_error'], 1e-12)
        self.assertLess(self.result['time_scalar_equation_max_error'], 1e-12)

    def test_inner_regular_coordinate_limit(self):
        rows = self.result['inner_limit']
        self.assertLess(rows[-1]['relative_error'], .05)
        self.assertTrue(all(a['relative_error'] > b['relative_error'] for a, b in zip(rows, rows[1:])))

    def test_outer_decay(self):
        rows = self.result['outer_decay']
        self.assertLess(rows[-1]['relative_norm'], 1e-3)
        self.assertTrue(all(a['relative_norm'] > b['relative_norm'] for a, b in zip(rows, rows[1:])))

    def test_slice_has_four_faces(self):
        row = self.result['shells'][-1]
        self.assertAlmostEqual(row['boundary'], row['inner']+row['outer']+row['transverse'])
        self.assertGreater(abs(row['outer']/row['volume']), .01)
        self.assertGreater(abs(row['transverse']/row['volume']), .001)

    def test_bifurcation_spatial_reflection(self):
        pos = surface.bifurcation_jets(np.array([.3, .7]))
        neg = surface.bifurcation_jets(np.array([-.3, -.7]))
        np.testing.assert_allclose(pos[0], neg[0], rtol=1e-12, atol=1e-18)
        np.testing.assert_allclose(pos[1], -neg[1], rtol=1e-12, atol=1e-18)


if __name__ == '__main__':
    unittest.main()
