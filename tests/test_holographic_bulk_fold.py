"""Finite double-fold contraction and directed-face controls."""

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_fold as fold


class ContractionTests(unittest.TestCase):
    def test_face_polarization(self):
        gradient = np.array([.3+.2j, -.7, .9])
        tensor = np.array([[1., .2, -.4], [.2, .7, .3], [-.4, .3, -.2]])
        for axis in range(3):
            face = fold.face_tensor(gradient, axis)
            np.testing.assert_array_equal(face, face.T)
            self.assertAlmostEqual(np.sum(tensor*face), tensor[axis]@gradient)

    def test_all_raw_structures_against_explicit_tensor(self):
        a = np.array([[.3, .1, -.4], [.1, .7, .2], [-.4, .2, -.6]])
        b = np.array([[.4, -.2, .6], [-.2, -.1, .3], [.6, .3, .5]])
        geometry = fold.join.invariant_geometry((np.array(-.7j), np.array(1.7), np.array(-.2)),
                                                  0, (.3, 1.6, .1), euclidean_cap=True)
        for index in range(5):
            coefficients = np.eye(5)[index]
            actual = fold.contract(coefficients, geometry, a, b)
            expected = sum((1 if i == j else 2)*a[i, j]
                           *np.sum(fold.kernel.raw_tensor(coefficients, geometry, (i, j))*b)
                           for i, j in fold.join.LEGS)
            np.testing.assert_allclose(actual, expected, rtol=2e-13, atol=2e-13)

    def test_complete_contraction_broadcast(self):
        points = (np.array([-.6j, -1.2j, -4.9j]), np.array([1.5, 1.8, 2.]), np.array([-.2, .3, .1]))
        geometry = fold.join.invariant_geometry(points, 0, (.2, 1.6, .1), euclidean_cap=True)
        z = geometry[0]
        coefficients = fold.kernel.raw_coefficients(z, *fold.kernel.closed_derivatives((1+z)/2))
        a = np.array([[.3, .1, -.4], [.1, .7, .2], [-.4, .2, -.6]])
        b = np.array([[.4, -.2, .6], [-.2, -.1, .3], [.6, .3, .5]])
        expected = sum((1 if i == j else 2)*a[i, j]
                       *np.sum(fold.kernel.raw_tensor(coefficients, geometry, (i, j))*b, axis=(-2, -1))
                       for i, j in fold.join.LEGS)
        np.testing.assert_allclose(fold.contract(coefficients, geometry, a, b), expected,
                                   rtol=2e-12, atol=1e-13)


class DomainTests(unittest.TestCase):
    def test_volume_rule(self):
        for bounds, cap_order in ((fold.FOLD, None), (fold.CAP, 6)):
            points, weights = fold.domain_nodes(bounds, 4, cap_order=cap_order)
            expected = np.prod([hi-lo for lo, hi in bounds])
            self.assertAlmostEqual(sum(weights), expected, places=12)
            for axis, (lo, hi) in enumerate(bounds):
                self.assertTrue(np.all((points[:, axis] > lo) & (points[:, axis] < hi)))

    def test_directed_faces(self):
        for axis in range(3):
            area = np.prod([hi-lo for j, (lo, hi) in enumerate(fold.FOLD) if j != axis])
            for side in (0, 1):
                points, weights = fold.domain_nodes(fold.FOLD, 4, (axis, side))
                self.assertTrue(np.all(points[:, axis] == fold.FOLD[axis][side]))
                self.assertAlmostEqual(sum(weights), (2*side-1)*area)

    def test_polynomial_divergence(self):
        points, weights = fold.domain_nodes(fold.FOLD, 4)
        volume = np.dot(weights, 2*np.sum(points, axis=1))
        boundary = 0.
        for axis in range(3):
            for side in (0, 1):
                q, w = fold.domain_nodes(fold.FOLD, 4, (axis, side))
                boundary += np.dot(w, q[:, axis]**2)
        self.assertAlmostEqual(volume, boundary, places=13)

    def test_cap_time_wick_and_raising(self):
        points, weights, tensor = fold.field_nodes(3, 4, True, 0, 0)
        t, r, y = points.T
        gradient = fold.join.source_jet(-1j*t, r, y)[1]
        inverse = 1/fold.ward.metric(r)
        expected = 1j*fold.face_tensor(gradient, 0)*fold.ward.outer(inverse, inverse)
        np.testing.assert_allclose(tensor, expected, rtol=1e-12, atol=1e-13)
        self.assertTrue(np.all(weights < 0))

    def test_cap_reflection(self):
        lower = fold.field_nodes(3, 4, True, 0, 0)
        upper = fold.field_nodes(3, 4, True, 0, 1)
        np.testing.assert_allclose(upper[2], -lower[2].conj(),
                                   rtol=2e-12, atol=1e-13)
        wick = np.array([-1, 1, 1])
        wrong = -lower[2].conj()*fold.ward.outer(wick, wick)
        self.assertGreater(np.linalg.norm(upper[2]-wrong), 1e-5)
        np.testing.assert_allclose(upper[1], -lower[1])


if __name__ == '__main__':
    unittest.main()
