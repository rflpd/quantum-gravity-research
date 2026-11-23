"""Unit normalization, physical rank directions, and inventory receipt replay."""
from fractions import Fraction
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_mode_inventory as audit


class ModeInventoryTest(unittest.TestCase):
    def test_exact_units(self):
        values = audit.unit_map()
        q, scale, kappa = (values[key] for key in
                           ('canonical_charge', 'gauge_jet_scale', 'kappa_squared_over_radius_squared'))
        self.assertEqual(q, Fraction(10000000, 3))
        self.assertEqual(q*scale, 1)
        self.assertEqual(kappa*q*q/2, Fraction(1, 2))
        self.assertNotEqual(kappa/2, Fraction(1, 2))

    def test_units_satisfy_tensor_background_equations(self):
        with mp.workdps(50):
            values = audit.unit_map()
            number = lambda v: mp.mpf(v.numerator)/v.denominator
            q = number(values['canonical_charge'])
            kappa = number(values['kappa_squared_over_radius_squared'])
            g = audit.gravity
            base = g.restored_primitive('2', '.5', q, '1', g.empty_profiles())
            self.assertLess(max(abs(v) for v in g.field_equations(base, kappa)), mp.mpf('1e-35'))
            wrong = g.restored_primitive('2', '.5', '1', '1', g.empty_profiles())
            self.assertGreater(max(abs(v) for v in g.field_equations(wrong, kappa)), mp.mpf('1e-4'))

    def test_rank_directions_against_harmonic_formula(self):
        payload = json.loads(audit.OUTPUT.read_text())
        with mp.workdps(50):
            theta = mp.mpf(1)
            q = mp.mpf(10000000)/3
            y = mp.sqrt(5/(16*mp.pi))*(3*mp.cos(theta)**2-1)
            expected = q*mp.sin(theta)*y
            for field, nt, nr, sign in (('p0', 0, 1, 1), ('p1', 1, 0, -1)):
                row = next(r for r in payload['rows'] if (r['field'], r['nt'], r['nr']) == (field, nt, nr))
                self.assertLess(abs(mp.mpf(row['pfaffian_linear'])-sign*expected), mp.mpf('1e-38'))
            # A finite perturbation has det(F)=(epsilon*q*sin(theta)*Y)^2.
            epsilon = mp.mpf('.001')
            f = mp.matrix(4)
            f[0, 1], f[1, 0] = epsilon*y, -epsilon*y
            f[2, 3], f[3, 2] = q*mp.sin(theta), -q*mp.sin(theta)
            self.assertLess(abs(mp.det(f)-(epsilon*expected)**2), mp.mpf('1e-35'))
            self.assertGreater(mp.det(f), 0)

    def test_complete_receipt(self):
        payload = json.loads(audit.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((audit.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual({k: v for k, v in payload.items() if k != 'hashes'}, audit.inventory())
        self.assertEqual(payload['declared_slots'], 52)
        self.assertEqual(payload['active_slots'], 48)
        self.assertEqual(payload['rank_changing_slots'], [['p0', 0, 1], ['p1', 1, 0]])
        unused = [(r['field'], r['nt']+r['nr']) for r in payload['rows'] if not any(r['support'].values())]
        self.assertEqual(unused, [('G', 3)]*4)


if __name__ == '__main__':
    unittest.main()
