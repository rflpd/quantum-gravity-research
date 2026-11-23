from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import audit_holographic_quantum_goal as audit


class QuantumAuditTests(unittest.TestCase):
    def test_coverage_accepts_complete(self):
        self.assertTrue(audit.coverage([{'x':1},{'x':2}],('x',),{(1,),(2,)}))

    def test_coverage_rejects_missing_and_duplicate(self):
        self.assertFalse(audit.coverage([{'x':1}],('x',),{(1,),(2,)}))
        self.assertFalse(audit.coverage([{'x':1},{'x':1}],('x',),{(1,),(2,)}))

    def test_changed_hash_is_rejected(self):
        self.assertFalse(audit.hashes_match({'scripts/holographic_moving_entropy.py':'0'*64}))


if __name__=='__main__':
    unittest.main()
