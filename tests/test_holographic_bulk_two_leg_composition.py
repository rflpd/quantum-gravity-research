import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_two_leg_composition as comp


class CompositionTests(unittest.TestCase):
    def test_initial_orientation(self):
        row = dict(volume=comp.base.packed(3j),faces={'0:0':comp.base.packed(np.array([0,2j,0]))})
        exchange,initial = comp.auxiliary_values(row)
        self.assertEqual(exchange,3j)
        self.assertEqual(initial,-2j)

    def test_excluded_auxiliary_does_not_hide_actual_face(self):
        row = dict(volumes=comp.base.packed(np.array([1,2,3])),face_sum=comp.base.packed(0j),
                   faces={'0:0':comp.base.packed(0j)})
        changed = dict(row,volumes=comp.base.packed(np.array([1,2,30])))
        self.assertEqual(comp.physical_differences(changed,row,1)['maximum'],0)
        changed['faces'] = {'0:0':comp.base.packed(.1)}
        self.assertEqual(comp.physical_differences(changed,row,1)['maximum'],.1)


if __name__ == '__main__':
    unittest.main()
