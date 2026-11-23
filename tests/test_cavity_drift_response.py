import unittest
import numpy as np
from scripts.cavity_drift_response import audit, design


class DriftResponseTest(unittest.TestCase):
    def test_nullspace_and_independent_projection(self):
        t = np.r_[np.arange(70),np.arange(90,130)].astype(float)
        n,s,r = design(t,.007)
        direct = s-n@np.linalg.lstsq(n,s,rcond=None)[0]
        np.testing.assert_allclose(r,direct,atol=1e-13)
        np.testing.assert_allclose(n.T@r,0,atol=1e-12)

    def test_phase_energy_bounds_and_time_origin(self):
        t = np.r_[np.arange(70),np.arange(90,130)].astype(float)
        result = audit(t,.007)
        shifted = audit(t+123.45,.007)
        for k in ('min_retained_energy','max_retained_energy'):
            self.assertAlmostEqual(result[k],shifted[k],places=12)
        _,s,r = design(t,.007)
        for phase in np.linspace(0,2*np.pi,100):
            a = np.array([np.cos(phase),np.sin(phase)])
            fraction = np.linalg.norm(r@a)**2/np.linalg.norm(s@a)**2
            self.assertGreaterEqual(fraction+1e-12,result['min_retained_energy'])
            self.assertLessEqual(fraction-1e-12,result['max_retained_energy'])

    def test_joint_injection(self):
        self.assertLess(audit(np.arange(1000),.001)['joint_injection_max_coefficient_error'],1e-12)


if __name__ == '__main__':
    unittest.main()
