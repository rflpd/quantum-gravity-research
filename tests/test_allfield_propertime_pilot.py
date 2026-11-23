"""Quadrature algebra, frozen receipts and deliberate failure controls."""
from copy import deepcopy
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_propertime_pilot as pilot


class ProperTimePilotTest(unittest.TestCase):
    def test_jet_matches_existing_canonical_conversion(self):
        with mp.workdps(60):
            profiles = pilot.coupled.scaled(pilot.coupled.probe(0), mp.mpf('.0001'))
            actual = pilot.prepared(profiles, mp.mpf(1))
            expected = pilot.coupled.prepared(profiles)
            for key in ('F', 'D', 'H', 'R'):
                self.assertEqual(actual[key].tolist(), expected[key].tolist(), key)
            self.assertEqual(actual['sqrtg'], expected['sqrtg'])

    def test_design_and_polynomial_moments(self):
        specs = pilot.tasks()
        self.assertEqual(len(specs), 266)
        self.assertEqual([s['id'] for s in specs], list(range(266)))
        with mp.workdps(60):
            for case, order, u in (('coarse', 6, 12), ('fine', 10, 12), ('ucheck', 10, 20)):
                for lo, hi in zip(pilot.PANELS[:-1], pilot.PANELS[1:]):
                    a, b = mp.mpf(lo), mp.mpf(hi)
                    for angular in (0, 1):
                        group = [s for s in specs if s['case'] == case and s['lo'] == lo
                                 and s['angular'] == angular]
                        self.assertEqual(len(group), order)
                        self.assertTrue(all(s['u'] == u and a < mp.mpf(s['t']) < b for s in group))
                        for power in range(2*order):
                            value = sum(mp.mpf(s['weight'])*((mp.mpf(s['t'])-a)/(b-a))**power for s in group)
                            self.assertLess(abs(value-(b-a)/(power+1)), mp.mpf('1e-45'))

    def test_known_integral_and_failure_controls(self):
        rows = [{'spec': spec, 'value': ['1', '0']} for spec in pilot.tasks()]
        result = pilot.summarize(rows)
        self.assertTrue(result['pass'])
        with mp.workdps(60):
            value = mp.mpc(*result['integrals']['ucheck'])
            expected = 4*mp.pi*(1-mp.exp(-40))
            self.assertLess(abs(value-expected)/abs(expected), mp.mpf('1e-14'))
        corrupted = deepcopy(rows)
        corrupted[0]['value'] = ['1000', '0']
        self.assertFalse(pilot.summarize(corrupted)['pass'])
        corrupted = deepcopy(rows)
        next(r for r in corrupted if r['spec']['case'] == 'limit')['value'] = ['2', '0']
        self.assertFalse(pilot.summarize(corrupted)['pass'])
        corrupted = deepcopy(rows)
        next(r for r in corrupted if r['spec']['case'] == 'weak')['value'] = ['0', '0']
        with self.assertRaisesRegex(ValueError, 'weak reference'):
            pilot.summarize(corrupted)

    def test_receipt_and_checkpoint(self):
        receipt = json.loads(pilot.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((pilot.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual([r['spec'] for r in receipt['rows']], pilot.tasks())
        checkpoint = [json.loads(line) for line in pilot.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(checkpoint, key=lambda r: r['spec']['id']), receipt['rows'])
        self.assertEqual(pilot.summarize(receipt['rows']), receipt['checks'])
        # A recorded scientific gate failure is evidence, not a broken receipt.
        self.assertIsInstance(receipt['checks']['pass'], bool)
        self.assertEqual(receipt['workers'], 32)


if __name__ == '__main__':
    unittest.main()
