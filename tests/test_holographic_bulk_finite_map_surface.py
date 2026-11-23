import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_finite_map_surface as surface


class FiniteMapSurfaceTests(unittest.TestCase):
    def test_metric_vs_vector(self):
        y,h=.7,5e-5
        derivative=(surface.local(y+h)['tangent']-surface.local(y-h)['tangent'])/(2*h)
        self.assertLess(abs(derivative-surface.local(y)['area']),1e-9)

    def test_reflection(self):
        left,right=surface.local(-.7),surface.local(.7)
        self.assertAlmostEqual(left['normal'],right['normal'],places=12)
        self.assertAlmostEqual(left['tangent'],-right['tangent'],places=12)
        self.assertAlmostEqual(left['pair'],right['pair'],places=12)

    def test_nontrivial_surface_data(self):
        value=surface.local(0.)
        self.assertGreater(abs(value['normal']),1e-8)
        self.assertGreater(abs(value['pair']),1e-12)


if __name__=='__main__':
    unittest.main()
