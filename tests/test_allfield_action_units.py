"""Action normalization, proper-time measure and homothety checks."""
from fractions import Fraction
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_action_units as units


class ActionUnitsTest(unittest.TestCase):
    def test_exact_canonical_sector_factors(self):
        self.assertEqual(units.sector_scales(), {
            'metric_metric': Fraction(10**12), 'mixed': Fraction(300000),
            'electromagnetic_electromagnetic': Fraction(9, 100),
            'weak_coefficient': Fraction(9, 100000000)})
        for e in (Fraction(3, 10), Fraction(1, 5)):
            for mu in (Fraction(1000), Fraction(2000)):
                scales = units.sector_scales(e, mu)
                self.assertEqual(scales['mixed']**2,
                                 scales['metric_metric']*scales['electromagnetic_electromagnetic'])
                self.assertEqual(scales['weak_coefficient']*mu**2, e**2)

    def test_proper_time_jacobian_and_missing_power_control(self):
        with mp.workdps(60):
            mu = mp.mpf(1000)
            for length in (mp.mpf(2), mp.mpf(5)/3):
                mass = mu/length
                for t in map(mp.mpf, ('.07', '.7', '20')):
                    proper = t/mass**2
                    jacobian = mp.diff(lambda x: x/mass**2, t)
                    actual = length**4*jacobian*mp.exp(-mass**2*proper)/proper**3
                    expected = mu**4*mp.exp(-t)/t**3
                    self.assertLess(units.relative(actual, expected), mp.mpf('1e-50'))
            profiles, _ = units.six.fixture(0)
            primitive = units.six.euclidean_primitive('2', '.5', mp.mpf(10000000)/3, '1', profiles)
            canonical = units.six.matrix.jets.covariant_jet(primitive, 1)
            normalized = units.six.benchmark_jet(profiles)
            weak = units.six.matrix.jets.weak_invariants
            expected = mp.mpf('.3')**2/mu**2*weak(canonical)['SI']
            self.assertLess(units.relative(mu**4*weak(normalized)['SI'], expected), mp.mpf('1e-40'))
            self.assertGreater(units.relative(mu**2*weak(normalized)['SI'], expected), mp.mpf('.99'))
            with self.assertRaisesRegex(ValueError, 'Unresolved'):
                units.relative(1, 0)

    def test_receipt_hashes_fresh_replay_and_wrong_gauge_scale(self):
        result = json.loads(units.OUTPUT.read_text())
        for name, digest in result['hashes'].items():
            self.assertEqual(hashlib.sha256((units.ROOT/name).read_bytes()).hexdigest(), digest, name)
        rows = [units.audit(family, length) for family in (0, 1) for length in ('2', '5/3')]
        self.assertEqual(rows, result['rows'])
        self.assertTrue(result['pass'])
        with mp.workdps(60):
            for row in rows:
                expected = 1-1/mp.mpf(row['length'])**2
                self.assertLess(abs(mp.mpf(row['wrong_scale_error'])-expected), mp.mpf('1e-50'))
        self.assertEqual(result['sector_scales_without_8pi2'],
                         {k: [v.numerator, v.denominator] for k, v in units.sector_scales().items()})


if __name__ == '__main__':
    unittest.main()
