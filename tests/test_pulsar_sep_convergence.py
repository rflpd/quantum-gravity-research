import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import pulsar_sep_convergence_audit as first
import pulsar_sep_convergence_final_audit as final
from pulsar_sep_controls import compare,digest


class Convergence(unittest.TestCase):
    def test_replay(self):
        for module in (first,final):
            self.assertEqual(module.audit(),json.loads((module.OUT/'ladder.json').read_text()))
            receipt=json.loads((module.OUT/'checks.json').read_text())
            for path,sha in receipt['outputs'].items():
                self.assertEqual(digest(module.OUT/path),sha)
            for name,row in receipt['cases'].items():
                self.assertEqual(compare(module.OUT/name/'residuals.tsv'),row['comparison'])
        self.assertTrue(final.audit()['stop_automatic_refinement'])
        self.assertFalse(final.audit()['convergence_established'])


if __name__=='__main__':
    unittest.main()
