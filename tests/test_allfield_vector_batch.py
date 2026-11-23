"""Componentwise derivatives, sharing counts and immutable-prefix checks."""
from copy import deepcopy
import hashlib
import json
import unittest
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_vector_batch as vector


class VectorBatchTest(unittest.TestCase):
    def test_componentwise_derivatives_and_projection_counts(self):
        layout = vector.matrix.design()
        groups = vector.groups(layout)
        self.assertEqual(len(groups), 8)
        self.assertEqual(sum(map(len, groups)), 24)
        def prepared(profiles, theta):
            return {'sqrtg': mp.sin(theta), 'x': profiles['h0'][0, 0], 'y': profiles['p0'][0, 1]}
        def coefficients(jet):
            return jet['x'], jet['y']
        def kernel(jet, projected, t, order):
            self.assertEqual(order, 20)
            x, y = projected
            return t**3*(x*x+3*x*y+2*y*y)*(1+t), {}
        with patch.object(vector.matrix.pilot, 'prepared', side_effect=prepared), \
                patch.object(vector.matrix.pilot.six.matrix.jets, 'coefficients', side_effect=coefficients) as projection, \
                patch.object(vector.matrix.pilot.six.matrix.jets, 'renormalized_kernel', side_effect=kernel):
            for index, derivative, calls in ((0, 2, 3), (4, 3, 4)):
                projection.reset_mock()
                result = vector.vector_task(groups[index], layout)
                self.assertEqual(result['projection_calls'], calls)
                self.assertEqual(projection.call_count, calls)
                with mp.workdps(60):
                    for row in result['rows']:
                        expected = derivative*(1+mp.mpf(layout[row['spec']['node']]['t']))
                        self.assertLess(abs(mp.mpc(*row['value'])-expected), mp.mpf('1e-50'))
            with self.assertRaisesRegex(ValueError, 'share pair'):
                vector.vector_task([groups[0][0], groups[1][0]], layout)

    def test_failure_and_incomplete_controls(self):
        layout = vector.matrix.design()
        planned = vector.groups(layout)
        reference = {s['id']: {'spec': s, 'value': ['1', '0']} for group in planned for s in group}
        results = [{'rows': [deepcopy(reference[s['id']]) for s in group]} for group in planned]
        self.assertTrue(vector.summarize(results, reference, planned)['pass'])
        self.assertFalse(vector.summarize(results[:-1], reference, planned)['pass'])
        bad = deepcopy(results)
        bad[0]['rows'][0]['value'] = ['2', '0']
        self.assertFalse(vector.summarize(bad, reference, planned)['pass'])
        reference[planned[0][0]['id']]['value'] = ['0', '0']
        results[0]['rows'][0]['value'] = ['0', '0']
        self.assertTrue(vector.summarize(results, reference, planned)['pass'])
        results[0]['rows'][0]['value'] = ['1e-49', '0']
        self.assertFalse(vector.summarize(results, reference, planned)['pass'])

    def test_saved_prefix_hashes_and_decision_replay(self):
        receipt = json.loads(vector.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((vector.ROOT/name).read_bytes()).hexdigest(), digest, name)
        with vector.matrix.CHECKPOINT.open('rb') as stream:
            prefix = stream.read(receipt['prefix_bytes'])
        self.assertEqual(hashlib.sha256(prefix).hexdigest(), receipt['prefix_sha256'])
        reference = {r['row']['spec']['id']: r['row'] for r in map(json.loads, prefix.splitlines())}
        self.assertEqual(len(reference), receipt['prefix_records'])
        self.assertEqual(vector.summarize(receipt['results'], reference, receipt['groups']), receipt['checks'])
        self.assertTrue(receipt['checks']['complete'])
        self.assertTrue(receipt['checks']['pass'])
        self.assertEqual(sum(r['projection_calls'] for r in receipt['results']), 28)
        for result in receipt['results']:
            spec = result['rows'][0]['spec']
            self.assertEqual(result['projection_calls'], 3 if spec['i'] == spec['j'] else 4)


if __name__ == '__main__':
    unittest.main()
