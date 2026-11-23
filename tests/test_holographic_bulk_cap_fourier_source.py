import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_fourier_source as source


class CappedFourierSourceTests(unittest.TestCase):
    def test_reference_and_reflection(self):
        q=np.array([0.,1.,48.,128.,1024.])
        b=np.array([-source.plane.dn.GAP,-.5,-2.])
        h=source.transform(q,b,256)
        np.testing.assert_allclose(source.transform(-q,b,256),h.conj(),atol=1e-14)
        expected=np.array([[source.reference(k,center) for center in b] for k in q])
        np.testing.assert_allclose(h,expected,atol=1e-11,rtol=0.)

    def test_invalid_centers(self):
        with self.assertRaises(ValueError):
            source.transform([0.],[0.])
        with self.assertRaises(ValueError):
            source.transform([float('nan')],[-1.])

    def test_covariance_reflection(self):
        q=np.array([-1024.,-1.,0.,1.,1024.])
        matrix=source.covariance(q,16,128)
        np.testing.assert_allclose(matrix,matrix.T,atol=1e-14)
        np.testing.assert_allclose(matrix,matrix[::-1,::-1],atol=1e-14)
        self.assertGreaterEqual(float(np.linalg.eigvalsh(matrix).min()),-1e-14)
