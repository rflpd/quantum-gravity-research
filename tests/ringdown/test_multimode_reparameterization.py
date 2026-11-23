"""Checks for a change of coordinates, not a changed astrophysical model."""

import os
from pathlib import Path
import sys
import unittest

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg")
os.sched_setaffinity(0, {12, 13})

import jax
import jax.numpy as jnp
import numpy as np
from numpyro import handlers
from numpyro.infer import Predictive
from numpyro.infer.util import log_density

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"scripts"))
from gw_multimode_likelihood import damping_transform
from gw_multimode_reparameterization import (
    make_reparameterized, ordered_damping_from_unit,
    ordered_damping_to_unit, ordered_log_jacobian)


class ReparameterizationControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(52)
        cls.settings = {"modes":2,"marginalized":True,"mode_ordering":"g",
                        "f_min":140.,"f_max":280.,"g_min":0.,"g_max":1500.,"a_scale_max":100.}
        cls.inputs = (np.broadcast_to(np.arange(16)/4096,(2,16)),rng.normal(size=(2,16)),
                      np.broadcast_to(np.eye(16),(2,16,16)),np.array([.7,-.86]),np.array([-.4,.29]))
        cls.calculation = make_reparameterized({"inputs":cls.inputs,"settings":cls.settings})

    def test_transform_roundtrip_and_order(self):
        unit = jnp.array([[1e-10,1e-8],[.01,.99],[.5,.5],[.99,.01],[1-1e-8,1-1e-6]])
        damping = jax.vmap(lambda u:ordered_damping_from_unit(u,2.,1500.))(unit)
        recovered = jax.vmap(lambda g:ordered_damping_to_unit(g,2.,1500.))(damping)
        np.testing.assert_allclose(recovered,unit,atol=1e-11,rtol=1e-9)
        self.assertTrue(np.all(np.asarray(damping[:,1]-damping[:,0])>0))

    def test_constant_jacobian_and_normalized_density(self):
        for unit in ([.02,.8],[.5,.5],[.99,.1]):
            jac = jax.jacfwd(lambda u:ordered_damping_from_unit(u,0.,1500.))(jnp.array(unit))
            _,logdet = np.linalg.slogdet(np.asarray(jac))
            self.assertAlmostEqual(logdet,float(ordered_log_jacobian(0.,1500.)),places=11)
        self.assertAlmostEqual(np.exp(-float(ordered_log_jacobian(0.,1500.)))*1500**2/2,1.,places=12)

    def test_actual_prior_matches_order_statistics(self):
        # Predictive samples the real NumPyro sites; factor values do not reweight draws.
        samples = Predictive(self.calculation["model"],num_samples=20000,
                             return_sites=["f","g","g_unit","a_scale"])(jax.random.PRNGKey(53))
        g = np.asarray(samples["g"])/1500
        np.testing.assert_allclose(g.mean(axis=0),[1/3,2/3],atol=.008)
        np.testing.assert_allclose(np.cov(g,rowvar=False),[[1/18,1/36],[1/36,1/18]],atol=.003)
        np.testing.assert_allclose((np.asarray(samples["f"])-140).mean(axis=0)/140,[.5,.5],atol=.008)
        np.testing.assert_allclose(np.asarray(samples["a_scale"]).mean(axis=0)/100,[.5,.5],atol=.008)

    def test_matched_density_and_physical_gradient(self):
        c = self.calculation
        def repaired(theta):
            return log_density(c["model"],(),{},c["parameters"](theta))[0]
        def reference(theta):
            p = c["original_parameters"](theta)
            joint = log_density(c["original_model"],(),{},p)[0]
            jac = damping_transform(self.settings).log_abs_det_jacobian(p["g_latent"],theta[2:4])
            return joint-jac
        for theta in ([240.,200.,200.,700.,1.,1.],[210.,260.,300.,1100.,3.,3.],
                      [250.,251.,220.,221.,.1,2.]):
            actual,grad = jax.value_and_grad(repaired)(jnp.array(theta))
            expected,reference_grad = jax.value_and_grad(reference)(jnp.array(theta))
            self.assertAlmostEqual(float(actual),float(expected),places=9)
            np.testing.assert_allclose(grad,reference_grad,atol=1e-8,rtol=1e-8)

    def test_old_latent_diagnostics_are_retained(self):
        c = self.calculation
        theta = jnp.array([240.,200.,200.,700.,1.,1.])
        trace = handlers.trace(handlers.substitute(c["model"],data=c["parameters"](theta))).get_trace()
        np.testing.assert_allclose(trace["g_latent"]["value"],c["original_parameters"](theta)["g_latent"],atol=1e-12)
        self.assertEqual(trace["g_latent"]["type"],"deterministic")

    def test_reject_unreviewed_models(self):
        with self.assertRaisesRegex(ValueError,"Only"):
            make_reparameterized({"inputs":self.inputs,"settings":dict(self.settings,modes=3)})


if __name__ == "__main__":
    unittest.main()
