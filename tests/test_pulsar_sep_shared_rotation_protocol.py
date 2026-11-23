import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_shared_rotation_protocol import OUT,protocol


class SharedRotationProtocolTest(unittest.TestCase):
    def test_frozen_contract_and_sources(self):
        p=json.loads((OUT/'protocol.json').read_text())
        self.assertEqual(p,protocol())
        self.assertEqual([c['shift'] for c in p['cases']],[0,-1,1,-.5,.5])
        self.assertEqual(p['baseline_integration_count'],1)
        self.assertTrue(p['first_zero_residual_bytes_identical'])
        self.assertFalse(p['parameter_object_copies'])
        self.assertFalse(p['original_nuisance_qualification_replaced'])
        self.assertFalse(p['new_physical_constraint'])


if __name__=='__main__':
    unittest.main()
