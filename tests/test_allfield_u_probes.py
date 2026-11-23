"""Unreduced derivative route, held-out assembly and refinement controls."""
from copy import deepcopy
import hashlib
import json
import unittest
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_u_probes as run
from tests.test_allfield_integrated_matrix import fixture


class UProbesTest(unittest.TestCase):
    def test_direct_derivative_no_quotient_lift(self):
        layout = run.matrix.design()
        spec = run.jobs(layout)[1]
        def prepared(profiles, theta):
            self.assertEqual(sum(len(v) for v in profiles.values()), 52)
            return {'sqrtg': mp.sin(theta), 'x': profiles['h0'][0, 0]}
        with patch.object(run.matrix.pilot, 'prepared', side_effect=prepared), \
                patch.object(run.matrix.pilot.six.matrix.jets, 'coefficients', side_effect=lambda j: j['x']), \
                patch.object(run.matrix.pilot.six.matrix.jets, 'renormalized_kernel',
                             side_effect=lambda jet, x, t, order: (order*t**3*(1+t)*x*x, {})), \
                patch.object(run.matrix.pilot.coupled.quotient, 'lift', side_effect=AssertionError('Must not lift quotient')):
            result = run.task((spec, layout))
        self.assertEqual(result['projection_calls'], 3)
        with mp.workdps(60):
            amplitude = run.matrix.pilot.coupled.probe(spec['k'])['h0'][0, 0]
            for row in result['rows']:
                expected = 2*spec['u_order']*(1+mp.mpf(layout[row['node']]['t']))*amplitude**2
                self.assertLess(abs(mp.mpc(*row['value'])-expected), mp.mpf('1e-50'))

    def test_synthetic_assembly_and_refinement_failures(self):
        with mp.workdps(60):
            layout, rows, _, _ = fixture()
            nodes = run.matrix.node_matrices(rows, layout)
            fine = run.matrix.assemble(rows, layout)['fine']
            results = []
            for spec in run.jobs(layout):
                values = []
                for n in spec['nodes']:
                    value = run.matrix.contraction(nodes[n], spec['k'])
                    values.append({'node': n, 'value': [mp.nstr(value.real, 55), mp.nstr(value.imag, 55)]})
                results.append({'spec': spec, 'rows': values, 'projection_calls': 3, 'seconds': 0.0})
            checks = run.summarize(results, layout, nodes, fine)
            self.assertTrue(checks['pass'])
            self.assertEqual(len(checks['integrals']), 6)
            self.assertFalse(run.summarize(results[:-1], layout, nodes, fine)['complete'])
            bad = deepcopy(results)
            bad[1]['rows'][0]['value'] = ['100', '0']
            checks = run.summarize(bad, layout, nodes, fine)
            self.assertTrue(checks['assembly_pass'])
            self.assertFalse(checks['refinement_pass'])
            bad = deepcopy(results)
            bad[0]['rows'][0]['value'] = ['100', '0']
            self.assertFalse(run.summarize(bad, layout, nodes, fine)['assembly_pass'])
            with self.assertRaises(ValueError):
                run.summarize(results+results[:1], layout, nodes, fine)
            bad[0]['rows'][0]['value'] = ['nan', '0']
            with self.assertRaises(ValueError):
                run.summarize(bad, layout, nodes, fine)

    def test_saved_replay(self):
        if not run.OUTPUT.exists():
            self.skipTest('Probe batch not complete')
        receipt = json.loads(run.OUTPUT.read_text())
        path = run.DIRECTORY/'manifest.json'
        manifest = json.loads(path.read_text())
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), receipt['manifest_sha256'])
        for name, digest in manifest['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/name).read_bytes()).hexdigest(), digest, name)
        results = []
        for name, digest in receipt['job_digests'].items():
            path = run.DIRECTORY/name
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
            record = json.loads(path.read_text())
            self.assertEqual(run.matrix.digest(record['result']), record['sha256'])
            results.append(record['result'])
        layout, nodes, fine, hashes = run.baseline()
        self.assertEqual(manifest['hashes'], hashes)
        self.assertEqual(manifest['jobs'], run.jobs(layout))
        self.assertEqual(run.summarize(results, layout, nodes, fine), receipt['checks'])
        self.assertTrue(receipt['sources_unchanged'])
        self.assertTrue(receipt['checks']['assembly_pass'])


if __name__ == '__main__':
    unittest.main()
