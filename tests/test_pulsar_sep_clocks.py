import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import pulsar_sep_clocks as source
import pulsar_sep_clock_audit as audit


class ClockAuditTest(unittest.TestCase):
    def test_acquisition_integrity(self):
        saved = json.loads(source.RESULT.read_text())
        route = json.loads((source.RESULT.parent/'route-acquisition.json').read_text())
        self.assertTrue(saved['complete'])
        self.assertEqual(saved['retained_source_bytes']+route['bytes'], 2356770)
        for record in saved['records']+[route]:
            blob = (source.ROOT/record['path']).read_bytes()
            self.assertEqual(len(blob), record['bytes'])
            self.assertEqual(hashlib.sha256(blob).hexdigest(), record['sha256'])
            self.assertEqual(hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest(), record['git_blob_sha1'])
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((source.ROOT/path).read_bytes()).hexdigest(), sha)
        self.assertEqual(hashlib.sha256((source.ROOT/'scripts/pulsar_sep_clock_route.py').read_bytes()).hexdigest(), route['script_sha256'])

    def test_route_and_exact_pair(self):
        saved = json.loads((source.RESULT.parent/'audit.json').read_text())
        endpoints = [audit.parse((source.OUT/('current-'+name)).read_text())[0]
                     for name in saved['candidate_route']]
        self.assertTrue(all(a[1] == b[0] for a, b in zip(endpoints, endpoints[1:])))
        generic = audit.parse((source.OUT/'current-gps2utc.clk').read_text())[0]
        self.assertNotEqual(generic[1], endpoints[3][0])
        series = []
        for name in ('ncyobs2obspm.clk', 'obspm2gps.clk'):
            _, rows = audit.parse((source.OUT/('current-'+name)).read_text())
            post = [(x, y) for x, y in rows if 58000 <= x < 70000]
            self.assertEqual(len(post), len(set(x for x,y in post)))
            series.append(dict(post))
        self.assertEqual(series[0].keys(), series[1].keys())
        self.assertEqual(len(series[0]), 2916)
        self.assertTrue(all(series[0][x]+series[1][x] == 0 for x in series[0]))
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((source.ROOT/path).read_bytes()).hexdigest(), sha)

    def test_parser_preserves_order_and_rejects_nonfinite(self):
        _, rows = audit.parse('# A B\n3 0\n2 1\n2 2\n')
        self.assertEqual([int(x) for x,y in rows], [3,2,2])
        with self.assertRaises(ValueError):
            audit.parse('# A B\n3 nan\n')


if __name__ == '__main__':
    unittest.main()
