import hashlib
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_eop import ROOT, RAW, OUT, parse, audit


class EarthOrientation(unittest.TestCase):
    def test_receipt_replay(self):
        receipt = json.loads((OUT/'checks.json').read_text())
        for path, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        old = ROOT/'.tools/pulsar-reconstruction-v1/tempo2/T2runtime/earth/eopc04_IAU2000.62-now'
        result = audit((RAW/'eopc04_IAU2000.62-now').read_bytes(), old.read_bytes())
        self.assertEqual(result, {k:v for k,v in receipt.items() if k!='hashes'})
        self.assertEqual(result['bracketed_observations'], 12474)

    def test_reject_invalid_tables(self):
        text = (RAW/'eopc04_IAU2000.62-now').read_text()
        lines = text.splitlines()
        index = next(i for i,line in enumerate(lines) if line.split() and line.split()[0]=='2015')
        for bad in (text.replace('14 C04', '20 C04'),
                    '\n'.join(lines[:index]+lines[index+1:]),
                    '\n'.join(lines[:index]+[lines[index]]+lines[index:])):
            with self.assertRaises(ValueError):
                parse(bad)


if __name__ == '__main__':
    unittest.main()
