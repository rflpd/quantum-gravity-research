import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_trace_audit import audit,OUT


class TraceAudit(unittest.TestCase):
    def test_replay(self):
        result=audit()
        self.assertEqual(result,json.loads((OUT/'audit.json').read_text()))
        self.assertTrue(result['residual_bytes_identical'])
        self.assertEqual(len(result['calls']),2)
        for call in result['calls']:
            self.assertEqual(call['routes'],{'UTC(OP) -> UTC(GPS) -> UTC -> TAI -> TT(BIPM2019)':12474})
            self.assertEqual(call['additional_parsed_flag_counts'],{'-NewPAR4ft1200s':11360})


if __name__=='__main__':
    unittest.main()
