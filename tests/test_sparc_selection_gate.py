import unittest
import numpy as np
from scripts.sparc_selection_gate import select_points


class SelectionTests(unittest.TestCase):
    def test_strict_threshold_and_nonpositive_speed(self):
        np.testing.assert_array_equal(select_points(np.array([100.,100.,100.,0.,-10.]),
                                                    np.array([9.,10.,11.,1.,1.])),
                                      [True,False,False,False,False])
