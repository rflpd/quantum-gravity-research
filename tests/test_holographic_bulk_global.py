"""Local continuation and isolated-join checks, not a full-fold certificate."""

from fractions import Fraction
from pathlib import Path
import math
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_bulk_global as bulk


def hypergeometric_jet(x):
    def algebraic(t):
        return 3*(2*t-3)/(32*mp.pi*t**mp.mpf('2.5')*mp.sqrt(t-1))

    # Differentiate 2F1 by its parameter-shift identity to avoid expensive
    # numerical differentiation of the continued hypergeometric function.
    return [complex(mp.diff(algebraic, x, n)
                    - 3/(10*mp.pi)*(-1)**n*mp.rf(2, n)*mp.rf(4, n)
                    /mp.rf(mp.mpf('3.5'), n)
                    *mp.hyp2f1(2+n, 4+n, mp.mpf('3.5')+n, 1-x))
            for n in range(3)]


def parallel_coefficients(z, g, gp, gpp):
    x = (1+z)/2
    d = x*(x-1)
    g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
    g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
    return np.asarray((g1, 4*g5-3*g4, g3, g4, g5))


def relative_error(actual, expected):
    return np.max(np.abs(np.asarray(actual)-expected))/max(
        float(np.max(np.abs(expected))), 1e-12)


class ExactMomentTests(unittest.TestCase):
    def test_half_gamma_and_extended_rationals(self):
        with mp.workdps(60):
            for n in range(-6, 9):
                with self.subTest(n=n):
                    q = bulk.half_gamma(n)
                    self.assertIsInstance(q, Fraction)
                    expected = mp.gamma(mp.mpf(n)+mp.mpf('.5'))/mp.sqrt(mp.pi)
                    self.assertLess(abs(mp.mpf(q.numerator)/q.denominator-expected),
                                    mp.mpf('1e-50'))
                    np.testing.assert_allclose(bulk.rational_long(q),
                                               np.longdouble(str(expected)), rtol=1e-18)

    def test_shifted_chebyshev_polynomials(self):
        self.assertEqual(bulk.shifted_polynomials(0), ((1,),))
        self.assertEqual(bulk.shifted_polynomials(3),
                         ((1,), (-1, 2), (1, -8, 8), (-1, 18, -48, 32)))
        for degree, coefficients in enumerate(bulk.shifted_polynomials(10)):
            for v in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
                actual = sum(c*v**k for k, c in enumerate(coefficients))
                expected = np.polynomial.chebyshev.chebval(float(2*v-1),
                                                         [0]*degree+[1])
                self.assertEqual(float(actual), expected)

    def test_jacobi_exact_zeros_and_low_moments(self):
        self.assertEqual(bulk.jacobi_moments_over_pi(10),
                         (Fraction(0),)*6 + tuple(map(Fraction, (32, -128, 448, -1152, 2720))))

    def test_jacobi_moments_against_continued_beta(self):
        with mp.workdps(60):
            for left, right in ((0, 0), (1, 2), (4, 2)):
                for degree, actual in enumerate(bulk.jacobi_moments_over_pi(9, left, right)):
                    with self.subTest(left=left, right=right, degree=degree):
                        coefficients = mp.taylor(lambda v: mp.chebyt(degree, 2*v-1), 0, degree)
                        expected = sum(c*mp.gamma(k+mp.mpf('.5')-left)
                                       *mp.gamma(mp.mpf('.5')-right)
                                       *mp.rgamma(k+1-left-right)
                                       for k, c in enumerate(coefficients))
                        expected /= 2**(left+right)*mp.pi
                        self.assertLess(abs(mp.mpf(actual.numerator)/actual.denominator-expected),
                                        mp.mpf('1e-45'))

    def test_halfline_moments_reproduce_monomial_finite_parts(self):
        # v**k = ((1+x)/2)**k; its finite part is 1/(k+1/2-power).
        for power in (0, 2, 4):
            for degree in range(9):
                polynomial = [math.comb(degree, k)/2**degree for k in range(degree+1)]
                coefficients = np.polynomial.chebyshev.poly2cheb(polynomial)
                actual = sum(Fraction(float(c))*moment for c, moment in
                             zip(coefficients, bulk.halfline_moments(degree, power)))
                self.assertEqual(actual, Fraction(2, 2*degree+1-2*power))

    def test_cosine_transform_all_modes_and_endpoint_weights(self):
        degree = 12
        nodes = np.cos(bulk.PI_LONG*np.arange(degree+1, dtype=np.longdouble)/degree)
        values = np.polynomial.chebyshev.chebvander(nodes, degree)
        actual = bulk.cosine_coefficients(values)
        self.assertEqual(actual.dtype, np.dtype(np.longdouble))
        np.testing.assert_allclose(actual, np.eye(degree+1), rtol=0, atol=2e-17)
        np.testing.assert_allclose(values @ actual, values, rtol=0, atol=5e-17)


class KernelTests(unittest.TestCase):
    def test_closed_complex_kernel_and_two_derivatives(self):
        with mp.workdps(60):
            for x in (1.4+.2j, .3+.04j, -.5+.03j, -1.5+.02j, -.2-.07j):
                with self.subTest(x=x):
                    expected = hypergeometric_jet(mp.mpc(x))
                    np.testing.assert_allclose(bulk.closed_derivatives(x), expected,
                                               rtol=2e-11, atol=1e-13)

    def test_kernel_and_raw_tensor_conjugation(self):
        x = np.array([1.4+.2j, .3+.04j, -.5+.03j, -1.5+.02j])
        np.testing.assert_allclose(bulk.closed_derivatives(x.conjugate()),
                                   np.conjugate(bulk.closed_derivatives(x)), rtol=2e-14)
        geometry = bulk.join.invariant_geometry((0., 2.1, -.2), .03, bulk.OBSERVATION)
        conjugate_geometry = tuple(np.conjugate(a) for a in geometry)
        z = geometry[0]
        coefficients = bulk.raw_coefficients(z, *bulk.closed_derivatives((1+z)/2))
        conjugate_coefficients = bulk.raw_coefficients(z.conjugate(),
                                                       *bulk.closed_derivatives((1+z.conjugate())/2))
        for leg in bulk.join.LEGS:
            np.testing.assert_allclose(bulk.raw_tensor(conjugate_coefficients, conjugate_geometry, leg),
                                       bulk.raw_tensor(coefficients, geometry, leg).conjugate(), rtol=2e-13)

    def test_raw_coefficients_from_parallel_basis_for_arbitrary_jets(self):
        for z in (.3+.2j, -2+.1j, 2.4):
            for jet in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                with self.subTest(z=z, jet=jet):
                    a, b, c, d, e = parallel_coefficients(z, *jet)
                    norm2 = z*z-1
                    expected = (a, b/norm2**2+2*c/(1+z)**2+4*e/(norm2*(1+z)),
                                c, d/norm2, -c/(1+z)-e/norm2)
                    np.testing.assert_allclose(bulk.raw_coefficients(z, *jet), expected,
                                               rtol=2e-13, atol=2e-14)

    def test_raw_tensor_against_hypergeometric_parallel_tensor(self):
        with mp.workdps(60):
            for z in (.4, -2., -4.):
                r, y, _ = bulk.fermi_point(z, .3)
                geometry = bulk.join.invariant_geometry((0., r, y), .025, bulk.OBSERVATION)
                zz = geometry[0]
                x = mp.mpc(complex((1+zz)/2))
                jet = hypergeometric_jet(x)
                reference = parallel_coefficients(zz, *jet)
                actual = bulk.raw_coefficients(zz, *bulk.closed_derivatives((1+zz)/2))
                for leg in bulk.join.LEGS:
                    expected = bulk.ward.bitensor(reference, *geometry, leg)
                    self.assertLess(relative_error(bulk.raw_tensor(actual, geometry, leg), expected), 1e-10)

    def test_direct_polynomial_discontinuity(self):
        for z in (-.7, -.2, .3, .8):
            with self.subTest(z=z):
                zz = z+1e-10j
                actual = -2*np.imag(bulk.raw_coefficients(zz, *bulk.closed_derivatives((1+zz)/2)))
                expected = bulk.smooth_polynomials(z, 'direct')/(1+z)**4.5/(1-z)**2.5
                np.testing.assert_allclose(actual, expected, rtol=2e-8, atol=1e-10)

    def test_reflected_scalar_and_polynomial_discontinuity(self):
        for z in (-1.4, -2., -4.):
            with self.subTest(z=z):
                zz = z+1e-10j
                jet = bulk.closed_derivatives((1+zz)/2)
                self.assertAlmostEqual(float(-2*np.imag(jet[0]))/(9*z/(2*(z*z-1)**2.5)), 1., places=8)
                actual = -2*np.imag(bulk.raw_coefficients(zz, *jet))
                expected = bulk.smooth_polynomials(z, 'reflected')/(z*z-1)**4.5
                np.testing.assert_allclose(actual, expected, rtol=2e-8, atol=1e-11)

    def test_raw_tensor_symmetry_and_both_traces(self):
        geometry = bulk.join.invariant_geometry((0., 2.1, -.2), .03, bulk.OBSERVATION)
        z = geometry[0]
        coefficients = bulk.raw_coefficients(z, *bulk.closed_derivatives((1+z)/2))
        tensors = {}
        for i, j in bulk.join.LEGS:
            tensor = bulk.raw_tensor(coefficients, geometry, (i, j))
            tensors[i, j] = tensor
            np.testing.assert_allclose(tensor, tensor.T, rtol=2e-13, atol=1e-13)
            np.testing.assert_allclose(tensor, bulk.raw_tensor(coefficients, geometry, (j, i)),
                                       rtol=2e-13, atol=1e-13)
            self.assertLess(abs(np.sum(np.diag(tensor)/geometry[5]))/np.max(abs(tensor)), 1e-11)
        trace = sum(tensors[i, i]/geometry[4][i] for i in range(3))
        self.assertLess(np.max(abs(trace))/max(np.max(abs(t)) for t in tensors.values()), 1e-11)


class ChartAndContractionTests(unittest.TestCase):
    def test_fermi_invariant_and_right_wedge(self):
        for observation in ((.6, 2.4, .35), (.8, 2.4, -.2)):
            t, rx, yx = observation
            for z in (-8., -1., 0., 1.):
                theta = np.array([-2., -.4, 0., .7, 2.])
                r, y, measure = bulk.fermi_point(z, theta, observation)
                invariant = rx*r*np.cosh(y-yx)-np.sqrt(rx*rx-1)*np.sqrt(r*r-1)*np.cosh(t)
                np.testing.assert_allclose(invariant, z, rtol=0, atol=2e-11)
                self.assertTrue(np.all(r > 1))
                self.assertTrue(np.all(measure > 0))

    def test_fermi_jacobian_by_independent_differences(self):
        step = 1e-5
        for z, theta in ((-.4, .3), (-2., -.5), (.8, .7)):
            r, _, measure = bulk.fermi_point(z, theta)
            dz = (np.array(bulk.fermi_point(z+step, theta)[:2])
                  - np.array(bulk.fermi_point(z-step, theta)[:2]))/(2*step)
            dt = (np.array(bulk.fermi_point(z, theta+step)[:2])
                  - np.array(bulk.fermi_point(z, theta-step)[:2]))/(2*step)
            self.assertAlmostEqual(r*abs(np.linalg.det(np.stack((dz, dt), axis=1)))/measure, 1., places=8)

    def test_implemented_domain_validation(self):
        for t in (-.8, 0., .2):
            with self.subTest(t=t), self.assertRaisesRegex(ValueError, 'post-boundary'):
                bulk.fermi_point(.3, .2, (t, 2.4, .35))
            with self.subTest(t=t), self.assertRaisesRegex(ValueError, 'post-boundary'):
                bulk.angular_extended(.3, 16, 4., 'direct', (t, 2.4, .35))
        for degree in (-1, 0, 1):
            for function in (bulk.post_boundary_join, bulk.critical_join):
                with self.subTest(function=function.__name__, degree=degree), self.assertRaises(ValueError):
                    function(degree, 16)
        for limit in (0., -1., np.nan, np.inf):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                bulk.post_boundary_join(4, 16, limit)
        for z, rx, yx in ((-.1, 2.4, .35), (1.1, 2.4, .35), (np.nan, 2.4, .35),
                          (np.inf, 2.4, .35), (.4, 1., .35), (.4, np.inf, .35),
                          (.4, 2.4, np.nan)):
            with self.subTest(z=z, rx=rx, yx=yx), self.assertRaises(ValueError):
                bulk.critical_angular(z, 16, rx, yx)
        with self.assertRaisesRegex(ValueError, 'Unknown causal sector'):
            bulk.smooth_polynomials(.3, 'unknown')

    def test_critical_chart_invariant_and_measure(self):
        z, rx, yx = .4, 2.4, .35
        with patch.object(bulk, 'contract_extended', wraps=bulk.contract_extended) as contraction:
            bulk.critical_angular(z, 32, rx, yx)
        _, r, y, x2, measure, weights, _, observation = contraction.call_args.args
        invariant = rx*r*np.cosh(y-yx)-rx*x2
        np.testing.assert_allclose(invariant, z, rtol=0, atol=2e-12)
        self.assertTrue(np.all(x2 > 0))
        self.assertAlmostEqual(float(observation[0]), math.atanh(1/rx))
        v, base_weights = bulk.join.surface.quadrature(32, (-1., 1.))
        w = v/(1-v*v)
        np.testing.assert_allclose(weights, base_weights*(1+v*v)/(1-v*v)**2, rtol=2e-14)

        def chart(zz, ww):
            xx2 = (rx*rx*(1+ww*ww)-zz*zz)/(2*rx*zz)
            xx0 = (rx*rx*(1+ww*ww)+zz*zz)/(2*rx*zz)
            return np.array([np.sqrt(1+xx2*xx2), yx+np.arctanh(ww/xx0)])

        for i in (8, 16, 24):
            h = 1e-5
            dz = (chart(z+h, w[i])-chart(z-h, w[i]))/(2*h)
            dw = (chart(z, w[i]+h)-chart(z, w[i]-h))/(2*h)
            expected = r[i]*abs(np.linalg.det(np.stack((dz, dw), axis=1)))
            self.assertAlmostEqual(float(expected/measure[i]), 1., places=8)

    def test_critical_endpoint_against_independent_source_integral(self):
        with mp.workdps(50):
            def density(s):
                if s == 0 or s == 2:
                    return mp.mpf(0)
                return (mp.exp(-s-1/s-1/(2-s))*(2*mp.cosh(s+mp.mpf('.5'))**2+1)
                        /(8*mp.sinh(s+mp.mpf('.5'))**5))

            source = mp.quad(density, [0, mp.mpf('.5'), 1, 2])
            for rx, yx in ((2.4, .35), (1.8, -.2)):
                a = mp.mpf(bulk.join.prepared.BALL)
                scale = ((1+a*a)*mp.cosh(yx)+1-a*a)/(2*a)
                tt = float(-15*source/(rx*scale**3))
                n = rx*rx-1
                expected = tt*np.array([1, 1/n, 0, 1/n**2, 0, 0])
                np.testing.assert_allclose(bulk.critical_endpoint(rx, yx), expected, rtol=1e-8, atol=1e-15)
                np.testing.assert_array_equal(bulk.critical_angular(0, 96, rx, yx),
                                              bulk.critical_endpoint(rx, yx))

    def test_critical_endpoint_limit_from_positive_z(self):
        endpoint = bulk.critical_endpoint()
        self.assertGreater(np.max(abs(endpoint)), 1e-5)
        errors = [relative_error(bulk.critical_angular(z, 96), endpoint)
                  for z in (.03, .01, .003, .001)]
        self.assertTrue(all(b < a/2 for a, b in zip(errors, errors[1:])))
        self.assertLess(errors[-1], .005)

    def test_collapsed_angular_against_full_tensor(self):
        for sector, z in (('direct', -.4), ('direct', .3), ('reflected', -2.)):
            with self.subTest(sector=sector, z=z):
                expected = bulk.angular_smooth(z, 64, 4., sector)
                actual = bulk.angular_extended(z, 64, 4., sector)
                np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-14)

    def test_wrong_angular_parity_is_detected(self):
        for sector, z in (('direct', .3), ('reflected', -2.)):
            expected = bulk.angular_smooth(z, 64, 4., sector)
            wrong = bulk.angular_extended(z, 64, 4., sector, wrong_y_parity=True)
            self.assertGreater(relative_error(wrong, expected), .01)


class IsolatedJoinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.post = [bulk.post_boundary_join(d, 96) for d in (32, 48)]
        cls.critical = [bulk.critical_join(d, 96) for d in (16, 24)]

    def assert_trace_small(self, row):
        components = np.asarray(row['components'])
        rx = row['observation'][1]
        terms = components[[0, 3, 5]]/np.array([-(rx*rx-1), 1/(rx*rx-1), rx*rx])
        self.assertLess(abs(np.sum(terms))/max(np.max(abs(terms)), 1e-12), 1e-7)

    def test_post_degree_refinement_and_sector_sum(self):
        self.assertLess(relative_error(self.post[0]['components'], np.array(self.post[1]['components'])), 1e-4)
        for row in self.post:
            np.testing.assert_allclose(row['components'], np.array(row['direct'])+row['reflected'],
                                       rtol=2e-14, atol=1e-15)
            self.assertGreater(np.max(np.abs(row['direct'])), 1e-8)
            self.assertGreater(np.max(np.abs(row['reflected'])), 1e-8)
            self.assert_trace_small(row)

    def test_critical_degree_refinement(self):
        self.assertLess(relative_error(self.critical[0]['components'],
                                      np.array(self.critical[1]['components'])), 1e-4)
        for row in self.critical:
            self.assertGreater(np.max(np.abs(row['components'])), 1e-8)
            self.assert_trace_small(row)

    def test_independent_angular_refinement(self):
        for coarse, fine in ((self.post[1], bulk.post_boundary_join(48, 144)),
                             (self.critical[1], bulk.critical_join(24, 144))):
            self.assertLess(relative_error(coarse['components'], np.array(fine['components'])), 1e-4)
            self.assert_trace_small(fine)

    def test_wrong_zero_endpoint_fails_despite_small_trace(self):
        np.testing.assert_array_equal(bulk.critical_angular(0, 96, wrong_zero_endpoint=True), np.zeros(6))
        wrong = [bulk.critical_join(d, 96, wrong_zero_endpoint=True) for d in (16, 24)]
        self.assertGreater(relative_error(wrong[0]['components'], np.array(wrong[1]['components'])), .1)
        for row, correct in zip(wrong, self.critical):
            self.assertGreater(relative_error(row['components'], np.array(correct['components'])), 1.)
            self.assert_trace_small(row)


if __name__ == '__main__':
    unittest.main()
