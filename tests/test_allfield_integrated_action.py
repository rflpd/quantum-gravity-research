"""Algebra controls and complete replay of the independent action integral."""
import hashlib
import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_integrated_action as action


class IntegratedActionAlgebraTest(unittest.TestCase):
    def test_saved_full_hessian_reduces(self):
        action.preflight()

    def test_preflight_rejects_nonzero_discarded_slot(self):
        prior = json.loads(action.mixed.OUTPUT.read_text())
        row = next(r for r in prior['rows'] if r['spec'] == ['coefficient', 1, 3, 0])
        row['values'][0] = ['0.000001', '0']
        source = SimpleNamespace(read_text=lambda: json.dumps(prior))
        with patch.object(action.mixed, 'OUTPUT', source):
            with self.assertRaisesRegex(ValueError, 'structural zero'):
                action.preflight()

    def test_third_derivative_leibniz_signs(self):
        with mp.workdps(50):
            coefficients = {(i, j, n): mp.mpf(0) for i, j in action.PAIRS
                            for n in range(max(i-1, j-1)+1)}
            c, dc, ddc = map(mp.mpf, ('2', '3', '5'))
            coefficients[0, 3, 0] = c
            coefficients[0, 3, 1] = dc
            coefficients[0, 3, 2] = ddc
            x = mp.mpf('.4')
            u = [mp.diff(action.mixed.metric.background.metric_mode, x, n) for n in range(3)]
            v = [mp.diff(action.mixed.metric.background.photon_mode, x, n) for n in range(3)]
            expected = -c*u[0]*v[2]+(dc*u[0]+c*u[1])*v[1]
            expected -= (ddc*u[0]+2*dc*u[1]+c*u[2])*v[0]
            self.assertLess(abs(action.assemble(coefficients)-expected), mp.mpf('1e-45'))
            self.assertEqual(action.assemble(coefficients, omit_third=True), 0)

    def test_metric_second_derivative_signs(self):
        with mp.workdps(50):
            coefficients = {(i, j, n): mp.mpf(0) for i, j in action.PAIRS
                            for n in range(max(i-1, j-1)+1)}
            c, dc = mp.mpf(2), mp.mpf(3)
            coefficients[2, 1, 0], coefficients[2, 1, 1] = c, dc
            x = mp.mpf('.4')
            u = [mp.diff(action.mixed.metric.background.metric_mode, x, n) for n in range(3)]
            v = [mp.diff(action.mixed.metric.background.photon_mode, x, n) for n in range(3)]
            expected = c*v[1]*u[1]-(dc*v[1]+c*v[2])*u[0]-c*u[2]*v[0]
            self.assertLess(abs(action.assemble(coefficients)-expected), mp.mpf('1e-45'))


class IntegratedActionReceiptTest(unittest.TestCase):
    def test_complete_receipt_and_replay(self):
        payload = json.loads(action.OUTPUT.read_text())
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((action.ROOT/name).read_bytes()).hexdigest(), digest, name)
        expected = action.tasks()
        self.assertEqual([row['spec'] for row in payload['rows']], expected)
        self.assertEqual(len(expected), 968)
        self.assertEqual(len({s['node_id'] for s in expected}), 88)
        checkpoint = [json.loads(line) for line in action.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(checkpoint, key=lambda row: row['spec']['id']), payload['rows'])
        covariant = json.loads(action.covariant.OUTPUT.read_text())
        self.assertEqual(action.summarize(payload['rows'], covariant['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(payload['workers'], 32)
        self.assertLess(action.OUTPUT.stat().st_size+action.CHECKPOINT.stat().st_size, 2*1024**2)


if __name__ == '__main__':
    unittest.main()
