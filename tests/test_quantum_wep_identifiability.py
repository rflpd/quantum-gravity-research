import hashlib
import json
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quantum_wep_identifiability as module


class WepIdentifiabilityTest(unittest.TestCase):
    def test_record(self):
        saved=json.loads((module.OUT/'checks.json').read_text())
        self.assertEqual(saved.pop('script_sha256'),hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest())
        self.assertEqual(saved,module.calculate())

    def test_exact_invariance_and_contrasts(self):
        d=module.calculate()
        matrix=np.array(d['design'])
        p=np.array([3,7,11,13,17])
        null=np.array(d['null_direction'])
        for shift in (-100,1,100):
            np.testing.assert_array_equal(matrix@p,matrix@(p+shift*null))
        contrast=np.array(d['contrast_transform'])
        np.testing.assert_array_equal(contrast@(matrix@p),[10,11,13,17])
        self.assertEqual(np.linalg.matrix_rank(np.tile(matrix,(100,1))),4)
        # An independent measurement of b0 supplies the missing direction.
        independent=np.vstack((matrix,[0,1,0,0,0]))
        self.assertEqual(np.linalg.matrix_rank(independent),5)


if __name__=='__main__':unittest.main()
