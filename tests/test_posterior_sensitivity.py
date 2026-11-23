import sys
import json
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from gw_posterior_sensitivity import normalized_weights,weighted_quantiles,weighted_shift,validate_audit_config


class ImportanceControls(unittest.TestCase):
    def test_partition_and_control_order_are_guarded(self):
        path = Path(__file__).resolve().parents[1]/"config/gw250114_sensitivity_audit_v1.json"
        config = json.loads(path.read_text())
        validate_audit_config(config)
        for key,value in (("workers",3),("evaluation_batch_size",31),("worker_cpus",[12,12,14,15]),
                          ("covariance_variants",list(reversed(config["covariance_variants"]))),
                          ("reference_runs",[config["reference_runs"][0]]*2)):
            with self.assertRaises(ValueError):
                validate_audit_config({**config,key:value})

    def test_additive_log_weight_constant_cancels(self):
        x = np.array([-3.,0.,2.])
        np.testing.assert_allclose(normalized_weights(x),normalized_weights(x+10000),rtol=2e-12)

    def test_uniform_weights_preserve_mean(self):
        x = np.arange(15.)
        shift,influence = weighted_shift(x,normalized_weights(np.zeros(len(x))))
        self.assertAlmostEqual(shift,0.,places=13)
        np.testing.assert_allclose(influence,0.,atol=2e-14)

    def test_gaussian_exponential_tilt(self):
        x = np.linspace(-9,9,10001)
        w = normalized_weights(-.5*x*x+.25*x)
        self.assertAlmostEqual(float(w@x),.25,places=12)
        self.assertAlmostEqual(float(w@((x-.25)**2)),1.,places=12)

    def test_zero_weights_quantiles_and_scale_invariance(self):
        x,w = np.array([0.,1.,2.,3.]),np.array([0.,1.,1.,0.])
        np.testing.assert_allclose(weighted_quantiles(x,w,(0.,.5,1.)),[1.,1.5,2.])
        np.testing.assert_allclose(weighted_quantiles(x,w),weighted_quantiles(x,10*w))

    def test_paired_influence_has_zero_mean(self):
        x = np.arange(12.)
        w = normalized_weights(.1*x)
        shift,influence = weighted_shift(x,w)
        self.assertAlmostEqual(shift,float(w@x-x.mean()),places=13)
        self.assertAlmostEqual(float(influence.mean()),0.,places=13)

    def test_invalid_inputs_rejected(self):
        for values in ([],[np.nan],[np.inf]):
            with self.assertRaises(ValueError):
                normalized_weights(values)
        for weights in ([0.,0.],[-1.,2.],[np.nan,1.]):
            with self.assertRaises(ValueError):
                weighted_quantiles([1.,2.],weights)


if __name__ == "__main__":
    unittest.main()
