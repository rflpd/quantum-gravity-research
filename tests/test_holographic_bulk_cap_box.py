import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_box import distances


class CapBoxTests(unittest.TestCase):
    def test_pointwise_not_combined(self):
        errors = distances([[2,0,2],[100,0,100]],[[1,0,1],[100,0,100]])
        self.assertEqual(errors,[1.,0.])

    def test_preserved_spacing(self):
        for n,L in ((341,6*341/255),(425,10),(511,6*511/255)):
            self.assertAlmostEqual(2*L/n,12/255,places=14)


if __name__ == '__main__':
    unittest.main()
