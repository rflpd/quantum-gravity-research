"""Source support and local cap-flux verification."""

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_exhaustion as cap


class SupportTests(unittest.TestCase):
    def test_circle_boundary(self):
        bounds = cap.support_bounds()
        phi = np.linspace(0, 2*np.pi, 127)
        z = np.exp(-.5+1j*phi)
        w = 1j*(z-1)/(z+1)
        a = cap.join.prepared.BALL
        q = (a+w)/(a-w)
        np.testing.assert_allclose(abs(q-complex(*bounds['center'])), bounds['radius'], rtol=3e-14)
        self.assertLess(bounds['circle_identity_error'], 1e-14)

    def test_source_map_and_weights(self):
        row = cap.support_controls()
        self.assertLess(row['map_error'], 1e-12)
        self.assertLess(row['source_weight_error'], 1e-12)
        self.assertLess(row['independent_conformal_error'], 1e-12)
        self.assertTrue(row['cap_contains_source'])
        for key in ('disk_margin', 'spatial_margin', 'cut_margin'):
            self.assertGreater(row[key], 0)

    def test_reflection_and_endpoint_gaps(self):
        row = cap.support_bounds()
        np.testing.assert_allclose(row['ket_tau'], [2*np.pi-v for v in row['bra_tau'][::-1]])
        self.assertGreater(row['bra_tau'][0], cap.ETA)
        self.assertLess(row['bra_tau'][1], np.pi)
        self.assertGreater(row['ket_tau'][0], np.pi)
        self.assertLess(row['ket_tau'][1], 2*np.pi-cap.ETA)


class GeometryTests(unittest.TestCase):
    def test_factored_gradient_matches_frozen_helper(self):
        y = np.array([-1.3, .1, .5, 1.2], dtype=np.longdouble)
        for tau, radius in ((.7, 4.), (2.2, 16.), (4.4, 32.), (5.6, 8.)):
            original = cap.join.source_jet(-1j*tau, np.longdouble(radius), y, 64)[1]
            factored = cap.source_gradient(-1j*tau, np.longdouble(radius), y, 64)
            np.testing.assert_allclose(factored, original, rtol=1e-12, atol=1e-13)

    def test_time_rule(self):
        nodes, weights = cap.time_rule(8)
        self.assertAlmostEqual(sum(weights), 2*np.pi-2*cap.ETA, places=12)
        self.assertTrue(np.all((nodes > cap.ETA) & (nodes < 2*np.pi-cap.ETA)))

    def test_radial_rule(self):
        nodes, weights = cap.radial_rule(12, 1.01, 16.)
        self.assertAlmostEqual(sum(weights), 14.99, places=11)
        self.assertTrue(np.all((nodes > 1.01) & (nodes < 16.)))

    def test_full_reflection(self):
        for axis in (0, 1, 2):
            lower = cap.flux(.7, 3., .2, axis)
            upper = cap.flux(2*np.pi-.7, 3., .2, axis)
            factor = -1 if axis == 0 else 1
            np.testing.assert_allclose(upper, factor*lower.conj(), rtol=1e-11, atol=1e-13)

    def test_precise_local_flux(self):
        self.assertLess(cap.precise_point(8.)['relative_error'], 1e-10)

    def test_radial_domain(self):
        for radius, order, source, limit in ((1., 8, 8, 3.), (2., 1, 8, 3.), (2., 8, 1, 3.),
                                              (2., 8, 8, 1.), (float('nan'), 8, 8, 3.)):
            with self.assertRaises(ValueError):
                cap.radial_face(radius, order, source, limit)


if __name__ == '__main__':
    unittest.main()
