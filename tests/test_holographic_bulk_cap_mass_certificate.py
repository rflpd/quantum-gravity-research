import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_mass_certificate as certificate
from holographic_bulk_metric import source_grid


class MassCertificateTests(unittest.TestCase):
    def test_angular_average(self):
        for r in (.1,.3,np.exp(-.5)):
            numerical=quad(lambda phi:(2*r/(1+2*r*np.cos(phi)+r*r))**3,
                           0,2*np.pi,epsabs=1e-11)[0]/(2*np.pi)
            self.assertAlmostEqual(numerical/certificate.angular_average(r),1.,places=11)

    def test_enclosure_contains_actual_source_sum(self):
        result=certificate.mass_enclosure(128)
        mass=2*float(sum(source_grid(64,128)[2]))
        self.assertLess(result['both'][0],mass)
        self.assertGreater(result['both'][1],mass)

    def test_combined_bound_scaling(self):
        a=certificate.combined_tail(384,.064)['combined_upper']
        b=certificate.combined_tail(768,.064)['combined_upper']
        self.assertLess(b,a/16)
