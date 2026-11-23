import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_eta_fourier as eta


class EtaFourierTests(unittest.TestCase):
    def test_reference_and_evenness(self):
        d=np.array([0.,96.,512.,1024.,2048.])
        result=eta.transform(d)
        np.testing.assert_array_equal(eta.transform(-d),result)
        np.testing.assert_allclose(result,[eta.reference(x) for x in d],atol=1e-11,rtol=0.)

    def test_matrix_shape_and_symmetry(self):
        q=np.array([-1024.,0.,.2,1024.])
        matrix=eta.transform(q[:,None]-q[None,:])
        self.assertEqual(matrix.shape,(4,4))
        np.testing.assert_array_equal(matrix,matrix.T)
        self.assertGreaterEqual(float(np.linalg.eigvalsh(matrix).min()),-1e-12)

    def test_old_aliasing_negative_control(self):
        y,w=eta.plane.dn.quadrature(-.6,.6,192)
        old=float((w*eta.plane.dn.bump(y))@np.cos(2048*y))
        self.assertGreater(abs(old-eta.reference(2048.)),.01)
