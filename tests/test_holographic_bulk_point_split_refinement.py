import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_point_split_refinement as refinement


class PointSplitRefinementTests(unittest.TestCase):
    def test_axes_separated(self):
        controls = refinement.comparison([1.,2.,3.,4.],2.)
        self.assertEqual(controls['radial'],[.5,.5])
        self.assertEqual(controls['angular'],[1.,1.])

    def test_cartesian_controls(self):
        self.assertEqual(set(refinement.CONFIGS),{(r,a) for r in (80,128) for a in (128,256)})


if __name__ == '__main__':
    unittest.main()
