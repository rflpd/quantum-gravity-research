"""Exact quotient, Hessian pullback, and retained physical-input checks."""
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_gauge_quotient as quotient


class GaugeQuotientTest(unittest.TestCase):
    def test_exact_decomposition_and_dimensions(self):
        audit = quotient.exact_audit()
        self.assertEqual(audit['decomposition_basis_checks'], 52)
        self.assertEqual(audit['right_inverse_checks'], 33)
        self.assertEqual(audit['gauge_basis_checks'], 15)
        self.assertEqual(sum(s[0] in ('h0', 'h1', 'G') for s in quotient.SURVIVORS), 18)
        self.assertTrue(all(isinstance(v, int) for row in audit['matrix'] for v in row))
        with self.assertRaises(ValueError):
            quotient.lift([0]*32)

    def test_gauge_shift_matches_verified_sixfield_map(self):
        with mp.workdps(55):
            profiles, scalar = quotient.six.fixture(0)
            expected = quotient.six.add_profiles(profiles, quotient.six.u1_profiles(scalar))
            self.assertEqual(quotient.shift(profiles, scalar), expected)

    def test_full_hessian_pullback_on_exact_coupled_polynomial(self):
        q = quotient.exact_audit()['matrix']
        def reduced_density(y):
            return y[0]*y[32]+2*y[8]*y[24]+3*y[17]**2
        def full_density(x):
            return reduced_density([sum(a*b for a, b in zip(row, x)) for row in q])
        point = list(range(52))
        base = full_density(point)
        for i in range(52):
            for j in range(i, 52):
                xi, xj, xij = point.copy(), point.copy(), point.copy()
                xi[i] += 1
                xj[j] += 1
                xij[i] += 1
                xij[j] += 1
                direct = full_density(xij)-full_density(xi)-full_density(xj)+base
                expected = (q[0][i]*q[32][j]+q[32][i]*q[0][j]
                            +2*q[8][i]*q[24][j]+2*q[24][i]*q[8][j]+6*q[17][i]*q[17][j])
                self.assertEqual(direct, expected, (i, j))

    def test_receipt_and_tensor_reconstruction(self):
        payload = json.loads(quotient.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((quotient.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(payload['algebra'], quotient.exact_audit())
        self.assertEqual([row['family'] for row in payload['rows']], [0, 1])
        previous = json.loads(quotient.six.OUTPUT.read_text())
        with mp.workdps(55):
            for row in payload['rows']:
                profiles, _ = quotient.six.fixture(row['family'])
                a, b = (quotient.six.benchmark_jet(p) for p in
                        (profiles, quotient.lift(quotient.coordinates(profiles))))
                for key in ('F', 'D', 'H', 'R'):
                    scale = max(max(abs(v) for v in a[key].flat), mp.mpf('1e-40'))
                    error = max(abs(v) for v in (b[key]-a[key]).flat)/scale
                    self.assertEqual(str(error), row['errors'][key])
                value = mp.mpc(*row['kernel'])
                reference = mp.mpc(*previous['rows'][row['family']]['kernel_values'][0])
                error = abs(value-reference)/max(abs(reference), mp.mpf('1e-40'))
                self.assertLess(abs(error-mp.mpf(row['errors']['kernel'])), mp.mpf('1e-45'))
                self.assertTrue(all(mp.mpf(e) < mp.mpf('1e-35') for e in row['errors'].values()))
                self.assertTrue(row['pass'])
        self.assertTrue(payload['pass'])


if __name__ == '__main__':
    unittest.main()
