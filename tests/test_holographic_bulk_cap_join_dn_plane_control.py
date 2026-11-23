import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_plane_control as control


class PlaneControlChecks(unittest.TestCase):
    def test_split_measure_and_polynomial(self):
        for inner,outer in ((0,128),(32,128),(48,160)):
            q,w=control.positive_grid(inner,outer)
            self.assertTrue(np.all(np.diff(q)>0))
            self.assertAlmostEqual(float(sum(w)),48.,places=11)
            self.assertAlmostEqual(float(w@q**2)/(48.**3/3),1.,places=12)

    def test_first_derivative_bound_scaling(self):
        self.assertEqual(control.first_derivative_tail(96.),control.first_derivative_tail(48.)/2)
        self.assertGreater(control.first_derivative_tail(48.),1.)
        with self.assertRaises(ValueError):
            control.first_derivative_tail(0.)
