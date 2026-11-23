import sys
import unittest
from pathlib import Path

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_fock_constraints as fock
import holographic_bulk_source as source


class FockConstraintTests(unittest.TestCase):
    def test_compact_not_bessel_moment(self):
        for energy in (3, 11, 35, 67):
            expected = float(source.compact_moment(energy))
            self.assertLess(abs(fock.moment(energy)/expected-1), 1e-10)
        self.assertGreater(abs(fock.moment(3)/float(source.moment(3))-1), .1)

    def test_radial_modes_match_frozen_canonical_modes(self):
        for n, ell in ((0, 0), (1, 0), (0, 1), (1, 2), (4, 3)):
            r = mp.mpf('.8')
            expected = source.radial_mode(n, ell, mp.atan(r))
            derivative = mp.diff(lambda x: source.radial_mode(n, ell, mp.atan(x)), r)
            value, actual_derivative = fock.radial_modes(n+ell, n, float(r))
            self.assertAlmostEqual(float(expected), float(value), places=13)
            self.assertAlmostEqual(float(derivative), float(actual_derivative), places=12)

    def test_ground_pair_normalization(self):
        r, t = .8, .17
        stress, phi2 = fock.pair_response(t, r, last=0)
        mode2 = (1+r*r)**(-1.5)/(2*np.pi)
        pair = -np.sqrt(2)*fock.moment(3)
        self.assertAlmostEqual(float(phi2), 2*pair*mode2*np.cos(3*t), places=15)
        self.assertAlmostEqual(stress[1, 1], 2*pair*.75*(r*r-2)*mode2*np.cos(3*t), places=15)

    def test_reflection_and_rotation(self):
        plus, phi = fock.pair_response(.17, .8, last=16)
        minus, reflected_phi = fock.pair_response(-.17, .8, last=16)
        signs = np.diag([1., -1., 1.])
        np.testing.assert_allclose(minus, signs@plus@signs, atol=1e-17)
        self.assertEqual(float(phi), float(reflected_phi))
        self.assertLess(max(abs(plus[0, 1]), abs(plus[0, 2])), 1e-18)

    def test_full_source_matrix_element_and_metric(self):
        row = fock.case((.17, .8))
        for key, value in row['relative_error'].items():
            self.assertLess(value, 1e-8, key)
        self.assertLess(max(row['refinements'].values()), 1e-8)
        self.assertGreater(row['negative_controls']['radial_modes_only'], .2)
        self.assertAlmostEqual(row['negative_controls']['missing_bra'], .5, places=12)

    def test_number_state_energy_not_zero(self):
        for n, ell in ((0, 0), (1, 0), (0, 1), (1, 2)):
            self.assertAlmostEqual(fock.one_particle_energy(n, ell), 1.5+2*n+ell, places=10)

    def test_pair_stress_energy_cancels(self):
        x, weights = np.polynomial.legendre.leggauss(96)
        y = (x+1)/2
        r = y/(1-y)
        stress, _ = fock.pair_response(.17, r, last=24)
        energy = np.pi*np.dot(weights, r/(1+r*r)*stress[:, 1, 1]/(1-y)**2)
        self.assertLess(abs(energy), 1e-12)

    def test_input_guards(self):
        for last in (-1, 1.5, True, 65):
            with self.assertRaises(ValueError):
                fock.pair_response(0., 1., last=last)
        for p, q, r in ((-1, 0, 1.), (1.5, 0, 1.), (np.nan, 0, 1.), (0, 0, 0.)):
            with self.assertRaises(ValueError):
                fock.radial_modes(p, q, r)
        with self.assertRaises(ValueError):
            fock.pair_response(.4, 1.)
        with self.assertRaises(ValueError):
            fock.moment(0.)


if __name__ == '__main__':
    unittest.main()
