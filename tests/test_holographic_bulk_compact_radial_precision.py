"""Independent high-precision full radial-flux controls at the largest cutoffs."""

import sys
from pathlib import Path
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_radial as radial
from holographic_bulk_boundary import closed_mp


def precise_flux(radius, theta):
    s, b = .96, 2.05
    point, (_, z, x), sigma, _ = radial.radial_map(radius, s, b, theta)
    gradient = radial.pair.plane_coordinates(point)[1].T@radial.per_source_gradient(s, sigma, b, z, x)
    observation = (-.7j, 2.4, .35)
    geometry = radial.join.invariant_geometry(tuple(point), 0, observation, euclidean_cap=True)
    invariant = geometry[0]
    coefficients = radial.kernel.raw_coefficients(invariant,
                         *radial.kernel.closed_derivatives((1+invariant)/2))
    gy = radial.ward.metric(point[1])
    actual = np.array([point[1]*np.sum(radial.kernel.raw_tensor(coefficients, geometry, leg)[1]
                                      *gradient/(gy[1]*gy)) for leg in radial.join.LEGS])
    with mp.workdps(55):
        coords = [mp.mpc(0, '-.7'), mp.mpf('2.4'), mp.mpf('.35')]
        coords += [mp.mpf(str(v)) for v in point]
        def chord(*v):
            return v[1]*v[4]*mp.cosh(v[2]-v[5]) \
                -mp.sqrt(v[1]**2-1)*mp.sqrt(v[4]**2-1)*mp.cosh(v[0]-v[3])
        derivative = lambda orders: mp.diff(chord, tuple(coords), tuple(orders))
        first = [derivative([int(k == i) for k in range(6)]) for i in range(6)]
        mixed = [[derivative([int(k == i or k == j+3) for k in range(6)])
                  for j in range(3)] for i in range(3)]
        invariant = chord(*coords)
        rx, r = coords[1], coords[4]
        gx, gy = [-(rx*rx-1), 1/(rx*rx-1), rx*rx], [-(r*r-1), 1/(r*r-1), r*r]
        precise_geometry = (np.array([invariant], object), np.array([first[:3]], object),
                            np.array([first[3:]], object), np.array([mixed], object),
                            np.array(gx, object), np.array([gy], object))
        coefficients = radial.kernel.raw_coefficients(invariant,
                           *[mp.diff(closed_mp, (1+invariant)/2, n) for n in range(3)])
        def source(t, r, y):
            zz = mp.exp(y)/r
            tp, xp = zz*mp.sqrt(r*r-1)*mp.sinh(t), zz*mp.sqrt(r*r-1)*mp.cosh(t)
            def root_integral(u):
                rr = mp.sqrt(u+(xp-mp.mpf('2.05'))**2)
                v = (tp+rr-1)/mp.mpf('.3')
                return mp.exp(1-1/(1-v*v))/(2*rr)
            return -mp.pi*zz**3*mp.diff(root_integral, zz*zz, 2)
        gradient = [mp.diff(source, tuple(coords[3:]), tuple(int(k == i) for k in range(3)))
                    for i in range(3)]
        expected = []
        for leg in radial.join.LEGS:
            tensor = radial.kernel.raw_tensor(coefficients, precise_geometry, leg)
            expected.append(r*sum(tensor[0, 1, j]*gradient[j]/(gy[1]*gy[j]) for j in range(3)))
        errors = [abs(mp.mpc(complex(a))-e) for a, e in zip(actual, expected)]
        return dict(radius=radius, theta=theta,
                    relative_error=float(mp.sqrt(sum(e*e for e in errors))/mp.norm(expected)),
                    component_relative_errors=[float(e/abs(v)) for e, v in zip(errors, expected)])


class PrecisionTests(unittest.TestCase):
    def test_radius32_full_flux(self):
        result = precise_flux(32., 1.)
        self.assertLess(result['relative_error'], 1e-8)
        self.assertLess(max(result['component_relative_errors']), 1e-7)

    def test_radius64_full_flux(self):
        result = precise_flux(64., 2.4)
        self.assertLess(result['relative_error'], 1e-8)
        self.assertLess(max(result['component_relative_errors']), 1e-7)


if __name__ == '__main__':
    unittest.main()
