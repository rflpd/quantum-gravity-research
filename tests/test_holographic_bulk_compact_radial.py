"""Independent radial coordinate, cutoff, gradient, and artifact controls."""

import json
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_radial as radial


class RadialTests(unittest.TestCase):
    def test_cutoff_and_null_equations(self):
        for radius in radial.RADII:
            for s in (.7, 1., 1.3):
                for b in (1.7, 2., 2.3):
                    lo, hi = radial.angular_bounds(radius, s, b)
                    theta = np.linspace(lo, hi, 23)
                    p, (t, z, x), sigma, jac = radial.radial_map(radius, s, b, theta)
                    np.testing.assert_allclose((x*x+z*z-t*t)/z**2, radius**2, rtol=2e-14)
                    np.testing.assert_allclose(t+np.hypot(z, x-b), s, atol=2e-15)
                    np.testing.assert_allclose(sigma[[0, -1]], s, atol=4e-14)
                    self.assertTrue(np.all(t[1:-1] > 0))
                    self.assertTrue(np.all(jac > 0))
                    self.assertTrue(np.all(x > np.abs(t)))
                    _, (outside, _, _), _, _ = radial.radial_map(radius, s, b, np.array([lo-1e-5, hi+1e-5]))
                    self.assertTrue(np.all(outside < 0))
                    back = radial.pair.plane_coordinates(p.T)[0]
                    np.testing.assert_allclose(back, (t, z, x), rtol=2e-14, atol=2e-15)

    def test_jacobian_finite_difference(self):
        # Differentiate the coordinate map; both quadratic-root branches occur.
        for radius in (8., 32., 64.):
            for s, b, theta in ((.95, 2.1, .8), (1.1, 1.9, 2.6)):
                step = 1e-6
                coordinate = lambda s, theta: radial.radial_map(radius, s, b, theta)[0][[0, 2]]
                ds = (coordinate(s+step, theta)-coordinate(s-step, theta))/(2*step)
                dt = (coordinate(s, theta+step)-coordinate(s, theta-step))/(2*step)
                determinant = np.linalg.det(np.stack((ds, dt), axis=-1))
                jacobian = radial.radial_map(radius, s, b, theta)[3]
                self.assertLess(determinant, 0)
                self.assertAlmostEqual(abs(determinant)/jacobian, 1., places=7)

    def test_inverse_jacobian(self):
        radius, s, b, theta = 16., 1.1, 2.07, 2.4
        p, (t, z, x), sigma, jac = radial.radial_map(radius, s, b, theta)
        plane_jac = radial.pair.plane_coordinates(p)[1]
        ds_plane = np.array([1., z/sigma, (x-b)/sigma])
        theta_plane = np.array([0., (x-b)/sigma**2, -z/sigma**2])
        inverse = np.stack((ds_plane@plane_jac, theta_plane@plane_jac))[:, [0, 2]]
        self.assertAlmostEqual(np.linalg.det(inverse)*jac, -1., places=12)

    def test_gradient_from_delta_root(self):
        # Differentiate the delta-root representation, independently of the jet polynomials.
        with mp.workdps(45):
            b = mp.mpf('2.07')
            def value(t, z, x):
                def root_integral(u):
                    sigma = mp.sqrt(u+(x-b)**2)
                    v = (t+sigma-1)/mp.mpf('.3')
                    return mp.exp(1-1/(1-v*v))/(2*sigma)
                return -mp.pi*z**3*mp.diff(root_integral, z*z, 2)
            for point in (('.23', '.62', '1.81'), ('.42', '.48', '2.21')):
                p = tuple(map(mp.mpf, point))
                expected = [float(mp.diff(value, p, tuple(int(i == j) for i in range(3))))
                            for j in range(3)]
                t, z, x = map(float, p)
                sigma = np.hypot(z, x-float(b))
                actual = radial.per_source_gradient(t+sigma, sigma, float(b), z, x)
                np.testing.assert_allclose(actual, expected, rtol=3e-13, atol=1e-11)

    def test_integrated_gradient_agrees_with_pair(self):
        b, weights = radial.pair.source_rule(128)
        for t, z, x in ((.2, .61, 1.9), (.37, .49, 2.13)):
            sigma = np.hypot(z, x-b)
            gradient = radial.per_source_gradient(t+sigma, sigma, b, z, x)
            integrated = np.sum(weights[:, None]*gradient, axis=0)
            expected = radial.pair.plane_jet((t, z, x), 128)[1]
            np.testing.assert_allclose(integrated, expected, rtol=3e-14, atol=1e-12)

    def test_measure_and_support(self):
        radius, order, angular = 8., 8, 12
        p, weights, s, sigma, b, z, x = next(radial.radial_batches(radius, order, angular, 10000))
        self.assertTrue(np.all(weights >= 0))
        self.assertTrue(np.all((p[:, 0] >= 0) & (p[:, 0] < 1.05)))
        self.assertTrue(np.all((p[:, 2] > -1) & (p[:, 2] < 1.4)))
        self.assertTrue(np.all(p[:, 1] == radius))
        _, ws = radial.ward.legendre(order, (.7, 1.3))
        _, wb = radial.ward.legendre(order, (1.7, 2.3))
        _, wv = radial.ward.legendre(angular, (0., 1.))
        lo, hi = radial.angular_bounds(radius, s, b)
        base = (ws[:, None, None]*wb[None, :, None]*wv[None, None, :]).ravel()
        expected = base*(hi-lo)*radius*sigma**2/(z*(b*x-s*(s-sigma)))
        expected *= radial.pair.bump_jet(b, 2., .3)[..., 0]
        np.testing.assert_allclose(weights, expected, rtol=5e-15)

    def test_invalid_rules(self):
        for radius in (2., 2.3/.7, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                next(radial.radial_batches(radius, 8, 8))
        for order, angular in ((1, 8), (8, 1)):
            with self.assertRaises(ValueError):
                next(radial.radial_batches(8., order, angular))

    def test_serialization_and_replay_policy(self):
        record = dict(outer=[[.012, -.04]], refinements=dict(relative_error=1e-16),
                      provenance={'input': 'fixed'}, gates={'gate': True})
        payload = radial.serialize_checked(record)
        radial.verify(record, json.loads(payload))
        changed = json.loads(payload)
        changed['refinements']['relative_error'] = 2e-16
        radial.verify(record, changed)
        for key, value in (('outer', [[.012001, -.04]]),
                           ('refinements', {'relative_error': 1e-5}),
                           ('provenance', {'input': 'changed'})):
            changed = json.loads(payload)
            changed[key] = value
            with self.assertRaises(AssertionError):
                radial.verify(record, changed)
        for invalid in (float('nan'), float('inf'), np.bool_(True), (1, 2)):
            with self.assertRaises((ValueError, TypeError, AssertionError)):
                radial.serialize_checked({'invalid': invalid})


if __name__ == '__main__':
    unittest.main()
