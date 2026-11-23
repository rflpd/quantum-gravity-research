"""Small integration controls, run with .tools/ringdown/bin/python."""

import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg",
                  XLA_FLAGS="--xla_force_host_platform_device_count=2")
os.sched_setaffinity(0, {13, 14})

import jax
import jax.numpy as jnp
import numpy as np
import numpyro
from numpyro import distributions as dist
from numpyro.infer import MCMC, NUTS
from numpyro.infer.util import log_density
from scipy.linalg import cholesky

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from gaussian_ringdown_check import marginal_log_likelihood
from gw_reference_likelihood import load_reference, make_likelihoods, sampling_model
from gw_posterior_sensitivity import make_batched_likelihood


class ReferenceLikelihoodControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(20260914)
        matrices = rng.normal(size=(2, 12, 12))
        factors = np.array([cholesky(a@a.T+np.eye(12), lower=True) for a in matrices])
        cls.reference = {"inputs": (np.broadcast_to(np.arange(12)/4096, (2,12)), rng.normal(size=(2,12)),
                          factors, np.array([.7,-.86]), np.array([-.4,.29])),
            "settings": {"modes": [(1,-2,2,2,0)], "marginalized": True, "a_scale_max":100.,
                         "m_min":18.4089747, "m_max":118.4089747, "chi_min":0., "chi_max":.99}}
        cls.calculation = make_likelihoods(cls.reference, cache_inverse=True)

    def test_likelihoods_and_gradients_agree(self):
        for point in ([60.,.5,.8], [73.,.75,1.4], [90.,.9,10.]):
            theta = jnp.array(point)
            matrix = np.asarray(self.calculation["designs"](theta))
            independent = marginal_log_likelihood(self.reference["inputs"][1], self.reference["inputs"][2], matrix)
            baseline, gradient = jax.value_and_grad(self.calculation["likelihoods"]["library"])(theta)
            self.assertAlmostEqual(float(baseline), independent, places=10)
            for name in ("whitened", "cached"):
                value, derivative = jax.value_and_grad(self.calculation["likelihoods"][name])(theta)
                self.assertAlmostEqual(float(value), float(baseline), places=10)
                np.testing.assert_allclose(derivative, gradient, atol=1e-9, rtol=1e-9)

    def test_joint_density_and_uniform_prior_measure_agree(self):
        theta = jnp.array([73.,.75,1.4])
        values = {"m": theta[0], "chi": theta[1], "a_scale":theta[2:3]}
        expected = self.calculation["likelihoods"]["library"](theta)-np.log(100*.99*100)
        for name in ("library", "whitened", "cached"):
            model = sampling_model(self.reference, self.calculation, name)
            self.assertAlmostEqual(float(log_density(model, (), {}, values)[0]), float(expected), places=10)

    def test_changed_reference_is_rejected(self):
        with patch("gw_reference_likelihood.sha256", return_value="changed"):
            with self.assertRaisesRegex(ValueError, "integrity"):
                load_reference()

    def test_batched_data_covariance_grid_matches_independent_gaussian(self):
        factors = self.reference["inputs"][2]
        y = self.reference["inputs"][1]
        groups, cases = [factors, factors*1.03], [y,y+.02]
        function = make_batched_likelihood(self.calculation["designs"],groups,cases)
        points = np.array([[60.,.5,.8],[73.,.75,1.4],[90.,.9,10.]])
        values = np.asarray(function(points))
        self.assertEqual(values.shape,(3,2,2))
        for i,point in enumerate(points):
            design = np.asarray(self.calculation["designs"](jnp.array(point)))
            for c,l in enumerate(groups):
                for s,strain in enumerate(cases):
                    self.assertAlmostEqual(values[i,c,s],marginal_log_likelihood(strain,l,design),places=10)

    def test_chunked_sampling_continues_without_repeating_draws(self):
        def model():
            numpyro.sample("x", dist.Normal(0., 1.))
        kernel = NUTS(model)
        chunked = MCMC(kernel, num_warmup=32, num_samples=16, num_chains=2, progress_bar=False)
        chunked.warmup(jax.random.PRNGKey(14))
        initial = chunked.post_warmup_state
        chunks = []
        for _ in range(2):
            chunked.run(chunked.post_warmup_state.rng_key)
            chunks.append(np.asarray(chunked.get_samples(group_by_chain=True)["x"]))
            chunked.post_warmup_state = chunked.last_state
        full = MCMC(kernel, num_warmup=32, num_samples=32, num_chains=2, progress_bar=False)
        full.post_warmup_state = initial
        full.run(initial.rng_key)
        np.testing.assert_allclose(np.concatenate(chunks, axis=1), full.get_samples(group_by_chain=True)["x"], atol=1e-12, rtol=1e-12)
        self.assertFalse(np.array_equal(chunks[0], chunks[1]))


if __name__ == "__main__":
    unittest.main()
