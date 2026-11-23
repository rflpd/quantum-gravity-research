import json
from pathlib import Path
import unittest
import numpy as np
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior
from scripts.sparc_predictive_control import prediction


class RealPredictiveTests(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[1]
        case = json.loads((root/'data/derived/sparc-synthetic-validation-v1/results.json').read_text())['cases'][0]
        self.data, self.meta = np.array(case['data']), case['metadata']

    def test_two_component_matches_synthetic_implementation(self):
        old = prediction(self.data,self.meta,32,32,128)
        new = integrate_order(self.data,self.meta,32,32,128,
                              prior_factory=PhysicalAnglePrior,predictive=True)
        self.assertAlmostEqual(new['log_integral'],old['log_denominator'],places=11)
        self.assertAlmostEqual(new['log_numerator'],old['log_numerator'],places=11)

    def test_no_bulge_signed_gas_keeps_conditioned_denominator(self):
        self.data[:,5] = 0
        self.data[0,3] = -20
        plain = integrate_order(self.data,self.meta,64,64,256,prior_factory=PhysicalAnglePrior)
        new = integrate_order(self.data,self.meta,64,64,256,
                              prior_factory=PhysicalAnglePrior,predictive=True)
        self.assertEqual(plain['log_integral'],new['log_integral'])
        self.assertGreater(new['valid_prior_mass'],0)
        self.assertLess(new['valid_prior_mass'],1)
        self.assertTrue(0 <= new['probability'] <= 1)

    def test_empty_force_domain_rejected(self):
        self.data[:,3] = -100
        self.data[:,4:6] = 0
        with self.assertRaisesRegex(ValueError,'positive-force'):
            integrate_order(self.data,self.meta,32,32,128,predictive=True)
