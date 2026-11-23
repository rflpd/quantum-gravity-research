from decimal import Decimal,localcontext
import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_phase_replay import replay,hexdecimal,CAPTURE,OUT


class PhaseReplay(unittest.TestCase):
    def test_hex_values(self):
        with localcontext() as ctx:
            ctx.prec=80
            self.assertEqual(hexdecimal('0x8p-3'),Decimal(1))
            self.assertEqual(hexdecimal('-0xap-4'),Decimal('-0.625'))
            self.assertEqual(hexdecimal('0x8.000000000000001p-3'),Decimal(1)+Decimal(2)**-63)

    def test_replay(self):
        record=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(record['native']['native_mismatches'],0)
        for precision in (80,120):
            _,result=replay(CAPTURE/'phase-2.tsv',precision)
            self.assertEqual(result,record['replay'+str(precision)])
        self.assertLess(Decimal(record['max_precision_crosscheck_us']),Decimal('1e-60'))
        # The fractional initialization must never inspect unassigned turns.
        rows=(CAPTURE/'phase-1.tsv').read_text().splitlines()
        n=int(rows[0].split()[1])
        self.assertTrue(all(line.split()[2]=='0' for line in rows[1:n+1]))


if __name__=='__main__':
    unittest.main()
