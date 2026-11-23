import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_banded_plane as banded


class BandedGridTests(unittest.TestCase):
    def test_all_bands_cover_domain(self):
        for orders in (banded.BASE,banded.FINE):
            q,w=banded.bands(banded.EDGES,orders)
            self.assertEqual(len(q),sum(orders))
            self.assertTrue(np.all(np.diff(q)>0))
            self.assertAlmostEqual(float(sum(w)),1024.,places=10)
            self.assertAlmostEqual(float(w@q)/(1024.**2/2),1.,places=12)

    def test_anchor_and_refinement_cases(self):
        self.assertEqual(len(banded.CASES[0][1]),3)
        self.assertEqual(banded.EDGES[len(banded.CASES[0][1])],48.)
        self.assertEqual(banded.CASES[1][2],banded.CASES[2][2])
        self.assertEqual(banded.CASES[1][1],banded.CASES[3][1])
