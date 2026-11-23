import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_o1_audit import audit,OUT


class OptimizationControl(unittest.TestCase):
    def test_source_scope_and_replay(self):
        result=audit()
        self.assertEqual(result,json.loads((OUT/'comparison.json').read_text()))
        self.assertFalse(result['selected_by_chi2'])
        self.assertEqual(result['only_build_command_change'],'-O2 to -O1')
        self.assertGreaterEqual(result['identical_source_files'],13)


if __name__=='__main__':
    unittest.main()
