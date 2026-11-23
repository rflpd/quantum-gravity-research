import unittest
import numpy as np
from scripts.eht_calibration_tangent_gate import design, whiten, project


class TangentTests(unittest.TestCase):
    def test_design_matches_finite_station_change(self):
        rng=np.random.default_rng(23)
        mean=rng.normal(size=(3,2,2))+1j*rng.normal(size=(3,2,2))
        first,second=np.array(['A','A','B']),np.array(['B','C','C'])
        sigma=np.ones_like(mean.real)
        jac=design(mean,sigma,first,second)
        e=np.array([[1.,0.],[0.,0.]])
        step=1e-5
        changed=mean.copy()
        changed[first=='A']=(np.eye(2)+step*e)@mean[first=='A']
        np.testing.assert_allclose(whiten((changed-mean)/step,sigma),jac[:,0],atol=1e-10)

    def test_nuisance_direction_removed(self):
        rng=np.random.default_rng(17)
        j=rng.normal(size=(60,20))
        v=j@rng.normal(size=20)
        residual,rank=project(v,j)
        self.assertEqual(rank,20)
        self.assertLess(np.linalg.norm(residual),1e-12)


if __name__=='__main__':
    unittest.main()
