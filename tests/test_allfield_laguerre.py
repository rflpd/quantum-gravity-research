"""Weight convention, exact moments, cancellation controls and provenance."""
from copy import deepcopy
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_laguerre as lag


class LaguerreTest(unittest.TestCase):
    def test_weighted_moments_and_coverage(self):
        specs = lag.tasks()
        self.assertEqual(len(specs), 240)
        self.assertEqual([s['id'] for s in specs], list(range(240)))
        with mp.workdps(60):
            for case, order in (('coarse', 12), ('fine', 20), ('tail', 8)):
                for k in range(3):
                    for angular in (0, 1):
                        group = [s for s in specs if (s['case'], s['k'], s['angular']) == (case, k, angular)]
                        self.assertEqual(len(group), order)
                        self.assertTrue(all(mp.mpf(s['weight']) > 0 and mp.mpf(s['t']) > 0 for s in group))
                        for n in range(2*order):
                            if case == 'tail':
                                actual = sum(mp.mpf(s['weight'])*((mp.mpf(s['t'])-40)/20)**n for s in group)
                                expected = mp.mpf(20)/(n+1)
                            else:
                                actual = sum(mp.mpf(s['weight'])*mp.mpf(s['t'])**n for s in group)
                                expected = mp.factorial(n)
                            self.assertLess(abs(actual-expected)/abs(expected), mp.mpf('1e-45'))

    def test_known_integral_and_cancellation_control(self):
        rows = [{'spec': s, 'value': ['1', '0']} for s in lag.tasks()]
        with mp.workdps(60):
            previous = {'checks': {'integrals': {'ucheck': [str(4*mp.pi*(1-mp.exp(-40))), '0']}}}
            checks = lag.summarize(rows, previous)
            self.assertTrue(checks['pass'])
            for probe in checks['probes']:
                self.assertLess(abs(mp.mpc(*probe['integrals']['fine'])-4*mp.pi), mp.mpf('1e-45'))
                expected = 4*mp.pi*(mp.exp(-40)-mp.exp(-60))
                self.assertLess(abs(mp.mpf(probe['absolute_tail'])-expected)/expected, mp.mpf('1e-3'))
            bad = deepcopy(rows)
            pair = [r for r in bad if r['spec']['case'] == 'tail' and r['spec']['k'] == 0][:2]
            pair[0]['value'], pair[1]['value'] = ['1e20', '0'], ['-8e19', '0']
            check = lag.summarize(bad, previous)['probes'][0]
            self.assertFalse(check['pass'])
            self.assertGreater(mp.mpf(check['absolute_tail']), 1000*abs(mp.mpc(*check['integrals']['tail'])))
            bad = deepcopy(rows)
            bad[0]['value'] = ['100', '0']
            self.assertFalse(lag.summarize(bad, previous)['pass'])
            bad = deepcopy(previous)
            bad['checks']['integrals']['ucheck'] = ['1', '0']
            self.assertFalse(lag.summarize(rows, bad)['pass'])
            bad = deepcopy(rows)
            for row in bad:
                if row['spec']['k'] == 0 and row['spec']['case'] == 'fine':
                    row['value'] = ['0', '0']
            with self.assertRaisesRegex(ValueError, 'normalization'):
                lag.summarize(bad, previous)

    def test_receipt_checkpoint_hashes_and_replay(self):
        result = json.loads(lag.OUTPUT.read_text())
        previous = json.loads(lag.pilot.OUTPUT.read_text())
        for name, digest in result['hashes'].items():
            self.assertEqual(hashlib.sha256((lag.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual([r['spec'] for r in result['rows']], lag.tasks())
        checkpoint = [json.loads(line) for line in lag.CHECKPOINT.read_text().splitlines()]
        self.assertEqual(sorted(checkpoint, key=lambda r: r['spec']['id']), result['rows'])
        self.assertEqual(lag.summarize(result['rows'], previous), result['checks'])
        self.assertEqual(result['workers'], 32)
        self.assertEqual([p['k'] for p in result['checks']['probes']], [0, 1, 2])


if __name__ == '__main__':
    unittest.main()
