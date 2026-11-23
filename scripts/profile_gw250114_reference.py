#!/usr/bin/env python3
"""Bounded fixed-point likelihood/gradient audit, not a posterior or GR test."""

import argparse
import ast
from datetime import datetime, timezone
import importlib.metadata
import json
import os
from pathlib import Path
import resource
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cpus", default="0,1,2,3")
    parser.add_argument("--extra-points", type=int, default=0)
    args = parser.parse_args()
    cpus = {int(c) for c in args.cpus.split(",")}
    if not cpus or len(cpus) > 32 or not cpus <= os.sched_getaffinity(0):
        parser.error("Invalid CPU allocation")
    os.sched_setaffinity(0, cpus)
    if not 0 <= args.extra_points <= 32:
        parser.error("At most 32 additional development points")
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg",
        XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
    start = time.monotonic()
    out = ROOT / "data/derived/gw250114-reference" / datetime.now(timezone.utc).strftime("profile_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True, exist_ok=False)
    report = {"status": "RUNNING", "cpu_affinity": sorted(cpus), "pid": os.getpid(), "timings": {},
              "script": str(Path(__file__).relative_to(ROOT)), "interpretation": "Fixed-point software verification, not raw-data replication"}

    def save():
        (out / "profile.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")

    def stage(name, seconds):
        report["timings"][name] = seconds
        save()
        print(f"{name}: {seconds:.4f} s", flush=True)

    save()
    import h5py
    import jax
    import jax.numpy as jnp
    import jax.scipy as jsp
    import numpy as np
    from numpyro import handlers
    import ringdown as rd
    from ringdown import model as rm
    from scipy.linalg import cholesky, toeplitz, solve_triangular
    from gaussian_ringdown_check import marginal_log_likelihood
    from gw_ringdown_inputs import sha256
    stage("imports", time.monotonic() - start)
    report["versions"] = {name: importlib.metadata.version(name) for name in
                           ("ringdown", "numpy", "scipy", "jax", "jaxlib", "numpyro", "qnm")}
    report["jax_x64"] = bool(jax.config.x64_enabled)
    reference = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    report["reference_sha256"] = sha256(reference)
    if report["reference_sha256"] != "e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8":
        raise ValueError("Reference integrity mismatch")
    report["protocol_sha256"] = sha256(ROOT / "config/physics_bridge_protocol_v1.json")
    report["source_sha256"] = {str(p.relative_to(ROOT)): sha256(p) for p in
        (Path(__file__), ROOT / "scripts/gaussian_ringdown_check.py", Path(rm.__file__))}
    source_dir = ROOT / "data/raw/physics-bridge-references/ringdown-source-dee4418"
    source_manifest = json.loads((source_dir / "source_manifest.json").read_text())
    for product in source_manifest["products"]:
        if sha256(ROOT / product["path"]) != product["sha256"]:
            raise ValueError("Pinned source integrity mismatch")
    report["reference_commit"] = source_manifest["commit"]
    report["source_comparison"] = {}
    for file, function in (("model.py", "make_model"), ("data.py", "condition"), ("fit.py", "condition_data"), ("qnms.py", "coefficients")):
        nodes = []
        for path in (source_dir / "ringdown" / file, Path(rd.__file__).parent / file):
            nodes.append(next(n for n in ast.walk(ast.parse(path.read_text())) if isinstance(n, ast.FunctionDef) and n.name == function))
        report["source_comparison"][f"{file}:{function}"] = ast.dump(nodes[0]) == ast.dump(nodes[1])
    t = time.monotonic()
    with h5py.File(reference) as file:
        settings = json.loads(file.attrs["config"])
        strain_scale = 1e-21
        ts, y = file["constant_data/time"][:], file["observed_data/strain"][:] / strain_scale
        acf = file["constant_data/acf"][:] / strain_scale**2
        fp, fc = file["constant_data/fp"][:], file["constant_data/fc"][:]
    report["reference_settings"] = settings
    report["strain_scale"] = strain_scale
    report["samples_per_detector"] = y.shape[1]
    stage("load_reference", time.monotonic() - t)
    t = time.monotonic()
    factors = np.array([cholesky(toeplitz(a), lower=True) for a in acf])
    white_y = np.array([solve_triangular(l, s, lower=True) for l, s in zip(factors, y)])
    noise = -.5 * np.sum(white_y**2) - sum(np.log(np.diag(l)).sum() for l in factors)
    stage("covariance_factorization_and_data_whitening", time.monotonic() - t)
    inputs = tuple(map(jnp.asarray, (ts, y, factors, fp, fc)))
    t = time.monotonic()
    model_settings = {key: ast.literal_eval(value) for key, value in settings["model"].items()}
    model_settings["a_scale_max"] /= strain_scale
    model = rm.make_model(**model_settings)
    coefficients = jnp.asarray(rd.qnms.KerrMode((1, -2, 2, 2, 0)).coefficients)
    stage("model_and_qnm_preparation", time.monotonic() - t)

    def library_logl(theta):
        trace = handlers.trace(handlers.substitute(model, data={"m": theta[0], "chi": theta[1], "a_scale": theta[2:3]})).get_trace(*inputs)
        return sum(trace[f"logl_{i}"]["fn"].log_prob(trace[f"logl_{i}"]["value"]).sum() for i in range(len(y)))

    def designs(theta):
        frequency = rm.chi_factors(theta[1], coefficients[0:1]) / (theta[0] * rd.qnms.T_MSUN)
        damping = rm.chi_factors(theta[1], coefficients[1:2]) / (theta[0] * rd.qnms.T_MSUN)
        return rm.rd_design_matrix(inputs[0], frequency, damping, inputs[3], inputs[4], theta[2:3])

    def whitened_logl(theta):
        matrix = designs(theta)
        white = jnp.stack([jsp.linalg.solve_triangular(inputs[2][i], matrix[i], lower=True) for i in range(len(y))])
        precision = jnp.eye(matrix.shape[2]) + jnp.einsum("ink,inl->kl", white, white)
        rhs = jnp.einsum("ink,in->k", white, jnp.asarray(white_y))
        chol = jsp.linalg.cholesky(precision, lower=True)
        return noise + .5 * rhs @ jsp.linalg.cho_solve((chol, True), rhs) - jnp.log(jnp.diag(chol)).sum()

    points = np.array([[73., .75, 10.], [60., .5, 2.], [90., .9, 50.], [70., .7, .01], [30., .1, 90.]])
    if args.extra_points:
        rng = np.random.default_rng(2026091403)
        extra = np.column_stack((rng.uniform(19., 118., args.extra_points),
            rng.uniform(.001, .989, args.extra_points), np.exp(rng.uniform(np.log(.001), np.log(99.), args.extra_points))))
        points = np.vstack((points, extra))
    report["parameter_points"] = points.tolist()
    compiled = {}
    for name, function in (("library", library_logl), ("whitened", whitened_logl)):
        t = time.monotonic()
        value = jax.jit(function).lower(points[0]).compile()
        gradient = jax.jit(jax.value_and_grad(function)).lower(points[0]).compile()
        stage(name + "_compile_value_and_gradient", time.monotonic() - t)
        value(points[0]).block_until_ready()
        jax.block_until_ready(gradient(points[0]))
        elapsed = []
        for point in points:
            t = time.monotonic()
            jax.block_until_ready(gradient(point))
            elapsed.append(time.monotonic() - t)
        report["timings"][name + "_gradient_seconds_per_evaluation"] = elapsed
        compiled[name] = (value, gradient)
        save()
    rows = []
    for point in points:
        library_value, library_gradient = compiled["library"][1](point)
        fast_value, fast_gradient = compiled["whitened"][1](point)
        matrix = np.asarray(designs(point))
        independent = marginal_log_likelihood(y, factors, matrix)
        rows.append({"parameters_mass_spin_scaled_amplitude": point.tolist(), "library_logl": float(library_value),
            "independent_scipy_logl": independent, "whitened_jax_logl": float(fast_value),
            "library_gradient": np.asarray(library_gradient).tolist(), "whitened_gradient": np.asarray(fast_gradient).tolist()})
    report["fixed_points"] = rows
    report["max_abs_logl_difference"] = max(abs(r["library_logl"] - r["independent_scipy_logl"]) for r in rows)
    report["max_abs_gradient_difference"] = max(float(np.max(np.abs(np.asarray(r["library_gradient"]) - r["whitened_gradient"]))) for r in rows)
    report["max_abs_logl_ratio_difference"] = max(abs((r["library_logl"] - rows[0]["library_logl"]) -
        (r["independent_scipy_logl"] - rows[0]["independent_scipy_logl"])) for r in rows)
    report["max_abs_whitened_logl_ratio_difference"] = max(abs((r["library_logl"] - rows[0]["library_logl"]) -
        (r["whitened_jax_logl"] - rows[0]["whitened_jax_logl"])) for r in rows)
    # Numerical gates apply to this software comparison, not discovery significance.
    report["fixed_point_gate_passed"] = bool(report["max_abs_logl_ratio_difference"] < 1e-7 and
        report["max_abs_whitened_logl_ratio_difference"] < 1e-7 and report["max_abs_gradient_difference"] < 1e-6)
    report["status"] = "COMPLETED" if report["fixed_point_gate_passed"] else "FAILED_NUMERICAL_GATE"
    report["wall_seconds"] = time.monotonic() - start
    report["cpu_seconds"] = time.process_time()
    report["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    report["limitations"] = ["Published processed data reused, not independent raw recovery", "No posterior sampling or GR test",
        "Original runtime dependency versions not reconstructed", "Shared established QNM/design implementation; independent Gaussian algebra only",
        "Finite parameter-point checks are development checks, not complete parameter-space validation", "Optimization is experimental, not installed into ringdown"]
    save()
    print(json.dumps({"output": str(out), "gate": report["fixed_point_gate_passed"], "timings": report["timings"],
        "logl_ratio_error": report["max_abs_logl_ratio_difference"], "gradient_error": report["max_abs_gradient_difference"]}, indent=2), flush=True)
    if not report["fixed_point_gate_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
