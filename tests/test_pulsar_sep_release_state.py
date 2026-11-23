import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_release_state_audit import OUT, audit


class ReleaseStateTest(unittest.TestCase):
    def test_static_audit_replay(self):
        result = audit()
        self.assertEqual(result, json.loads((OUT / 'audit.json').read_text()))
        self.assertEqual(set(result['reference_arrays']), {'res', 'errs', 'toas', 'npar'})
        self.assertFalse(result['author_code_executed'])
        self.assertFalse(result['exact_evaluation_state_identity_proven'])
        self.assertFalse(result['author_mismatch_proven'])


if __name__ == '__main__':
    unittest.main()
