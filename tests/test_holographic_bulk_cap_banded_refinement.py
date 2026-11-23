import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_banded_refinement as refinement


class RefinementDesign(unittest.TestCase):
    def test_independent_cases(self):
        baseline=refinement.CASES[0][1:]
        for case in refinement.CASES[1:5]:
            self.assertEqual(sum(a!=b for a,b in zip(baseline,case[1:])),1)
        self.assertTrue(refinement.CASES[-1][-1])

    def test_base_matches_pilot(self):
        self.assertEqual(refinement.CASES[0][1:],(64,128,1,192,False))
        self.assertEqual(refinement.banded.CASES[1][1],refinement.banded.BASE)
