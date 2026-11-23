import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import pulsar_sep_covariance as audit
from pulsar_sep_covariance_v2 import OUT
from pulsar_sep_stage import ROOT,digest
from pulsar_sep_fixed_response import BASE


class CovarianceTest(unittest.TestCase):
    def test_failed_build_preserved(self):
        failed=json.loads((ROOT/'data/derived/pulsar-sep-covariance-v1/checks.json').read_text())
        self.assertEqual(failed['status'],'FAILED')
        self.assertNotEqual(failed['records'][0]['returncode'],0)

    def test_aborted_control_is_not_scientific_evidence(self):
        result=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(result['status'],'FAILED')
        self.assertEqual(result['records'][-1]['returncode'],-6)
        self.assertNotIn('diagnostic',result)
        for name,sha in result['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in result['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        self.assertNotEqual(digest(OUT/'residuals.tsv'),digest(BASE))


if __name__=='__main__':
    unittest.main()
