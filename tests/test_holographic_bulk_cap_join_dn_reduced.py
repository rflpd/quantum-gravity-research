import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_reduced as reduced


class HarmonicReductionChecks(unittest.TestCase):
    def test_finite_radius_endpoint_identity(self):
        q=np.array([-2.,-.1,0.,.7,3.])
        A,_,_=reduced.plane.prepare(q,128)
        for radius in (.7,2.,10.):
            z,w=reduced.plane.dn.quadrature(0.,radius,192)
            prepared=A,z,w
            for k in (0.,.8,12.):
                original=reduced.plane.kernel(k,q,prepared)
                alternate=reduced.reduced_kernel(k,q,prepared)+reduced.endpoint(k,q,A,radius)
                np.testing.assert_allclose(original,alternate,atol=2e-13,rtol=1e-10)
        z,w=reduced.plane.dn.quadrature(0.,.7,192)
        difference=reduced.plane.kernel(.8,q,(A,z,w))-reduced.reduced_kernel(.8,q,(A,z,w))
        self.assertGreater(float(np.max(abs(difference))),1e-3)

    def test_global_eta_bound_samples(self):
        t=np.linspace(-.999,.999,2001)
        u=1/(1-t*t)
        derivative=np.exp(1-u)*(4*u**4-12*u**3+6*u*u)/.6**2
        self.assertLess(float(max(abs(derivative))),reduced.eta_second_bound())

    def test_tail_decay(self):
        self.assertLess(reduced.cutoff_bound(96.),reduced.cutoff_bound(48.)/8)
        self.assertEqual(reduced.cutoff_bound(48.,0.),0.)
