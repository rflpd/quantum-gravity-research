"""Exact advanced compact probe independent geometry and derivative tests."""

import sys
import json
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_pair as pair


class CompactProbeTests(unittest.TestCase):
    def test_diagnostic_roundoff_replay(self):
        pair.verify_compact_report({'relative_error': 1.3e-7}, {'relative_error': 1.3e-7+1e-16})
        with self.assertRaises(AssertionError):
            pair.verify_compact_report({'relative_error': 1.3e-7}, {'relative_error': 1.3e-7+1e-9})

    def test_raw_and_metadata_replay_remain_strict(self):
        with self.assertRaises(AssertionError):
            pair.verify_compact_report({'volume': [1e-7]}, {'volume': [1e-7+1e-16]})
        with self.assertRaises(AssertionError):
            pair.verify_compact_report({'hash': 'a'}, {'hash': 'b'})

    def test_metadata_json_roundtrip(self):
        metadata = pair.report_metadata([(12, 128, 0)])
        pair.join.verify_report(json.loads(json.dumps(metadata)), metadata)

    def test_bump_support_and_center(self):
        self.assertEqual(pair.bump_jet(0., 0., 1.)[0], 1.)
        np.testing.assert_array_equal(pair.bump_jet(np.array([-2., -1., 1., 2.]), 0., 1.), 0.)
        with self.assertRaises(ValueError):
            pair.bump_jet(0., 0., 0.)

    def test_bump_derivatives(self):
        step = 1e-6
        p = .13
        difference = (pair.bump_jet(p+step, 0., .3)-pair.bump_jet(p-step, 0., .3))/(2*step)
        np.testing.assert_allclose(difference[:4], pair.bump_jet(p, 0., .3)[1:], rtol=1e-7)

    def test_causal_zero(self):
        for p in ((1.31, .1, 2.), (0., 1.31, 2.), (0., .1, 4.)):
            for tensor in pair.plane_jet(p):
                np.testing.assert_array_equal(tensor, 0.)

    def test_plane_trace(self):
        _, _, hessian = pair.plane_jet((.05, .8, 1.6), 256)
        trace = np.dot([-1, 1, 1], np.diag(hessian))
        self.assertLess(abs(trace)/np.linalg.norm(hessian), 1e-12)

    def test_plane_gradient(self):
        point = np.array([.05, .8, 1.6])
        gradient = pair.plane_jet(point, 256)[1]
        step = 1e-6
        numerical = [(pair.plane_jet(point+step*e, 256)[0]-pair.plane_jet(point-step*e, 256)[0])/(2*step)
                     for e in np.eye(3)]
        np.testing.assert_allclose(gradient, numerical, rtol=1e-7, atol=1e-8)

    def test_metric_pullback(self):
        p = (.17, 2.3, .4)
        plane, jacobian = pair.plane_coordinates(p)
        actual = jacobian.T@np.diag([-1, 1, 1])@jacobian/plane[1]**2
        np.testing.assert_allclose(actual, np.diag(pair.ward.metric(np.array(p[1]))), atol=2e-15)

    def test_rindler_hessian(self):
        point = np.array([.05, 2., .5])
        q, gradient, hessian = pair.rindler_jet(point, 256)
        step = 1e-6
        numerical = np.stack([(pair.rindler_jet(point+step*e, 256)[1]
                              -pair.rindler_jet(point-step*e, 256)[1])/(2*step) for e in np.eye(3)], axis=-1)
        for (c, i, j), value in pair.ward.connection(point[1]).items():
            numerical[i, j] -= value*gradient[c]
        numerical -= np.diag(pair.ward.metric(point[1]))*q
        np.testing.assert_allclose(hessian, numerical, rtol=2e-7, atol=1e-7)

    def test_broadcast(self):
        points = np.array([[.05, 2., .5], [.1, 1.9, .6]])
        batch = pair.rindler_jet(points.T)
        for n, point in enumerate(points):
            for actual, expected in zip(batch, pair.rindler_jet(point)):
                np.testing.assert_allclose(actual[n], expected, rtol=1e-13, atol=1e-13)

    def test_invalid_depth(self):
        with self.assertRaises(ValueError):
            pair.plane_jet((0., 0., 0.))
        with self.assertRaises(ValueError):
            pair.rindler_jet((0., 1., 0.))


if __name__ == '__main__':
    unittest.main()
