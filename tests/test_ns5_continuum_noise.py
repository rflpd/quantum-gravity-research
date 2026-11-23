from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_continuum_noise as control


class ContinuumNoiseTests(unittest.TestCase):
    def test_jacobians(self):
        for order in control.ORDERS:
            q = control.energy_quadrature(order)
            self.assertTrue(np.all(q['weight'] > 0))
            self.assertTrue(np.all(q['energy'] > 0))
            self.assertTrue(np.all(q['energy'] < control.EMAX))
            for row in q['jacobian_errors'].values():
                self.assertLess(max(row.values()), 1e-10)

    def test_endpoints_excluded(self):
        q = control.energy_quadrature(control.ORDERS[0])
        self.assertFalse(np.any(q['energy'] == 1))
        for E in (0., 1., -1.):
            with self.assertRaises(ValueError):
                control.continuum_mode((E, 12))

    def test_subgap_normalization_and_derivative(self):
        E, B = .5, 12
        result = control.continuum_mode((E, B))
        sample = result['samples'][0]
        x, _ = control.parent.quadrature(64, -.08)
        psi, _, _ = control.parent.exterior.subgap_mode(E, B, x)
        expected = psi/np.sqrt(4*np.pi*E*(1+np.exp(2*x)))
        np.testing.assert_allclose(control.tail.unpack(sample['h'])[0], expected, atol=1e-13)
        step = 1e-5
        first = control.parent.exterior.subgap_mode(E, B, x-step)[0]/np.sqrt(4*np.pi*E*(1+np.exp(2*(x-step))))
        second = control.parent.exterior.subgap_mode(E, B, x+step)[0]/np.sqrt(4*np.pi*E*(1+np.exp(2*(x+step))))
        np.testing.assert_allclose(control.tail.unpack(sample['hx'])[0], (second-first)/(2*step), rtol=1e-7, atol=1e-8)

    def test_exterior_square_geometry(self):
        omega = np.array([100., 256., 300., 512., 800.])
        np.testing.assert_array_equal(control.outside_lower(omega), [100., 256., 212., 0., 0.])

    def test_array_hash_shape_and_value_sensitive(self):
        a = np.arange(4, dtype=float)
        self.assertNotEqual(control.array_digest({'a': a}), control.array_digest({'a': a.reshape(2, 2)}))
        self.assertNotEqual(control.array_digest({'a': a}), control.array_digest({'a': a+1}))

    def test_basis_weights_and_channels(self):
        q = dict(energy=np.array([.5, 2.]), weight=np.array([.2, .3]), sector=np.array([0, 1]))
        rows = [control.continuum_mode((E, 8)) for E in q['energy']]
        lookup = {control.job_key(r['E'], 8): r for r in rows}
        basis = control.build_basis(q, 8, lookup, 64)
        np.testing.assert_array_equal(basis['channels'], [0, 1, 2])
        np.testing.assert_allclose(basis['weight'], [.2, .3, .3])
        self.assertEqual(basis['h'].shape, (64, 3))
        self.assertGreater(control.integrate_basis(basis, lambda E: control.parent.fourier(E, 96))['variance'], 0)


if __name__ == '__main__':
    unittest.main()
