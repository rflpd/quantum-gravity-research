"""Multimode algebra/prior controls; no observational detection claim."""

import os
from pathlib import Path
import sys
import unittest

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg")
os.sched_setaffinity(0,{12,13})

import jax
import jax.numpy as jnp
import numpy as np
from numpyro.infer.util import log_density
from scipy.linalg import block_diag, cholesky, cho_solve

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
from gw_multimode_likelihood import make_multimode, damping_transform
from gw_reference_likelihood import make_likelihoods
from gw_posterior_sensitivity import make_batched_likelihood
from gaussian_ringdown_check import marginal_log_likelihood


class MultimodeControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(15)
        factors = np.array([cholesky(a@a.T+np.eye(20),lower=True) for a in rng.normal(size=(2,20,20))])
        cls.inputs = (np.broadcast_to(np.arange(20)/4096,(2,20)),rng.normal(size=(2,20)),
                      factors,np.array([.7,-.86]),np.array([-.4,.29]))
        cls.kerr = {"modes":[(1,-2,2,2,0),(1,-2,2,2,1)],"marginalized":True,
            "a_scale_max":100.,"m_min":18.4089747,"m_max":118.4089747,"chi_min":0.,"chi_max":.99}
        cls.agnostic = dict(cls.kerr,modes=2,f_min=140.,f_max=280.,g_min=0.,g_max=1500.,mode_ordering="g")
        cls.cases = [(cls.kerr,[73.,.75,1.4,2.]),(cls.agnostic,[240.,210.,220.,650.,1.4,2.])]

    def test_likelihood_and_gradients(self):
        for settings,point in self.cases:
            calculation = make_multimode({"inputs":self.inputs,"settings":settings})
            theta = jnp.array(point)
            expected,gradient = jax.value_and_grad(calculation["likelihoods"]["library"])(theta)
            value,actual = jax.value_and_grad(calculation["likelihoods"]["whitened"])(theta)
            np.testing.assert_allclose(actual,gradient,atol=1e-9,rtol=1e-9)
            self.assertAlmostEqual(float(expected),float(value),places=10)

    def test_independent_full_covariance_and_waveform(self):
        for settings,point in self.cases:
            calculation = make_multimode({"inputs":self.inputs,"settings":settings})
            theta = jnp.array(point)
            f,g,a = map(np.asarray,calculation["physical"](theta))
            t,y,factors,fp,fc = self.inputs
            phase = 2*np.pi*t[:,:,None]*f
            cosine = a*np.exp(-t[:,:,None]*g)*np.cos(phase)
            sine = a*np.exp(-t[:,:,None]*g)*np.sin(phase)
            matrix = np.concatenate([fp[:,None,None]*cosine,fp[:,None,None]*sine,
                                     fc[:,None,None]*cosine,fc[:,None,None]*sine],axis=2)
            np.testing.assert_allclose(matrix,calculation["designs"](theta),atol=1e-12)
            matrix = np.concatenate(matrix)
            cov = block_diag(*[l@l.T for l in factors])+matrix@matrix.T
            chol = cholesky(cov,lower=True)
            expected = -.5*y.ravel()@cho_solve((chol,True),y.ravel())-np.log(np.diag(chol)).sum()
            self.assertAlmostEqual(float(calculation["likelihoods"]["whitened"](theta)),expected,places=10)

    def test_joint_prior_and_likelihood(self):
        for settings,point in self.cases:
            calculation = make_multimode({"inputs":self.inputs,"settings":settings})
            values = calculation["parameters"](jnp.array(point))
            actual = log_density(calculation["model"],(),{},values)[0]
            expected = log_density(calculation["original_model"],(),{},values)[0]
            self.assertAlmostEqual(float(actual),float(expected),places=10)

    def test_ordering_jacobian_is_preserved(self):
        calculation = make_multimode({"inputs":self.inputs,"settings":self.agnostic})
        point = jnp.array(self.cases[1][1])
        parameters = calculation["parameters"](point)
        joint = log_density(calculation["model"],(),{},parameters)[0]
        jac = damping_transform(self.agnostic).log_abs_det_jacobian(parameters["g_latent"],point[2:4])
        expected_prior = -2*np.log(140)-2*np.log(100)+jac
        self.assertAlmostEqual(float(joint-calculation["likelihoods"]["whitened"](point)),float(expected_prior),places=10)

    def test_zero_second_signal_equals_single_mode(self):
        settings = dict(self.kerr,modes=[(1,-2,2,2,0)])
        single = make_likelihoods({"inputs":self.inputs,"settings":settings})
        multi = make_multimode({"inputs":self.inputs,"settings":self.kerr})
        expected = single["likelihoods"]["whitened"](jnp.array([73.,.75,1.4]))
        actual = multi["likelihoods"]["whitened"](jnp.array([73.,.75,1.4,0.]))
        self.assertAlmostEqual(float(actual),float(expected),places=10)

    def test_coincident_oscillations_only_determine_combined_scale(self):
        settings = dict(self.kerr,modes=[(1,-2,2,2,0)])
        single = make_likelihoods({"inputs":self.inputs,"settings":settings})
        mass,spin,a,b = 73.,.75,1.4,2.1
        combined = jnp.array([mass,spin,np.hypot(a,b)])
        f,g = single["fg"](combined)
        multi = make_multimode({"inputs":self.inputs,"settings":self.agnostic})
        theta = jnp.array([f[0],f[0],g[0],g[0],a,b])
        # This is a likelihood boundary limit, not a point in the ordered prior.
        expected = single["likelihoods"]["whitened"](combined)
        actual = multi["likelihoods"]["whitened"](theta)
        self.assertAlmostEqual(float(actual),float(expected),places=10)

    def test_reject_unreviewed_settings(self):
        with self.assertRaisesRegex(ValueError,"Unsupported"):
            make_multimode({"inputs":self.inputs,"settings":dict(self.kerr,single_polarization=True)})

    def test_batched_multimode_and_detector_controls(self):
        for settings,point in self.cases:
            calculation = make_multimode({"inputs":self.inputs,"settings":settings})
            factors,y = self.inputs[2],self.inputs[1]
            groups,cases = [factors,factors*.9,factors*1.1],[y,y+.05]
            function = make_batched_likelihood(calculation["designs"],groups,cases)
            theta = np.array([point,point])
            values = np.asarray(function(theta))
            design = np.asarray(calculation["designs"](jnp.asarray(point)))
            for c,l in enumerate(groups):
                for s,strain in enumerate(cases):
                    expected = marginal_log_likelihood(strain,l,design)
                    np.testing.assert_allclose(values[:,c,s],expected,atol=1e-10)
            for d in range(2):
                detector = make_batched_likelihood(lambda t:calculation["designs"](t)[d:d+1],
                    [factors[d:d+1]],[y[d:d+1]])
                expected = marginal_log_likelihood(y[d:d+1],factors[d:d+1],design[d:d+1])
                np.testing.assert_allclose(np.asarray(detector(theta)).ravel(),expected,atol=1e-10)


if __name__ == "__main__":
    unittest.main()
