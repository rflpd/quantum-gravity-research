"""Complete local-Hessian receipt, retained electric entry, and corruption control."""
import copy
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_coupled_hessian as coupled


class CoupledHessianTest(unittest.TestCase):
    def test_full_coverage_hashes_checkpoint_and_decision(self):
        payload = json.loads(coupled.OUTPUT.read_text())
        self.assertEqual([r['spec'] for r in payload['rows']], coupled.tasks())
        self.assertEqual(len(payload['rows']), 576)
        entries = [r for r in payload['rows'] if r['spec']['kind'] == 'entry']
        self.assertEqual([(r['spec']['i'], r['spec']['j']) for r in entries],
                         [(i, j) for i in range(33) for j in range(i, 33)])
        saved = [json.loads(line) for line in coupled.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(saved, key=lambda r: r['spec']['id']), payload['rows'])
        for name, digest in payload['hashes'].items():
            self.assertEqual(hashlib.sha256((coupled.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(coupled.summarize(payload['rows']), payload['checks'])
        self.assertTrue(payload['checks']['pass'])
        self.assertEqual(payload['workers'], 32)
        self.assertLess(coupled.OUTPUT.stat().st_size+coupled.CHECKPOINT.stat().st_size, 4*1024**2)

    def test_electric_entry_matches_previous_pilot(self):
        payload = json.loads(coupled.OUTPUT.read_text())
        old = json.loads((coupled.ROOT/'data/derived/allfield-electric-pilot-v1/checks.json').read_text())
        previous = next(r for r in old['rows'] if r['spec'] ==
                        {'scale': '1', 'route': 'projected', 'step': None, 'order': 12, 'omitted': False})
        i = coupled.quotient.SURVIVORS.index(('p0', 0, 1))
        row = next(r for r in payload['rows'] if r['spec']['kind'] == 'entry'
                   and r['spec']['i'] == i and r['spec']['j'] == i)
        with mp.workdps(60):
            a, b = mp.mpc(*row['value']), mp.mpc(*previous['value'])
            self.assertLess(abs(a-b)/max(abs(b), mp.mpf('1e-60')), mp.mpf('1e-35'))

    def test_stored_nonzero_stencil_reconstruction(self):
        payload = json.loads(coupled.OUTPUT.read_text())
        with mp.workdps(60):
            for row in payload['rows']:
                spec = row['spec']
                if spec['kind'] != 'probe' or spec['route'] != 'matrix':
                    continue
                a, b, c, d = (mp.mpc(*value) for value in row['samples'])
                h = mp.mpf(spec['step'])
                expected = (a+d-b-c)/(3*h*h)
                self.assertLess(abs(expected-mp.mpc(*row['value'])), mp.mpf('1e-45'))

    def test_corrupted_entry_fails_directional_checks(self):
        payload = json.loads(coupled.OUTPUT.read_text())
        rows = copy.deepcopy(payload['rows'])
        with mp.workdps(60):
            rows[0]['value'][0] = str(mp.mpf(rows[0]['value'][0])+mp.mpf('1e-4'))
        result = coupled.summarize(rows)
        self.assertFalse(result['pass'])
        self.assertTrue(any(mp.mpf(r['route_error']) > mp.mpf('1e-5') for r in result['probes']))


if __name__ == '__main__':
    unittest.main()
