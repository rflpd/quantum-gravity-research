"""Cauchy pole algebra, bank conventions and auxiliary scalar jet controls."""

import sys
from pathlib import Path
import unittest

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_compact_scalar as scalar


class ScalarEndpointTests(unittest.TestCase):
    def test_rational_decomposition(self):
        r, w = sp.symbols('r w', nonzero=True)
        split = ((r-w)**-3+(r+w)**-3)/(8*r**3) \
                +3*((r-w)**-2+(r+w)**-2)/(16*r**4) \
                +3*((r-w)**-1+(r+w)**-1)/(16*r**5)
        self.assertEqual(sp.factor(split-(r*r-w*w)**-3), 0)

    def test_time_derivative_recursion(self):
        r, e, h = .9, .05, 1e-6
        actual = scalar.time_integrals(r, e, 96)
        up = scalar.time_integrals(np.sqrt(r*r+h), e, 96)
        down = scalar.time_integrals(np.sqrt(r*r-h), e, 96)
        np.testing.assert_allclose((up[:3]-down[:3])/(2*h), actual[[1, 3, 4]], rtol=2e-6, atol=1e-6)
        up, down = scalar.time_integrals(r, e+h, 96), scalar.time_integrals(r, e-h, 96)
        np.testing.assert_allclose((up[:3]-down[:3])/(2*h), actual[[2, 4, 5]], rtol=2e-6, atol=1e-6)

    def test_cauchy_discontinuity(self):
        center = .92
        lower = scalar.cauchy_jets(center, 0., 96, 1)
        upper = scalar.cauchy_jets(center, 0., 96, -1)
        expected = 2j*np.pi*scalar.pair.bump_jet(center, 1., .3)
        np.testing.assert_allclose(upper-lower, expected, rtol=1e-13, atol=1e-12)

    def test_bank_derivative_parity(self):
        lower, upper = (scalar.time_integrals(.9, .03, 96, bank) for bank in (1, -1))
        parity = np.array([1, 1, -1, 1, -1, 1])
        np.testing.assert_allclose(upper, lower.conj()*parity, rtol=1e-13, atol=1e-12)

    def test_regular_branch_at_zero(self):
        value = scalar.time_integrals(0., 0., 96)
        self.assertTrue(np.all(np.isfinite(value)))
        self.assertLess(abs(value[5]+14*value[1]), 1e-11)

    def test_overlap_of_representations(self):
        r, e = .35, .05
        s, weights = scalar.ward.legendre(384, (.7, 1.3))
        w = s+1j*e
        d = r*r-w*w
        weight = weights*scalar.pair.bump_jet(s, 1., .3)[:, 0]
        expected = np.array([np.dot(weight, v) for v in (d**-3, -3*d**-4, 6j*w*d**-4,
                              12*d**-5, -24j*w*d**-5, -6*d**-4-48*w*w*d**-5)])
        np.testing.assert_allclose(scalar.time_integrals(r, e, 96), expected, rtol=1e-8, atol=1e-8)

    def test_exact_advanced_discontinuity(self):
        lower = scalar.plane_jet(.8, 0., 1.6, 64, 96)
        expected = scalar.pair.plane_jet((0., .8, 1.6), 384)
        for actual, reference in zip(lower, expected):
            np.testing.assert_allclose(-2*actual.imag, reference, rtol=1e-8, atol=1e-8)

    def test_external_panel_measure(self):
        nodes, weights = scalar.external_rule(0., 1.2, 64)
        old_nodes, old_weights = scalar.pair.source_rule(384)
        for power in range(3):
            self.assertAlmostEqual(np.dot(weights, nodes**power), np.dot(old_weights, old_nodes**power), places=11)

    def test_full_join_derivative_sign(self):
        point = (0., 2.4, .35)
        plane, jacobian = scalar.pair.plane_coordinates(point)
        lower, upper = (scalar.plane_jet(plane[1], 0., plane[2], 64, 96, bank)[1] for bank in (1, -1))
        gradient_jump = jacobian.T@(upper-lower)
        exact_gradient = scalar.pair.rindler_jet(point, 768)[1]
        tensor = scalar.join.source_hessian(*point)[2]
        raised = tensor*scalar.ward.outer(1/scalar.ward.metric(np.array(point[1])),
                                         1/scalar.ward.metric(np.array(point[1])))
        actual = 1j*raised[0]@gradient_jump
        expected = -raised[0]@exact_gradient
        self.assertGreater(abs(expected), 1e-10)
        np.testing.assert_allclose(actual, expected, rtol=1e-8, atol=1e-12)

    def test_normal_hessian_no_leading_source_flux(self):
        rho = sp.Symbol('rho', positive=True)
        a, b, c, d = sp.symbols('a b c d')
        n = 1-rho*rho
        f = a/rho+b*rho+rho**3*(c*sp.log(rho)+d)
        h = sp.diff(f, rho, 2)-(-1/rho+rho/n)*sp.diff(f, rho)-f/(rho*rho*n)
        expected = rho*(-2*b+8*c*sp.log(rho)+6*c+8*d)
        self.assertEqual(sp.limit((h-expected)/rho, rho, 0), 0)
        normal_flux = -rho*n*n*h*(3*rho*rho)
        self.assertEqual(sp.limit(normal_flux/rho**3, rho, 0), 0)

    def test_input_validation(self):
        for r, e, n, bank in ((-1., .1, 32, 1), (.1, -.1, 32, 1), (.1, .1, 1, 1), (.1, .1, 32, 0)):
            with self.assertRaises(ValueError):
                scalar.time_integrals(r, e, n, bank)
        with self.assertRaises(ValueError):
            scalar.pole_terms(3, 0)


if __name__ == '__main__':
    unittest.main()
