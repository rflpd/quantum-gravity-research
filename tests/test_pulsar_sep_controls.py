import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_controls import OUT, CASES, compare, parameter_control, digest


class Controls(unittest.TestCase):
    def test_parameter_edit(self):
        original='# interpsteps 10\ninterpsteps 250\nphysical 3.5\n'
        self.assertEqual(parameter_control(original,'interpsteps','500'),
                         '# interpsteps 10\ninterpsteps 500\nphysical 3.5\n')
        with self.assertRaises(ValueError):
            parameter_control(original+'interpsteps 300\n','interpsteps','500')

    def test_receipts(self):
        receipt=json.loads((OUT/'checks.json').read_text())
        self.assertEqual(receipt['status'],'CONTROLS_COMPLETED')
        for path,sha in receipt['outputs'].items():
            self.assertEqual(digest(OUT/path),sha)
        for name in CASES:
            self.assertEqual(compare(OUT/name/'residuals.tsv'),receipt['cases'][name]['comparison'])


if __name__=='__main__':
    unittest.main()
