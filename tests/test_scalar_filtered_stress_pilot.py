from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_filtered_stress_pilot as pilot


class FilteredStressTests(unittest.TestCase):
    def test_frequency_measure(self):
        ws,weights = pilot.grid(8)
        self.assertAlmostEqual(sum(weights),.2)
        self.assertAlmostEqual(sum(weights*ws),(.32**2-.12**2)/2)

    def test_constant_radial_fixture(self):
        samples = [dict(n=8,variant=0,ell=ell,index=i,R=[[1,0],[1,0]])
                   for ell in (1,2) for i in range(8)]
        pair,scatter = pilot.integrate(samples,8,0,'vacuum')
        self.assertNotEqual(pair,0)
        self.assertEqual(scatter,0)
        a = pilot.integrate(samples,8,0,'unruh_horizon')
        b = pilot.integrate(samples,8,0,'unruh_horizon',t=-3,swap=True)
        np.testing.assert_allclose(a,-b,atol=1e-15,rtol=0)


if __name__=='__main__':
    unittest.main()
