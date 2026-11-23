"""Independent coordinate-gauge checks for the real Euclidean six-field input."""
from functools import lru_cache
import hashlib
from itertools import product
import json
import unittest

import mpmath as mp
from scripts import allfield_sixfield as six


class SixFieldTest(unittest.TestCase):
    def test_four_field_reduction(self):
        with mp.workdps(55):
            profiles = six.gravity.fixture(0)
            profiles = {name: {key: value/100 for key, value in row.items()} for name, row in profiles.items()}
            profiles['G'], profiles['s'] = six.gravity.modes.profile(3), six.gravity.modes.profile(3)
            actual = six.euclidean_primitive('2', '.5', '1', '1', profiles)
            expected = six.gravity.modes.mode_primitive('2', '.5', '1', '1',
                {name: profiles[name] for name in six.gravity.modes.FIELDS}, 'euclidean')
            for key in actual:
                self.assertEqual(actual[key].tolist(), expected[key].tolist(), key)

    def test_coordinate_derivatives_of_complete_gauge_scalar(self):
        with mp.workdps(55):
            _, scalar = six.fixture(0)
            gauge = six.u1_profiles(scalar)
            base = six.euclidean_primitive('2', '.5', '1', '1', six.gravity.empty_profiles())
            shifted = six.euclidean_primitive('2', '.5', '1', '1', gauge)
            def potential(t, dr, dtheta, phi):
                polynomial = sum(value*t**nt*dr**nr/(mp.factorial(nt)*mp.factorial(nr))
                                 for (nt, nr), value in scalar.items())
                angle = 1+dtheta
                harmonic = mp.sqrt(5/(16*mp.pi))*(3*mp.cos(angle)**2-1)
                return polynomial*harmonic
            @lru_cache(None)
            def derivative(counts):
                return mp.diff(potential, (0, 0, 0, 0), counts)
            for order, key in enumerate(('a1', 'a2', 'a3'), 2):
                for indices in product(range(4), repeat=order):
                    expected = derivative(tuple(indices.count(i) for i in range(4)))
                    actual = shifted[key][indices]-base[key][indices]
                    self.assertLess(abs(actual-expected), mp.mpf('1e-40'), (key, indices))

    def test_reject_incomplete_scalar_and_indefinite_metric(self):
        scalar = {key: mp.mpf(0) for key in six.gravity.modes.derivative_keys(4)}
        del scalar[4, 0]
        with self.assertRaisesRegex(ValueError, 'order four'):
            six.u1_profiles(scalar)
        profiles = six.gravity.empty_profiles()
        profiles['h0'][0, 0] = mp.mpf(100)
        with self.assertRaises(ValueError):
            six.euclidean_primitive('2', '.5', '1', '1', profiles)

    def test_receipt_hashes_decisions_and_stored_kernel_controls(self):
        payload = json.loads(six.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((six.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual([row['family'] for row in payload['rows']], [0, 1])
        with mp.workdps(55):
            for row in payload['rows']:
                errors = {key: mp.mpf(value) for key, value in row['errors'].items()}
                passed = all(errors[key] < mp.mpf('1e-35') for key in ('F', 'D', 'H', 'R', 'kernel'))
                passed = passed and errors['omission_D'] > mp.mpf('1e-4') and errors['omission_kernel'] > mp.mpf('1e-4')
                self.assertEqual(bool(passed), row['pass'])
                a, b, c = (mp.mpc(*v) for v in row['kernel_values'])
                norm = max(abs(a), mp.mpf('1e-40'))
                self.assertLess(abs(abs(b-a)/norm-errors['kernel']), mp.mpf('1e-45'))
                self.assertLess(abs(abs(c-a)/norm-errors['omission_kernel']), mp.mpf('1e-45'))
                base, scalar = six.fixture(row['family'])
                shifted = six.add_profiles(base, six.u1_profiles(scalar))
                left, right = six.benchmark_jet(base), six.benchmark_jet(shifted)
                for key in ('F', 'D', 'H', 'R'):
                    reference = max(max(abs(v) for v in left[key].flat), mp.mpf('1e-40'))
                    actual = max(abs(v) for v in (left[key]-right[key]).flat)/reference
                    self.assertEqual(str(actual), row['errors'][key])
        self.assertTrue(payload['pass'])
        self.assertEqual(payload['workers'], 2)


if __name__ == '__main__':
    unittest.main()
