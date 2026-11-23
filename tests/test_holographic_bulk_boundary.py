"""External-profile boundary controls; no joint-limit or full-fold claim."""

from functools import lru_cache
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_bulk_boundary as boundary


POWERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2),
          (3, 0), (2, 1), (1, 2), (0, 3))
GLOBAL = boundary.global_join


def invariant(a, t, x, e, u, y):
    return (a*a+e*e+(x-y)**2-(t-u)**2)/(2*a*e)


@lru_cache(maxsize=None)
def bessel_jet(z, p, k):
    with mp.workdps(45):
        zz, pp, kk = map(mp.mpf, (z, p, k))
        lam = mp.sqrt(pp*pp+kk*kk)
        profile = lambda r: -mp.pi*lam**2*r*mp.besselk(2, lam*r)/4
        return tuple(mp.diff(profile, zz, n) for n in range(3))


def covariant_target(z, p, k):
    q, dq, ddq = map(complex, bessel_jet(z, p, k))
    gradient = np.array([dq, -p*q, 1j*k*q])
    second = np.array([[ddq, -p*dq, 1j*k*dq],
                       [-p*dq, p*p*q, -1j*p*k*q],
                       [1j*k*dq, -1j*p*k*q, -k*k*q]])
    metric = np.diag([1., -1., 1.])/z**2
    inverse = np.linalg.inv(metric)
    metric_derivative = np.zeros((3, 3, 3))
    metric_derivative[0] = -2*metric/z
    result = second-q*metric
    for i in range(3):
        for j in range(3):
            for c in range(3):
                connection = sum(inverse[c, d]*(metric_derivative[i, d, j]
                                 + metric_derivative[j, d, i]-metric_derivative[d, i, j])
                                 for d in range(3))/2
                result[i, j] -= connection*gradient[c]
    return np.array([result[i, j] for i, j in boundary.LEGS])


@lru_cache(maxsize=1)
def rapidity_nodes():
    nodes, weights = np.polynomial.legendre.leggauss(192)
    return 6*nodes, 6*weights


def ordinary_moments(radius, p, k):
    theta, weights = rapidity_nodes()
    time, spatial = radius*np.cosh(theta), radius*np.sinh(theta)
    phase = np.exp(-p*time+1j*k*spatial)
    return np.array([np.sum(weights*phase*time**a*spatial**b) for a, b in POWERS])


def numerical_raw_angular(z, e, p, k, sector):
    theta, weights = rapidity_nodes()
    radius = np.sqrt(1+e*e-2*e*z)
    time, spatial = radius*np.cosh(theta), radius*np.sinh(theta)
    geometry = boundary.poincare_geometry(z, time, spatial, e)
    q, dq, _ = map(float, bessel_jet(e, p, k))
    phase = np.exp(-p*time+1j*k*spatial)
    coefficients = GLOBAL.smooth_polynomials(z, sector)
    result = []
    # The raised source time derivative is -partial_u q = +p*q.
    # Earlier observation ordering and du dY = e dZ dtheta give -e**2.
    for vector in (np.array([dq, 0, 0]), np.array([0, p*q, 1j*k*q])):
        for leg in boundary.LEGS:
            tensor = GLOBAL.raw_tensor(coefficients, geometry, leg)
            result.append(-e*e*np.sum(weights*phase*(tensor[:, 0, :] @ vector)))
    return np.array(result)


def unpack(pairs):
    values = np.asarray(pairs)
    return values[:, 0]+1j*values[:, 1]


class PoincareGeometryTests(unittest.TestCase):
    def test_first_invariant_derivatives(self):
        with mp.workdps(40):
            for a, e, u, y in ((1., .25, 1.2, .3), (1.7, .4, .8+.07j, -.2)):
                coordinates = tuple(map(mp.mpc, (a, 0, 0, e, u, y)))
                z = complex(invariant(*coordinates))
                geometry = boundary.poincare_geometry(z, u, y, e, a)
                expected = [complex(mp.diff(invariant, coordinates,
                                             tuple(int(i == j) for i in range(6))))
                            for j in range(6)]
                np.testing.assert_allclose(geometry[1], expected[:3], rtol=2e-14, atol=1e-14)
                np.testing.assert_allclose(geometry[2], expected[3:], rtol=2e-14, atol=1e-14)

    def test_mixed_invariant_derivatives(self):
        with mp.workdps(40):
            for a, e, u, y in ((1., .25, 1.2, .3), (1.7, .4, .8+.07j, -.2)):
                coordinates = tuple(map(mp.mpc, (a, 0, 0, e, u, y)))
                z = complex(invariant(*coordinates))
                expected = np.empty((3, 3), complex)
                for i in range(3):
                    for j in range(3):
                        orders = tuple(int(d == i)+int(d == j+3) for d in range(6))
                        expected[i, j] = complex(mp.diff(invariant, coordinates, orders))
                actual = boundary.poincare_geometry(z, u, y, e, a)[3]
                np.testing.assert_allclose(actual, expected, rtol=2e-14, atol=1e-14)

    def test_lorentz_metric_signs_and_gradient_identities(self):
        a, e, u, y = 1.7, .4, 1.2, -.2
        z = invariant(a, 0, 0, e, u, y)
        _, dx, dy, mixed, gx, gy = boundary.poincare_geometry(z, u, y, e, a)
        np.testing.assert_array_equal(gx, np.array([1, -1, 1])/a**2)
        np.testing.assert_array_equal(gy, np.array([1, -1, 1])/e**2)
        self.assertAlmostEqual(np.sum(dx*dx/gx), z*z-1, places=12)
        self.assertAlmostEqual(np.sum(dy*dy/gy), z*z-1, places=12)
        np.testing.assert_allclose(mixed @ (dy/gy), z*dx, rtol=2e-14)
        np.testing.assert_allclose(mixed.T @ (dx/gx), z*dy, rtol=2e-14)
        q, _, _ = map(float, bessel_jet(e, 1., .4))
        covariant = np.array([0, -q, .4j*q])
        np.testing.assert_allclose(covariant/gy, e*e*np.array([0, q, .4j*q]))

    def test_geometry_broadcasting_and_conjugation(self):
        a, e = 1.3, .25
        u = np.array([.8, 1.2, 2.])+.04j
        y = np.array([-.3, .2, .5])
        z = invariant(a, 0, 0, e, u, y)
        geometry = boundary.poincare_geometry(z, u, y, e, a)
        self.assertEqual(geometry[1].shape, (3, 3))
        self.assertEqual(geometry[3].shape, (3, 3, 3))
        for i in range(3):
            scalar = boundary.poincare_geometry(z[i], u[i], y[i], e, a)
            for batched, single in zip(geometry[:4], scalar[:4]):
                np.testing.assert_allclose(batched[i], single, rtol=2e-14)
        conjugate = boundary.poincare_geometry(z.conjugate(), u.conjugate(), y, e, a)
        for actual, expected in zip(conjugate, geometry):
            np.testing.assert_allclose(actual, np.conjugate(expected), rtol=2e-14)

    def test_causal_chart_jacobian(self):
        with mp.workdps(40):
            for a, e, z, theta in ((1., .25, .4, .3), (1.7, .4, -2., -.7)):
                aa, ee, zz, tt = map(mp.mpf, (a, e, z, theta))

                def chart(v, h):
                    radius = mp.sqrt(aa*aa+ee*ee-2*aa*ee*v)
                    return radius*mp.cosh(h), radius*mp.sinh(h)

                jacobian = mp.matrix([[mp.diff(lambda v, h: chart(v, h)[i], (zz, tt), orders)
                                       for orders in ((1, 0), (0, 1))] for i in range(2)])
                self.assertLess(abs(mp.det(jacobian)+aa*ee), mp.mpf('1e-35'))
                u, y = map(float, chart(zz, tt))
                recovered = invariant(a, 0, 0, e, u, y)
                self.assertAlmostEqual(recovered, z, places=13)
                geometry = boundary.poincare_geometry(recovered, u, y, e, a)
                self.assertAlmostEqual(geometry[1][1], u/(a*e), places=13)


class ProfileTests(unittest.TestCase):
    def test_profile_jet_against_bessel_differentiation(self):
        for z, p, k in ((.25, 1., 0.), (1., 1., .4), (.7, 1.3, -.5)):
            with self.subTest(z=z, p=p, k=k):
                expected = np.array(list(map(float, bessel_jet(z, p, k))))
                np.testing.assert_allclose(boundary.profile_jet(z, p, k), expected, rtol=3e-13)
                self.assertLess(expected[0], 0)
                self.assertGreater(expected[1], 0)

    def test_multiprecision_profile_against_bessel_differentiation(self):
        with mp.workdps(40):
            for z, p, k in ((.25, 1., 0.), (1., 1., .4), (.7, 1.3, -.5)):
                actual = boundary.profile_mp(*map(mp.mpf, (z, p, k)))
                for value, expected in zip(actual, bessel_jet(z, p, k)):
                    self.assertLess(abs(value-expected)/abs(expected), mp.mpf('1e-35'))

    def test_scalar_wave_equation(self):
        for z, p, k in ((.25, 1., 0.), (1., 1., .4), (.7, 1.3, -.5)):
            q, dq, ddq = boundary.profile_jet(z, p, k)
            residual = z*z*(ddq-(p*p+k*k)*q)-z*dq-3*q
            self.assertLess(abs(residual)/abs(q), 2e-13)

    def test_target_covariant_hessian_and_trace(self):
        for z, p, k in ((.25, 1., 0.), (1., 1., .4), (.7, 1.3, -.5)):
            expected = covariant_target(z, p, k)
            actual = boundary.target_hessian(z, p, k)
            np.testing.assert_allclose(actual, expected, rtol=3e-12, atol=1e-12)
            self.assertLess(abs(z*z*(actual[0]-actual[3]+actual[5]))/np.linalg.norm(actual), 2e-13)
            np.testing.assert_allclose(boundary.target_hessian(z, p, -k), actual.conjugate(), rtol=2e-14)

    def test_profile_domain_validation(self):
        for z, p, k in ((0, 1, 0), (-1, 1, 0), (1, 0, 0), (1, -1, 0),
                         (np.nan, 1, 0), (1, np.inf, 0), (1, 1, np.nan), (1, 1, np.inf)):
            with self.subTest(z=z, p=p, k=k), self.assertRaises(ValueError):
                boundary.profile_jet(z, p, k)


class AngularTests(unittest.TestCase):
    def check_moment_degree(self, degree):
        with mp.workdps(35):
            for radius, p, k in ((.8, 1., .4), (1.2, 1.3, -.5), (.8, 1., 0.)):
                expected = ordinary_moments(radius, p, k)
                actual = np.array(list(boundary.angular_moments(*map(mp.mpf, (radius, p, k)))), complex)
                indices = [i for i, powers in enumerate(POWERS) if sum(powers) == degree]
                np.testing.assert_allclose(actual[indices], expected[indices], rtol=2e-11, atol=2e-12)

    def test_zeroth_angular_moment(self):
        self.check_moment_degree(0)

    def test_linear_angular_moments(self):
        self.check_moment_degree(1)

    def test_quadratic_angular_moments(self):
        self.check_moment_degree(2)

    def test_cubic_angular_moments(self):
        self.check_moment_degree(3)

    def test_symbolic_angular_polynomial_for_each_raw_structure(self):
        z, e, p, k, q, dq, t, y = -.3, .25, 1., .4, -1.3, .7, 1.2, -.2
        geometry = boundary.poincare_geometry(z, t, y, e)
        moments = [t**a*y**b for a, b in POWERS]
        for coefficient in np.eye(5):
            actual = np.array(boundary.angular_symbolic()(z, e, p, k, q, dq, *coefficient, *moments), complex)
            expected = []
            for vector in (np.array([dq, 0, 0]), np.array([0, p*q, 1j*k*q])):
                for leg in boundary.LEGS:
                    tensor = GLOBAL.raw_tensor(coefficient, geometry, leg)
                    expected.append(tensor[0, :] @ vector)
            np.testing.assert_allclose(actual, expected, rtol=2e-13, atol=2e-12)

    def test_exact_angular_against_full_raw_tensor_quadrature(self):
        with mp.workdps(35):
            for z, sector in ((.3, 'direct'), (-2., 'reflected')):
                with self.subTest(z=z, sector=sector):
                    expected = numerical_raw_angular(z, .25, 1., .4, sector)
                    actual = np.array(list(boundary.angular_exact(*map(mp.mpf, (z, .25, 1., .4)), sector)), complex)
                    np.testing.assert_allclose(actual, expected, rtol=3e-10, atol=2e-11)

    def test_angular_fourier_conjugation_and_zero_mode_parity(self):
        with mp.workdps(35):
            for sector, z in (('direct', '.3'), ('reflected', '-2')):
                args = tuple(map(mp.mpf, (z, '.25', '1', '.4')))
                positive = np.array(list(boundary.angular_exact(*args, sector)), complex)
                negative = np.array(list(boundary.angular_exact(*args[:3], -args[3], sector)), complex)
                np.testing.assert_allclose(negative, positive.conjugate(), rtol=2e-14)
                zero = np.array(list(boundary.angular_exact(*args[:3], mp.mpf(0), sector)), complex)
                np.testing.assert_array_equal(zero[[2, 4, 8, 10]], np.zeros(4))
                np.testing.assert_array_equal(zero.imag, np.zeros(12))

    def test_wrong_source_time_raising_sign_is_detected(self):
        for z, sector in ((.3, 'direct'), (-2., 'reflected')):
            expected = numerical_raw_angular(z, .25, 1., 0., sector)
            wrong = boundary.angular_flux(z, .25, 1., 0., 192, 6., sector, wrong_time_sign=True)
            np.testing.assert_allclose(wrong[:6], expected[:6], rtol=2e-10, atol=2e-11)
            np.testing.assert_allclose(wrong[6:], -expected[6:], rtol=2e-10, atol=2e-11)
            self.assertGreater(np.linalg.norm(wrong[6:]-expected[6:]), .1*np.linalg.norm(expected))

    def test_earlier_observation_discontinuity_sign_from_complex_tensor(self):
        e, theta = .25, .4
        for z, sector in ((.3, 'direct'), (-2., 'reflected')):
            radius = np.sqrt(1+e*e-2*e*z)
            u, y = radius*np.cosh(theta), radius*np.sinh(theta)
            # t_observation - t_source - i*eta gives u + i*eta here.
            shifted_time = u+1e-9j
            zz = invariant(1., 0, 0, e, shifted_time, y)
            self.assertLess(zz.imag, 0)
            geometry = boundary.poincare_geometry(zz, shifted_time, y, e)
            coefficients = GLOBAL.raw_coefficients(zz, *GLOBAL.closed_derivatives((1+zz)/2))
            real_geometry = boundary.poincare_geometry(z, u, y, e)
            weight = ((1+z)**-4.5*(1-z)**-2.5 if sector == 'direct'
                      else (z*z-1)**-4.5)
            sharp_coefficients = -weight*GLOBAL.smooth_polynomials(z, sector)
            for leg in boundary.LEGS:
                actual = -2*np.imag(GLOBAL.raw_tensor(coefficients, geometry, leg))
                expected = GLOBAL.raw_tensor(sharp_coefficients, real_geometry, leg)
                error = np.max(abs(actual-expected))/np.max(abs(expected))
                self.assertLess(error, 2e-7)


class ExactSpectralTests(unittest.TestCase):
    def test_direct_exact_polynomial_moments(self):
        with mp.workdps(45):
            degree = 8
            nodes = [mp.cos(mp.pi*j/degree) for j in range(degree+1)]
            values = [mp.matrix([1, z, z**6, z**7, z**8]) for z in nodes]
            moments = [mp.pi*mp.mpf(q.numerator)/q.denominator
                       for q in GLOBAL.jacobi_moments_over_pi(degree)]
            # Analytically continued beta integrals annihilate degrees < 6.
            expected = mp.matrix([0, 0, mp.pi, -2*mp.pi, 11*mp.pi/2])
            self.assertLess(mp.norm(boundary.exact_spectral(values, moments)-expected), mp.mpf('1e-35'))

    def test_halfline_polynomials_and_highest_cosine_mode(self):
        with mp.workdps(45):
            degree = 16
            nodes = [mp.cos(mp.pi*j/degree) for j in range(degree+1)]
            values = [mp.matrix([((1+x)/2)**n for n in range(9)]+[mp.chebyt(degree, x)]) for x in nodes]
            moments = [mp.mpf(q.numerator)/q.denominator for q in GLOBAL.halfline_moments(degree)]
            expected = mp.matrix([mp.mpf(2)/(2*n-7) for n in range(9)]+[moments[-1]])
            actual = boundary.exact_spectral(values, moments)
            self.assertLess(mp.norm(actual-expected), mp.mpf('1e-30'))


class PreciseFluxTests(unittest.TestCase):
    def test_modest_precise_flux_against_independent_target(self):
        previous_precision = mp.mp.dps
        row = boundary.precise_flux(.25, 1, 0, degree=16, tail_order=64, dps=30)
        self.assertEqual(mp.mp.dps, previous_precision)
        actual, radial, mixed = (unpack(row[key]) for key in ('components', 'radial', 'mixed'))
        expected = covariant_target(1., 1., 0.)
        np.testing.assert_allclose(actual, radial+mixed, rtol=2e-14, atol=1e-14)
        sectors = sum(unpack(row[key]) for key in ('direct', 'reflected_near', 'tail'))
        np.testing.assert_allclose(np.concatenate((radial, mixed)), sectors, rtol=2e-13, atol=1e-13)
        np.testing.assert_allclose(unpack(row['target']), expected, rtol=2e-13)
        self.assertTrue(np.all(np.isfinite(actual)))
        self.assertLess(abs(actual[0]-actual[3]+actual[5])/np.linalg.norm(actual), 1e-7)
        np.testing.assert_array_equal(actual[[2, 4]], np.zeros(2))
        np.testing.assert_array_equal(actual.imag, np.zeros(6))
        self.assertLess(actual[1].real, 0)
        self.assertLess(mixed[1].real, 0)
        error = np.linalg.norm(actual-expected)/np.linalg.norm(expected)
        # A finite-cutoff regression band against the independently derived
        # Hessian, not a fitted normalization or a boundary-limit certificate.
        self.assertGreater(error, .1)
        self.assertLess(error, .2)
        wrong_sign_error = np.linalg.norm(radial-mixed-expected)/np.linalg.norm(expected)
        self.assertGreater(wrong_sign_error, error)


class EuclideanControlTests(unittest.TestCase):
    def test_angular_moments_by_circle_quadrature(self):
        nodes, weights = np.polynomial.legendre.leggauss(96)
        angle, weights = np.pi*(nodes+1), np.pi*weights
        with mp.workdps(35):
            for radius, p, k in ((.8, 1., 0.), (1.3, .7, .4)):
                t, y = radius*np.cos(angle), radius*np.sin(angle)
                phase = np.exp(1j*(p*t+k*y))
                reference = [np.sum(weights*phase*t**a*y**b) for a, b in POWERS]
                actual = list(boundary.euclidean_moments(*map(mp.mpf, (radius, p, k))))
                np.testing.assert_allclose(np.array(actual, complex), reference, rtol=1e-11, atol=1e-13)

    def test_euclidean_polynomial_from_independent_geometry(self):
        with mp.workdps(35):
            coords = tuple(map(mp.mpf, (1, 0, 0, .25, .8, .3)))
            def euclidean_invariant(a, t, x, e, u, y):
                return (a*a+e*e+(x-y)**2+(t-u)**2)/(2*a*e)
            z = float(euclidean_invariant(*coords))
            first = [float(mp.diff(euclidean_invariant, coords, tuple(int(i == j) for i in range(6)))) for j in range(6)]
            mixed = np.array([[float(mp.diff(euclidean_invariant, coords, tuple(int(d == i)+int(d == j+3) for d in range(6)))) for j in range(3)] for i in range(3)])
            geometry = (np.asarray(z), np.array(first[:3]), np.array(first[3:]), mixed, np.ones(3), np.ones(3)/.25**2)
            p, k, q, dq = 1., .4, -1.3, .7
            moments = [.8**a*.3**b for a, b in POWERS]
            for coefficient in np.eye(5):
                actual = np.array(boundary.angular_symbolic(True)(z, .25, p, k, q, dq, *coefficient, *moments), complex)
                reference = []
                for vector in (np.array([dq, 0, 0]), np.array([0, 1j*p*q, 1j*k*q])):
                    for leg in boundary.LEGS:
                        reference.append(GLOBAL.raw_tensor(coefficient, geometry, leg)[0, :] @ vector)
                np.testing.assert_allclose(actual, reference, rtol=2e-12, atol=1e-11)

    def test_euclidean_to_lorentzian_flux(self):
        reference = boundary.precise_flux(.25, 1., .4, degree=24, tail_order=96, dps=30)
        actual = boundary.euclidean_flux(.25, 1., .4, order=16, dps=30)
        self.assertLess(boundary.refinement(actual, reference), 1e-4)
        value = unpack(actual['euclidean'])
        wick = np.array([1, 1j, 1, -1, 1j, 1])
        np.testing.assert_allclose(unpack(actual['components']), -wick*(value[:6]+value[6:]), rtol=1e-13)
        self.assertGreater(np.linalg.norm(unpack(actual['components'])+unpack(reference['components'])), 1.)


if __name__ == '__main__':
    unittest.main()
