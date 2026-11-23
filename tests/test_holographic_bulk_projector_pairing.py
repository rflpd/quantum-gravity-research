import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_projector_pairing as pairing


class ProjectorPairingTests(unittest.TestCase):
    def test_metric_operator(self):
        point = (.04,1.9,.5)
        function = lambda p:np.diag(pairing.fold.ward.metric(np.asarray(p[1])))
        h,dh,l = pairing.operator_jet(function,point,.001)
        self.assertLess(np.linalg.norm(dh)/np.linalg.norm(h),1e-9)
        np.testing.assert_allclose(l,-2*h,rtol=1e-7,atol=1e-8)

    def test_actual_descendant_operator(self):
        point = (.04,1.9,.5)
        function = lambda p:pairing.fold.join.source_hessian(*p,64)[2]
        h,_,l = pairing.operator_jet(function,point,.001)
        self.assertLess(pairing.relative(l,h),1e-5)

    def test_analytic_probe_transform(self):
        point = (.04,1.9,.5)
        _,g,h,dh = pairing.probe_jet(point,256)
        _,oldg,oldh = pairing.probe.rindler_jet(point,256)
        self.assertLess(pairing.relative(g,oldg),1e-10)
        self.assertLess(pairing.relative(h,oldh),1e-10)
        self.assertLess(pairing.relative(dh,np.swapaxes(dh,0,1)),1e-10)

    def test_cap_faces_include_time(self):
        p,t = pairing.cap_data(3,4,64)
        self.assertGreater(len(p),0)
        self.assertTrue(np.any(p[:,0] == pairing.fold.CAP[0][0]))
        self.assertTrue(np.any(p[:,0] == pairing.fold.CAP[0][1]))
        self.assertTrue(np.all(np.isfinite(t)))

    def test_invalid_stencil(self):
        with self.assertRaises(ValueError):
            pairing.operator_jet(lambda p:np.eye(3),(0,1.001,0),.001)


if __name__ == '__main__':
    unittest.main()
