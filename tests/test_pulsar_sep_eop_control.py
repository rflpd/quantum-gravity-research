import json
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_eop_control import OUT,WORK,ROOT,hybrid,compare,digest


class EOPControl(unittest.TestCase):
    def test_scope_and_replay(self):
        scope=json.loads((OUT/'scope.json').read_text())
        original=WORK/'runtime/earth/eopc04_IAU2000.62-now'
        old=ROOT/'.tools/pulsar-reconstruction-v1/tempo2/T2runtime/earth/eopc04_IAU2000.62-now'
        generated,changed=hybrid(original.read_text(),old.read_text())
        staged=OUT/'workspace/runtime/earth/eopc04_IAU2000.62-now'
        self.assertEqual(generated,staged.read_text())
        self.assertEqual(changed,scope['changed_node_mjds'])
        self.assertEqual(digest(staged),scope['hybrid_sha256'])
        self.assertEqual(scope['input_differences'],['runtime/earth/eopc04_IAU2000.62-now'])
        self.assertTrue(scope['all_rows_bracketed'])
        self.assertEqual(compare(OUT/'execution/residuals.tsv'),json.loads((OUT/'comparison.json').read_text()))


if __name__=='__main__':
    unittest.main()
