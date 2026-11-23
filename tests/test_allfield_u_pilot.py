"""Configurable-order derivatives, qualification and negative controls."""
from copy import deepcopy
import hashlib
import json
import unittest
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_u_pilot as run


def fixture():
    planned = run.jobs(run.matrix.design())
    results = []
    reference = {}
    for job in planned:
        specs = job['group']['specs']
        rows = [{'spec': s, 'value': ['1', '0']} for s in specs]
        reference.update({r['spec']['id']: r for r in rows})
        results.append({'job': job, 'u_order': job['u_order'], 'rows': rows,
                        'projection_calls': 3 if specs[0]['i'] == specs[0]['j'] else 4, 'seconds': 0.0})
    return planned, results, reference


class UPilotTest(unittest.TestCase):
    def test_design(self):
        layout = run.matrix.design()
        planned = run.jobs(layout)
        self.assertEqual(len(planned), 24)
        self.assertEqual(len(run.groups(layout)), 12)
        for job in planned:
            specs = job['group']['specs']
            self.assertEqual(len(specs), 20)
            self.assertEqual({layout[s['node']]['case'] for s in specs}, {'fine'})
            self.assertEqual(len({s['node'] for s in specs}), 20)

    def test_order_forwarding_derivative_and_invalid_inputs(self):
        layout = run.matrix.design()
        slots = run.matrix.pilot.coupled.quotient.SURVIVORS
        h, p = slots.index(('h0', 0, 0)), slots.index(('p0', 0, 1))
        planned = run.groups(layout)
        diagonal = next(g['specs'] for g in planned if (g['specs'][0]['i'], g['specs'][0]['j']) == (h, h))
        mixed = next(g['specs'] for g in planned if (g['specs'][0]['i'], g['specs'][0]['j']) == (h, p))
        def prepared(profiles, theta):
            return {'sqrtg': mp.sin(theta), 'x': profiles['h0'][0, 0], 'y': profiles['p0'][0, 1]}
        def kernel(jet, coefficients, t, order):
            x, y = coefficients
            return order*t**3*(1+t)*(x*x+3*x*y+2*y*y), {}
        with patch.object(run.matrix.pilot, 'prepared', side_effect=prepared), \
                patch.object(run.matrix.pilot.six.matrix.jets, 'coefficients', side_effect=lambda j: (j['x'], j['y'])) as projections, \
                patch.object(run.matrix.pilot.six.matrix.jets, 'renormalized_kernel', side_effect=kernel):
            for specs, derivative, calls in ((diagonal, 2, 3), (mixed, 3, 4)):
                for order in (20, 32):
                    projections.reset_mock()
                    result = run.vector_task(specs, layout, order)
                    self.assertEqual(result['u_order'], order)
                    self.assertEqual(result['projection_calls'], calls)
                    self.assertEqual(projections.call_count, calls)
                    with mp.workdps(60):
                        for row in result['rows']:
                            expected = derivative*order*(1+mp.mpf(layout[row['spec']['node']]['t']))
                            self.assertLess(abs(mp.mpc(*row['value'])-expected), mp.mpf('1e-49'))
        for order in (0, -1, 1.5, True):
            with self.assertRaises(ValueError):
                run.vector_task(diagonal, layout, order)
        for specs in ([], diagonal+diagonal[:1], [diagonal[0], mixed[0]]):
            with self.assertRaises(ValueError):
                run.vector_task(specs, layout, 20)

    def test_negative_and_incomplete_controls(self):
        planned, results, reference = fixture()
        self.assertTrue(run.summarize(results, planned, reference)['pass'])
        self.assertFalse(run.summarize(results[:-1], planned, reference)['pass'])
        bad = deepcopy(results)
        bad[1]['rows'][0]['value'] = ['2', '0']
        checks = run.summarize(bad, planned, reference)
        self.assertTrue(checks['evaluator_pass'])
        self.assertFalse(checks['pilot_refinement_pass'])
        bad = deepcopy(results)
        bad[0]['rows'][0]['value'] = ['2', '0']
        self.assertFalse(run.summarize(bad, planned, reference)['evaluator_pass'])
        for action in ('duplicate', 'nonfinite', 'order', 'missing_row'):
            bad = deepcopy(results)
            if action == 'duplicate':
                bad.append(bad[0])
            elif action == 'nonfinite':
                bad[0]['rows'][0]['value'] = ['nan', '0']
            elif action == 'order':
                bad[0]['u_order'] = 12
            else:
                bad[0]['rows'].pop()
            with self.assertRaises(ValueError):
                run.summarize(bad, planned, reference)

    def test_saved_receipt(self):
        if not run.OUTPUT.exists():
            self.skipTest('Pilot has not completed')
        receipt = json.loads(run.OUTPUT.read_text())
        path = run.DIRECTORY/'manifest.json'
        manifest = json.loads(path.read_text())
        self.assertEqual(receipt['manifest_sha256'], hashlib.sha256(path.read_bytes()).hexdigest())
        for name, digest in manifest['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/name).read_bytes()).hexdigest(), digest, name)
        results = []
        for name, digest in receipt['job_digests'].items():
            path = run.DIRECTORY/name
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
            record = json.loads(path.read_text())
            self.assertEqual(run.matrix.digest(record['result']), record['sha256'])
            results.append(record['result'])
        layout, reference, hashes = run.baseline()
        self.assertEqual(manifest['hashes'], hashes)
        self.assertEqual(manifest['jobs'], run.jobs(layout))
        self.assertEqual(run.summarize(results, manifest['jobs'], reference), receipt['checks'])
        self.assertTrue(receipt['sources_unchanged'])
        self.assertTrue(receipt['checks']['evaluator_pass'])


if __name__ == '__main__':
    unittest.main()
