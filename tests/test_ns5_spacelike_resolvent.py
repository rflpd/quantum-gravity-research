from pathlib import Path
import sys
import unittest

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import ns5_spacelike_resolvent as control


class ResolventTests(unittest.TestCase):
    def test_quadrature_positive_and_moments(self):
        for order in (16, 24):
            for cutoff in (128., 192., 256.):
                z, w = control.quadrature(order, cutoff)
                self.assertTrue(np.all(w > 0))
                self.assertLess(abs(w.sum()/cutoff-1), 1e-14)
                self.assertLess(abs(w@z/(cutoff**2/2)-1), 1e-14)
        with self.assertRaises(ValueError):
            control.quadrature(24, 200.)

    def test_flat_and_zero_frequency_benchmarks(self):
        rows = control.controls()
        self.assertLess(max(r['relative_error'] for r in rows['flat_radial']), 1e-9)
        self.assertLess(max(v for r in rows['flat_spacelike'] for v in r['errors'].values()), 1e-8)
        self.assertLess(max(rows['zero'].values()), 1e-9)

    def test_riccati_comparison_and_positivity(self):
        for zeta in (.01, .5, 3., 100.):
            r = control.elliptic(zeta)
            m = r['metadata']
            self.assertTrue(m['positive'])
            self.assertLess(m['invariant_violation'], 1e-9)
            self.assertLessEqual(m['max_free_ratio'], 1+1e-9)
            self.assertLess(m['jump_residual'], 1e-12)

    def test_flat_derivatives_by_finite_difference(self):
        m, d, t, step = .7, .6, .13, 2e-5
        value = lambda tt, dd: control.flat_exact(m, dd, tt)['W']
        ref = control.flat_exact(m, d, t)
        tt = -(value(t+step, d)-2*value(t, d)+value(t-step, d))/step**2
        xx = -(value(t, d+step)-2*value(t, d)+value(t, d-step))/step**2
        tx = (value(t+step, d+step)-value(t+step, d-step)
              -value(t-step, d+step)+value(t-step, d-step))/(4*step**2)
        np.testing.assert_allclose([ref['tt'], ref['xx'], ref['tx'], ref['xt']], [tt, xx, tx, tx], atol=1e-6, rtol=0)
        self.assertLess(ref['tx'], 0)

    def test_independent_temporal_square(self):
        z, w = leggauss(128)
        t = control.harvest.H*z
        wa = w*control.harvest.H*control.harvest.bump_density(t)
        for gA, gB in control.harvest.GAPS:
            G, delta = gA+gB, gA-gB
            u, wt = control.harvest.triangle_weights(G, 96)
            reduced = -2*np.exp(1j*G*control.harvest.T0)*np.sum(wt*np.cos(delta*u/2)*(1+.3*u*u))
            phase = np.exp(1j*(gA*t[:, None]+gB*t[None, :]+G*control.harvest.T0))
            direct = -np.sum(wa[:, None]*wa[None, :]*phase*(1+.3*(t[:, None]-t[None, :])**2))
            self.assertLess(abs(reduced-direct), 1e-10)

    def test_tail_envelope_positive_decreasing(self):
        values = [control.tail_envelope(k) for k in (128., 192., 256.)]
        self.assertTrue(all(v['derivative_tail'] > 0 for v in values))
        self.assertGreater(values[0]['M_tail'], values[1]['M_tail'])
        self.assertGreater(values[1]['M_tail'], values[2]['M_tail'])
        self.assertLess(values[-1]['M_tail'], 1e-9)
        self.assertAlmostEqual(values[-1]['margin'], .12)
        with self.assertRaises(ValueError):
            control.tail_envelope(.5)

    def test_invalid_geometry_rejected(self):
        with self.assertRaises(ValueError):
            control.elliptic(-.1)
        with self.assertRaises(ValueError):
            control.elliptic(.5, points={1: (np.array([.5]), np.array([.7]))})

    def test_wick_combination_against_temporal_square(self):
        space = 64
        row = dict(arrays={f'left_{space}': np.ones(space), f'right_{space}': np.ones(space),
                           f'dleft_{space}': np.full(space, 2.), f'dright_{space}': np.full(space, -3.),
                           'denominator': np.asarray(1.)})
        result = control.response(np.array([1.]), np.array([np.pi]), [row], space=space)
        z, w = leggauss(128)
        t = control.harvest.H*z
        wa = w*control.harvest.H*control.harvest.bump_density(t)
        u = t[:, None]-t[None, :]
        # xx=-6cosh(u), tt=-cosh(u), tx=-3sinh(u), xt=-2sinh(u).
        wick = 37*np.cosh(u)**2-13*np.sinh(u)**2
        spatial_norm = np.prod([control.harvest.spatial_nodes(space, c)[1].sum()
                                for c in control.harvest.CENTERS])
        for actual in result['responses']:
            gA, gB = actual['gaps']
            phase = np.exp(1j*(gA*t[:, None]+gB*t[None, :]+(gA+gB)*control.harvest.T0))
            expected = -spatial_norm*np.sum(wa[:, None]*wa[None, :]*phase*wick)/(2*np.prod(result['Z']))
            self.assertLess(abs(control.harvest.unpack(actual['M'])-expected), 1e-9)

    def test_analytic_tail_dominates_integrated_envelope(self):
        for K in (1., 16., 128., 192., 256.):
            bound = control.tail_envelope(K)
            m, C = bound['margin'], bound['C']
            # Shift the integration origin so exponentially small tails remain resolved.
            value = C*np.exp(-m*K)*quad(lambda s: np.exp(-m*s)*(K+s+4+4/(K+s)),
                                        0, np.inf, epsabs=1e-11, epsrel=1e-12)[0]
            self.assertLessEqual(value, bound['derivative_tail']*(1+1e-12))


if __name__ == '__main__':
    unittest.main()
