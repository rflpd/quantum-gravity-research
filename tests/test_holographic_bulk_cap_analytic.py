import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_analytic import GAP,scaled_leg,norms
from holographic_bulk_heat_preparation import cap_leg


class CapAnalyticTests(unittest.TestCase):
    def test_existing_leg_agreement(self):
        for E in (.5,3.,10.):
            actual = scaled_leg(-GAP,.02,np.array([E]))[0]*np.exp(-GAP*E/2)
            expected = float(cap_leg(np.array([-GAP]),.02,E,144)[0])
            self.assertAlmostEqual(actual,expected,places=13)

    def test_large_energy_is_finite(self):
        values = scaled_leg(-GAP,.02,np.array([100.,1000.,10000.]))
        self.assertTrue(np.all(np.isfinite(values)))
        self.assertTrue(np.all((values>=0)&(values<=1)))

    def test_analytic_margin_required(self):
        with self.assertRaises(ValueError):
            norms(-GAP,.02,0,GAP/2)


if __name__ == '__main__':
    unittest.main()
