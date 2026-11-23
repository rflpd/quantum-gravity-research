"""Local Wick tensor phases, quotient compatibility and action-sign control."""
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_wick_phases as wick


class WickPhaseTest(unittest.TestCase):
    def test_quotient_and_reflection_composition(self):
        with mp.workdps(60):
            profiles, _ = wick.six.fixture(0)
            original = wick.quotient.coordinates(profiles)
            actual = wick.quotient.coordinates(wick.rotate(profiles))
            expected = [wick.phase(slot)*v for slot, v in zip(wick.quotient.SURVIVORS, original)]
            self.assertEqual(actual, expected)
            for slot in wick.quotient.SLOTS:
                parity = (slot[1]+int(slot[0] in ('h0', 'p0')))%2
                self.assertEqual(wick.phase(slot)**2, (-1)**parity)
            self.assertEqual(wick.rotate(wick.quotient.lift(original)), wick.quotient.lift(expected))

    def test_classical_electric_hessian_detects_missing_phase(self):
        with mp.workdps(60):
            def profiles(amplitude):
                result = wick.quotient.empty()
                result['p0'][0, 1] = amplitude
                return result
            def lorentzian(amplitude):
                primitive = wick.six.gravity.restored_primitive('2', '.5', mp.mpf(10000000)/3, '1', profiles(amplitude))
                return wick.six.gravity.modes.maxwell_density(primitive, 'lorentzian')
            def euclidean(amplitude, rotate=True):
                values = profiles(amplitude)
                return wick.analytic_maxwell(wick.analytic_primitive(wick.rotate(values) if rotate else values))
            left = mp.diff(lorentzian, mp.mpf(0), 2)
            right = mp.diff(euclidean, mp.mpf(0), 2)
            wrong = mp.diff(lambda a: euclidean(a, False), mp.mpf(0), 2)
            self.assertGreater(abs(left), mp.mpf('1e-10'))
            self.assertLess(abs(left+right)/abs(left), mp.mpf('1e-40'))
            self.assertGreater(abs(left+wrong)/abs(left), mp.mpf(1))

    def test_real_validator_is_not_bypassed_and_receipt_replays(self):
        with mp.workdps(60):
            profiles, _ = wick.six.fixture(0)
            with self.assertRaisesRegex(ValueError, 'real profiles'):
                wick.six.euclidean_primitive('2', '.5', '1', '1', wick.rotate(profiles))
        payload = json.loads(wick.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((wick.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual([wick.audit(family) for family in (0, 1)], payload['rows'])
        self.assertTrue(payload['pass'])


if __name__ == '__main__':
    unittest.main()
