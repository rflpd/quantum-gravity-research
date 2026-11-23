import sys
from pathlib import Path
import unittest
import json
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_radial_source_contraction as radial


class RadialContractionTests(unittest.TestCase):
    def test_report_serialization(self):
        report = radial.make_report()
        self.assertEqual(json.loads(json.dumps(report)), report)

    def test_positive_covariance_and_contact(self):
        k = np.array([0., .1, 1., 10., 100.])
        epsilon = .03
        self.assertTrue(np.all(radial.covariance(k, epsilon)>0))
        np.testing.assert_allclose(radial.covariance(k, epsilon)-np.pi/epsilon,
                                   radial.finite_part(k, epsilon), atol=1e-13)

    def test_spectral_representation(self):
        for k in (0., .7, 12.):
            epsilon = .08
            result = 4/epsilon*quad(lambda t: t*t/(t*t+(epsilon*k)**2)/(1+t*t)**2,
                                   0., np.inf, epsabs=1e-12)[0]
            self.assertAlmostEqual(result/radial.covariance(k, epsilon), 1., places=10)
