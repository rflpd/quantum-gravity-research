import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_induced_trace import coefficient, operators, predicted


class InducedTraceTests(unittest.TestCase):
    def test_product_limit(self):
        self.assertAlmostEqual(coefficient(.8,1.3,beta=0),-(.8**2+1.3**2)/2.1,places=13)

    def test_boundary_matrix(self):
        _,d2,dn = operators(9,.7)
        np.testing.assert_allclose(dn@dn,-d2+.7**2*np.eye(9),atol=1e-12)
        np.testing.assert_allclose(dn,dn.T,atol=1e-12)

    def test_endpoint_is_required(self):
        self.assertGreater(np.linalg.norm(predicted(13,False)-predicted(13)),.1)


if __name__ == '__main__':
    unittest.main()
