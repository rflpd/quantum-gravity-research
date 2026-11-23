import unittest
import numpy as np
from scripts.orca_response_shift_control import overlap


class ShiftTests(unittest.TestCase):
    def test_identity(self):
        np.testing.assert_array_equal(overlap([1,2,4],1),np.eye(2))

    def test_overlap_and_leakage(self):
        m=overlap([1,2,4],1.5)
        np.testing.assert_allclose(m,[[1/3,0],[2/3,1/3]])
        np.testing.assert_allclose(m.sum(axis=0),[1,1/3])
        self.assertTrue(np.all(m>=0))

    def test_bin_split_covariance(self):
        m=overlap([1,2,4],1.5)
        covariance=m@np.diag([9.,0.])@m.T
        np.testing.assert_allclose(covariance,[[1,2],[2,4]])
        self.assertAlmostEqual(covariance.sum(),9.)

    def test_invalid(self):
        for edges,scale in [([1,1,2],1),([1,2],0),([1,2],float('nan'))]:
            with self.assertRaises(ValueError):
                overlap(edges,scale)


if __name__=='__main__':
    unittest.main()
