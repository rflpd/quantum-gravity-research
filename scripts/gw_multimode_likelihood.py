"""Versioned two-mode likelihood preserving the library's exact prior sites."""

import ast
import json
from pathlib import Path

import jax.numpy as jnp
import jax.scipy as jsp
import numpy as np
import numpyro
from numpyro import distributions as dist, handlers
from ringdown import model as rm, qnms
from scipy.linalg import cholesky, solve_triangular, toeplitz

from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/gw250114_multimode_v1.json"
CONFIG_FILES = {"kerr_220_221": "220+221_0_10M.ini", "agnostic_two": "agnostic_0_10M.ini"}


def load_multimode(kind, start=10):
    config = json.loads(CONFIG.read_text())
    if sha256(ROOT / "config/physics_bridge_protocol_v1.json") != config["protocol_sha256"]:
        raise ValueError("Frozen protocol changed")
    if kind not in config["models"] or start not in [config["primary_start_M"], *config["control_starts_M"]]:
        raise ValueError("Undeclared model or start time")
    manifest_path = ROOT / "data/index/gw250114_multimode_inputs_v1.json"
    manifest = json.loads(manifest_path.read_text())
    if manifest["config_sha256"] != sha256(CONFIG):
        raise ValueError("Frozen multimode comparison changed")
    row = next(row for row in manifest["products"] if row["start_M"] == start)
    path = ROOT / row["path"]
    if sha256(path) != row["sha256"]:
        raise ValueError("Input artifact integrity mismatch")
    reviewed = json.loads((ROOT / "data/index/gw250114_multimode_configs_v1.json").read_text())
    model_row = next(row for row in reviewed["products"] if row["path"].endswith("/"+CONFIG_FILES[kind]))
    if sha256(ROOT/model_row["path"]) != model_row["sha256"]:
        raise ValueError("Archived model configuration changed")
    settings = {key: ast.literal_eval(value) for key, value in model_row["configuration"]["model"].items()}
    settings["a_scale_max"] /= 1e-21
    if not settings["marginalized"]:
        raise ValueError("Only marginalized reference models reviewed")
    if kind == "agnostic_two":
        if (settings["modes"], settings["mode_ordering"]) != (2, "g"):
            raise ValueError("Unreviewed agnostic model")
    elif settings["modes"] != [(1,-2,2,2,0), (1,-2,2,2,1)]:
        raise ValueError("Unreviewed Kerr model")
    with np.load(path, allow_pickle=False) as file:
        arrays = {key: file[key].copy() for key in ("time", "epoch", "acf", "fp", "fc", "strain")}
    factors = np.stack([cholesky(toeplitz(a/1e-21**2), lower=True) for a in arrays["acf"]])
    return {"inputs": (arrays["time"], arrays["strain"]/1e-21, factors, arrays["fp"], arrays["fc"]),
        "settings": settings, "arrays": arrays, "kind": kind, "start_M": start,
        "provenance": {"input": row, "model_configuration": model_row,
                       "input_manifest_sha256": sha256(manifest_path)}}


def damping_transform(settings):
    return dist.transforms.ComposeTransform([dist.transforms.OrderedTransform(),
        dist.transforms.SigmoidTransform(),
        dist.transforms.AffineTransform(settings["g_min"], settings["g_max"]-settings["g_min"])])


def make_multimode(reference):
    settings = reference["settings"]
    modes = settings["modes"]
    agnostic = isinstance(modes, int)
    count = modes if agnostic else len(modes)
    if agnostic and (count != 2 or settings.get("mode_ordering") != "g"):
        raise ValueError("Only damping-ordered two-mode agnostic case reviewed")
    allowed = {"modes", "a_scale_max", "marginalized", "m_min", "m_max", "chi_min", "chi_max",
               "f_min", "f_max", "g_min", "g_max", "mode_ordering"}
    if set(settings)-allowed or not settings["marginalized"]:
        raise ValueError("Unsupported settings require explicit review")
    inputs = tuple(map(jnp.asarray, reference["inputs"]))
    times, strains, factors, fp, fc = reference["inputs"]
    white_y = jnp.asarray(np.stack([solve_triangular(l,y,lower=True) for l,y in zip(factors,strains)]))
    noise = -.5*jnp.sum(white_y**2)-sum(np.log(np.diag(l)).sum() for l in factors)
    original = rm.make_model(**settings)
    prior_model = rm.make_model(**settings, prior=True)
    if not agnostic:
        coefficients = jnp.asarray(np.array([qnms.KerrMode(mode).coefficients for mode in modes]))

    def physical(theta):
        if agnostic:
            return theta[:count], theta[count:2*count], theta[2*count:]
        frequency = rm.chi_factors(theta[1],coefficients[:,0])/(theta[0]*qnms.T_MSUN)
        damping = rm.chi_factors(theta[1],coefficients[:,1])/(theta[0]*qnms.T_MSUN)
        return frequency, damping, theta[2:]

    def parameters(theta):
        if agnostic:
            return {"f":theta[:count], "g_latent":damping_transform(settings).inv(theta[count:2*count]),
                    "a_scale":theta[2*count:]}
        return {"m":theta[0], "chi":theta[1], "a_scale":theta[2:]}

    def designs(theta):
        f,g,a = physical(theta)
        return rm.rd_design_matrix(inputs[0],f,g,inputs[3],inputs[4],a)

    def likelihood_fg(f,g,a):
        matrix = rm.rd_design_matrix(inputs[0],f,g,inputs[3],inputs[4],a)
        white = jnp.stack([jsp.linalg.solve_triangular(inputs[2][i],matrix[i],lower=True) for i in range(len(strains))])
        precision = jnp.eye(4*count)+jnp.einsum("ink,inl->kl",white,white)
        rhs = jnp.einsum("ink,in->k",white,white_y)
        chol = jsp.linalg.cholesky(precision,lower=True)
        return noise+.5*rhs@jsp.linalg.cho_solve((chol,True),rhs)-jnp.log(jnp.diag(chol)).sum()

    def whitened(theta):
        return likelihood_fg(*physical(theta))

    def library(theta):
        trace = handlers.trace(handlers.substitute(original,data=parameters(theta))).get_trace(*inputs)
        return sum(trace[f"logl_{i}"]["fn"].log_prob(trace[f"logl_{i}"]["value"]).sum() for i in range(len(strains)))

    def model():
        # Reuse original sample sites and ordered-prior Jacobian, not a new prior.
        with handlers.trace() as trace:
            prior_model(*inputs)
        numpyro.factor("logl",likelihood_fg(trace["f"]["value"], trace["g"]["value"], trace["a_scale"]["value"]))

    def original_model():
        return original(*inputs)

    return {"model":model, "original_model":original_model, "physical":physical, "parameters":parameters,
        "designs":designs, "likelihoods":{"whitened":whitened,"library":library}}


def fixed_points(kind, settings, config):
    rng = np.random.default_rng(config["fixed_point_seed"])
    count = config["fixed_point_count"]
    if kind == "agnostic_two":
        frequency = rng.uniform(settings["f_min"]+1,settings["f_max"]-1,(count,2))
        damping = np.sort(rng.uniform(10,settings["g_max"]-10,(count,2)),axis=1)
        points = np.column_stack((frequency,damping,rng.uniform(.01,10,(count,2))))
    else:
        points = np.column_stack((rng.uniform(40,100,count),rng.uniform(.2,.95,count),rng.uniform(.01,10,(count,2))))
    points[0] = config["initial_values"][kind][0]
    points[1] = config["initial_values"][kind][1]
    # Include a high-amplitude prior-region point and a vanishing second signal.
    points[2,-2:] = settings["a_scale_max"]*.9
    points[3,-1] = 0.
    return points
