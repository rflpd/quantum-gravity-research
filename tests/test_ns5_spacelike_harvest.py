from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import ns5_spacelike_harvest as control


class SpacelikeHarvestTests(unittest.TestCase):
    def test_quadrature_counts_and_nested_moments(self):
        for orders, size in zip(control.ORDERS, (300, 450)):
            q = control.energy_quadrature(orders)
            self.assertEqual(len(q['energy']), size)
            self.assertTrue(np.all(q['weight'] > 0))
            self.assertFalse(np.any(q['energy'] == 1))
            for cutoff in control.CUTOFFS:
                E, w = q['energy'], q['weight']
                mask = E < cutoff
                self.assertLess(abs(w[mask].sum()/cutoff-1), 1e-10)
                self.assertLess(abs(w[mask]@E[mask]/(cutoff**2/2)-1), 1e-10)

    def test_strict_spacelike_support(self):
        margin = control.CENTERS[1]-control.CENTERS[0]-4*control.H
        self.assertAlmostEqual(margin, .12)
        self.assertGreater(margin, 0)

    def test_parent_radial_normalization(self):
        for E in (.5, 2., 30.):
            new = control.radial_mode((E, 12))
            old = control.continuum.continuum_mode((E, 12))
            for sample in old['samples']:
                for key in ('h', 'hx'):
                    expected = control.continuum.tail.unpack(sample[key])
                    actual = new['samples']['%s_0_%d' % (key, sample['order'])]
                    np.testing.assert_allclose(actual, expected, rtol=1e-9, atol=1e-12)

    def test_time_triangle_identity(self):
        k = np.array([-4., 0., 7., 80., 300., 644.])
        for G in (0., 16., 24., 32., 64.):
            transformed = control.triangle_transform(k, G, 192)
            product = control.parent.fourier(abs(G/2-k), 192)*control.parent.fourier(abs(G/2+k), 192)
            np.testing.assert_allclose(2*transformed.real, product, atol=1e-8, rtol=0)

    def test_independent_time_ordering_and_sign(self):
        c = .7+.2j
        for gaps in control.GAPS:
            G, d = sum(gaps), gaps[0]-gaps[1]
            for omega in (0., 7., 80., 300.):
                value = -2*np.exp(1j*G*control.T0)*(c*control.triangle_transform(omega-d/2, G, 192)
                                                  +c.conjugate()*control.triangle_transform(omega+d/2, G, 192))
                self.assertLess(abs(value-control.ordered_direct(omega, c, gaps)), 1e-8)
        self.assertGreater(abs(control.ordered_direct(7., c, (8., 16.)).imag), 1e-3)

    def test_unequal_noise_negativity(self):
        for PA, PB, M in ((1., 4., 2.1j), (1., 4., 1.9), (0., 0., 0.)):
            expected = np.linalg.eigvalsh([[PB, complex(M).conjugate()], [M, PA]])[0]
            self.assertAlmostEqual(control.e_minus(PA, PB, M), expected, places=13)
        self.assertLess(control.e_minus(1., 4., 2.1), 0)
        self.assertGreater(control.e_minus(1., 4., 1.9), 0)
        # The equal-noise shortcut misses the first fixture's actual negative eigenvalue.
        self.assertLess(2.1-(1+4)/2, 0)
        with self.assertRaises(ValueError):
            control.e_minus(-1., 4., 2.)

    def test_zero_gap_gram_bound_and_wick_factor(self):
        E = np.array([.4, 1.5, 3.])
        vA = np.array([[1., .2j, -.3], [.2j, .7, .1], [-.3, .1, .9]], complex)
        vB = vA*.3+np.eye(3)*.4j
        ahat = lambda k: control.parent.fourier(k, 96)
        kernel = lambda k: control.triangle_transform(k, 0., 128)
        row = control.pair_response(E, vA, vB, (0., 0.), ahat, kernel)
        self.assertLessEqual(row['gram_AB'], 1+1e-12)
        self.assertLessEqual(row['gram_BA'], 1+1e-12)
        self.assertEqual(row['negativity_sym'], 0.)
        s = E[:, None]+E[None, :]
        self.assertAlmostEqual(row['P_A'], 2*np.sum(abs(vA*ahat(s))**2), places=12)
        # A deliberately nonlocal finite-mode fixture must NOT pass causal leakage.
        self.assertGreater(row['causal_defect'], 1e-3)

    def test_classical_shared_noise_is_separable(self):
        result = control.classical_control()
        self.assertAlmostEqual(result['trace'], 1)
        self.assertGreaterEqual(result['min_pt_eigenvalue'], -1e-12)
        self.assertLessEqual(result['negativity'], 1e-12)

    def test_parent_recovery(self):
        controls = control.algebra_controls()
        self.assertLess(controls['parent_variance_relative_error'], 1e-10)


if __name__ == '__main__':
    unittest.main()
