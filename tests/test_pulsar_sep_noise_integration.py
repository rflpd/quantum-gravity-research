import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_noise_integration import OUT, PARAMETERS, verify
from pulsar_sep_stage import ROOT,digest


class NoiseIntegrationTest(unittest.TestCase):
    def test_all_paired_captures(self):
        saved=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(saved['status'],'VERIFIED_ALL_20')
        self.assertEqual(len(saved['records']),20)
        expected={(p,h*s) for p in PARAMETERS for h in (1.,.5) for s in (-1,1)}
        self.assertEqual({(r['parameter'],r['step']) for r in saved['records']},expected)
        for name,sha in saved['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in saved['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        for record in saved['records']:
            self.assertEqual(record['returncode'],0)
            self.assertEqual(record['status'],'VERIFIED_IDENTICAL_PRE_NOISE')
            verify(OUT/record['name'],record['parameter'])


if __name__=='__main__':
    unittest.main()
