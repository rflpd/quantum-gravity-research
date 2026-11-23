"""Independent plane representation for the compact radial target."""

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_collapse as collapse


def plane_pair(point, order=96):
    t, r, y = point
    z = np.exp(y)/r
    tp, xp = z*np.sqrt(r*r-1)*np.sinh(t), z*np.sqrt(r*r-1)*np.cosh(t)
    s, ws = collapse.ward.legendre(order, (.7, 1.3))
    b, wb = collapse.ward.legendre(order, (1.7, 2.3))
    weights = (ws*collapse.pair.bump_jet(s, 1., .3)[:, 0])[:, None] \
              *(wb*collapse.pair.bump_jet(b, 2., .3)[:, 0])[None, :]
    denominator = z*z+(xp-b[None, :])**2-(tp-s[:, None])**2
    return np.sum(weights*z**3/denominator**3)


class CompactCollapseTests(unittest.TestCase):
    def test_boundary_pairing_plane_derivatives(self):
        point = np.array([-.7j, 2.4, .35], complex)
        step = 5e-5
        basis = np.eye(3)*step
        value = plane_pair(point)
        gradient = np.array([(plane_pair(point+d)-plane_pair(point-d))/(2*step) for d in basis])
        h = np.empty((3, 3), complex)
        for i in range(3):
            for j in range(3):
                if i == j:
                    h[i, j] = (plane_pair(point+basis[i])+plane_pair(point-basis[i])-2*value)/step**2
                else:
                    h[i, j] = (plane_pair(point+basis[i]+basis[j])+plane_pair(point-basis[i]-basis[j])
                               -plane_pair(point+basis[i]-basis[j])-plane_pair(point-basis[i]+basis[j]))/(4*step**2)
        for (c, i, j), connection in collapse.ward.connection(point[1]).items():
            h[i, j] -= connection*gradient[c]
        h -= np.diag(collapse.ward.metric(point[1]))*value
        actual = collapse.boundary_hessian(collapse.pair.CAP_POINTS[0], 96)
        expected = np.array([h[i, j] for i, j in collapse.join.LEGS])
        np.testing.assert_allclose(actual, expected, rtol=2e-6, atol=1e-8)

    def test_boundary_trace(self):
        h = collapse.boundary_hessian(collapse.pair.CAP_POINTS[0])
        trace = np.dot(1/collapse.ward.metric(np.array(2.4)), h[[0, 3, 5]])
        self.assertLess(abs(trace)/np.linalg.norm(h), 1e-12)

    def test_boundary_reflection(self):
        np.testing.assert_allclose(collapse.boundary_hessian(collapse.pair.CAP_POINTS[2]),
                                   collapse.boundary_hessian(collapse.pair.CAP_POINTS[0]).conj(),
                                   rtol=1e-12, atol=1e-14)

    def test_empty_faces(self):
        points = [(1.05, 2., .5), (.3, 1.25, .5), (.3, 2., -1.), (.3, 2., 1.4)]
        for point in points:
            for value in collapse.pair.rindler_jet(point):
                np.testing.assert_array_equal(value, 0.)


if __name__ == '__main__':
    unittest.main()
