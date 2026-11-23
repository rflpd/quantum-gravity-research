"""Reference inputs and equivalent Gaussian likelihoods for local verification.

Callers configure CPU affinity, threads and JAX precision before importing this.
The cached inverse is a numerical experiment, not an installed ringdown patch.
"""

import ast
import json
from pathlib import Path

import h5py
import jax.numpy as jnp
import jax.scipy as jsp
import numpy as np
import numpyro
from numpyro import distributions as dist, handlers
import ringdown as rd
from ringdown import model as rm
from scipy.linalg import cholesky, solve_triangular, toeplitz

from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
REFERENCE_SHA = "e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8"


def load_reference():
    if sha256(REFERENCE) != REFERENCE_SHA:
        raise ValueError("Reference integrity mismatch")
    with h5py.File(REFERENCE) as file:
        config = json.loads(file.attrs["config"])
        np.testing.assert_array_equal(file["constant_data/scale"][:], [1.])
        times = file["constant_data/time"][:]
        strain_scale = 1e-21
        strains = file["observed_data/strain"][:] / strain_scale
        acfs = file["constant_data/acf"][:] / strain_scale**2
        fp, fc = file["constant_data/fp"][:], file["constant_data/fc"][:]
    factors = np.array([cholesky(toeplitz(a), lower=True) for a in acfs])
    settings = {key: ast.literal_eval(value) for key, value in config["model"].items()}
    settings["a_scale_max"] /= 1e-21
    if settings["modes"] != [(1, -2, 2, 2, 0)] or not settings["marginalized"]:
        raise ValueError("Only reviewed single-mode marginalized benchmark supported")
    return {"inputs": (times, strains, factors, fp, fc), "settings": settings, "config": config}


def make_likelihoods(reference, cache_inverse=False):
    times, strains, factors, fp, fc = reference["inputs"]
    inputs = tuple(map(jnp.asarray, reference["inputs"]))
    white_y = np.array([solve_triangular(l, y, lower=True) for l, y in zip(factors, strains)])
    noise = -.5 * np.sum(white_y**2) - sum(np.log(np.diag(l)).sum() for l in factors)
    coefficients = jnp.asarray(rd.qnms.KerrMode((1, -2, 2, 2, 0)).coefficients)
    model = rm.make_model(**reference["settings"])

    def fg(theta):
        return (rm.chi_factors(theta[1], coefficients[0:1]) / (theta[0] * rd.qnms.T_MSUN),
                rm.chi_factors(theta[1], coefficients[1:2]) / (theta[0] * rd.qnms.T_MSUN))

    def designs(theta):
        frequency, damping = fg(theta)
        return rm.rd_design_matrix(inputs[0], frequency, damping, inputs[3], inputs[4], theta[2:3])

    def library(theta):
        trace = handlers.trace(handlers.substitute(model, data={"m": theta[0], "chi": theta[1], "a_scale": theta[2:3]})).get_trace(*inputs)
        return sum(trace[f"logl_{i}"]["fn"].log_prob(trace[f"logl_{i}"]["value"]).sum() for i in range(len(strains)))

    def combine(white):
        precision = jnp.eye(white.shape[2]) + jnp.einsum("ink,inl->kl", white, white)
        rhs = jnp.einsum("ink,in->k", white, jnp.asarray(white_y))
        chol = jsp.linalg.cholesky(precision, lower=True)
        return noise + .5 * rhs @ jsp.linalg.cho_solve((chol, True), rhs) - jnp.log(jnp.diag(chol)).sum()

    def whitened(theta):
        matrix = designs(theta)
        return combine(jnp.stack([jsp.linalg.solve_triangular(inputs[2][i], matrix[i], lower=True) for i in range(len(strains))]))

    likelihoods = {"library": library, "whitened": whitened}
    if cache_inverse:
        inverse = jnp.asarray(np.array([solve_triangular(l, np.eye(len(l)), lower=True) for l in factors]))

        def cached(theta):
            return combine(jnp.matmul(inverse, designs(theta)))

        likelihoods["cached"] = cached
    return {"likelihoods": likelihoods, "model": model, "inputs": inputs, "fg": fg, "designs": designs}


def sampling_model(reference, calculation, variant):
    if variant == "library":
        def model():
            return calculation["model"](*calculation["inputs"])
        return model
    likelihood = calculation["likelihoods"][variant]
    settings = reference["settings"]

    def model():
        mass = numpyro.sample("m", dist.Uniform(settings["m_min"], settings["m_max"]))
        spin = numpyro.sample("chi", dist.Uniform(settings["chi_min"], settings["chi_max"]))
        scale = numpyro.sample("a_scale", dist.Uniform(0., settings["a_scale_max"]), sample_shape=(1,))
        theta = jnp.concatenate((jnp.array([mass, spin]), scale))
        frequency, damping = calculation["fg"](theta)
        numpyro.deterministic("f", frequency)
        numpyro.deterministic("g", damping)
        numpyro.factor("logl", likelihood(theta))
    return model
