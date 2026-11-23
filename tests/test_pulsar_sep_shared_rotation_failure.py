import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_shared_rotation_run import OUT
from pulsar_sep_shared_rotation_audit import analyze
from pulsar_sep_stage import ROOT,digest
from pulsar_sep_fixed_response import BASE


class SharedRotationFailureTest(unittest.TestCase):
    def test_frozen_guard_failure(self):
        result=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(result['status'],'FAILED')
        self.assertEqual([r['returncode'] for r in result['records']],[0,0,0,92])
        for name,sha in result['hashes'].items():
            self.assertEqual(digest(ROOT/name),sha)
        for name,sha in result['outputs'].items():
            self.assertEqual(digest(OUT/name),sha)
        self.assertEqual(digest(OUT/'zero/residuals.tsv'),digest(BASE))
        self.assertFalse((OUT/'oman__1__-1/residuals.tsv').exists())
        log=(OUT/'3.log').read_text()
        self.assertEqual(log.count('CASE_COMPLETE '),1)
        self.assertEqual(log.count('SHARED_CONTROL '),1)
        with self.assertRaises(ValueError):analyze()


if __name__=='__main__':unittest.main()
