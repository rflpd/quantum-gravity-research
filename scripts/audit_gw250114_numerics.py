#!/usr/bin/env python3
"""Reproduce covariance rounding sensitivity and bound development-input changes."""

from datetime import datetime, timezone
import importlib.metadata
import json
import os
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    os.sched_setaffinity(0, {12})
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg")
    import h5py
    import jax
    import jax.numpy as jnp
    import numpy as np
    from scipy.linalg import cholesky, toeplitz
    from scipy.linalg.lapack import dpocon
    from scipy.signal import csd, welch
    from gaussian_ringdown_check import marginal_log_likelihood
    from gw_reference_likelihood import load_reference, make_likelihoods, REFERENCE
    from gw_ringdown_inputs import sha256

    started = time.monotonic()
    out = ROOT / "data/derived/gw250114-reference" / datetime.now(timezone.utc).strftime("numerics_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True, exist_ok=False)
    reference = load_reference()
    calculation = make_likelihoods(reference)
    profile_path = ROOT / "data/derived/gw250114-reference/profile_20260914T131430436144Z/profile.json"
    profile = json.loads(profile_path.read_text())
    theta = np.array([row["parameters_mass_spin_scaled_amplitude"] for row in profile["fixed_points"]])
    design = jax.jit(calculation["designs"])
    designs = [np.asarray(design(jnp.asarray(point))) for point in theta]
    with h5py.File(REFERENCE) as file:
        acfs = file["constant_data/acf"][:]
    report = {"status": "RUNNING", "scope": "Development numerical audit; not a precision-robust posterior or discovery test",
        "script_sha256": sha256(Path(__file__)), "reference_sha256": sha256(REFERENCE),
        "profile_sha256": sha256(profile_path), "parameters_mass_spin_scaled_amplitude": theta.tolist(),
        "versions": {k: importlib.metadata.version(k) for k in ("numpy", "scipy", "jax", "ringdown")},
        "covariance_variants": [], "input_variants": [], "spectral_diagnostics": [],
        "scale_squared": (1e-21)**2, "literal_scale_squared": 1e-42,
        "relative_scale_perturbation": 1e-42 / (1e-21)**2 - 1.}
    path = out / "numerics_audit.json"

    def save():
        report["wall_seconds"] = time.monotonic()-started
        path.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")

    save()
    for variant in ("scaled_acf_squared", "scaled_acf_literal", "unscaled_factor_then_scaled"):
        factors, detectors = [], []
        for ifo, acf in zip(("H1", "L1"), acfs):
            divisor = 1e-42 if variant == "scaled_acf_literal" else (1e-21)**2
            covariance = toeplitz(acf/divisor)
            factor = (cholesky(toeplitz(acf), lower=True) / 1e-21 if variant == "unscaled_factor_then_scaled"
                      else cholesky(covariance, lower=True))
            norm = np.linalg.norm(covariance, 1)
            reciprocal, info = dpocon(factor, norm, uplo="L")
            if info or reciprocal <= 0:
                raise ValueError("LAPACK condition estimate failed")
            detectors.append({"detector": ifo, "condition_1norm_estimate": float(1/reciprocal),
                "relative_factor_residual_1norm": float(np.linalg.norm(covariance-factor@factor.T, 1)/norm)})
            factors.append(factor)
        logl = np.array([marginal_log_likelihood(reference["inputs"][1], factors, m) for m in designs])
        if variant == "scaled_acf_squared":
            baseline = logl
        report["covariance_variants"].append({"variant": variant, "detectors": detectors, "log_likelihood": logl.tolist(),
            "max_ratio_difference_from_squared": float(np.max(np.abs((logl-logl[0])-(baseline-baseline[0]))))})
        print(json.dumps({"variant": variant, "max_ratio_difference": report["covariance_variants"][-1]["max_ratio_difference_from_squared"]}), flush=True)
        save()

    fft_path = ROOT / "data/derived/gw250114-reference/fft_length_20260914T155849650790Z/fft_length_audit.json"
    fft = json.loads(fft_path.read_text())
    if fft["status"] != "COMPLETED":
        raise ValueError("Incomplete FFT controls")
    report["fft_audit_sha256"] = sha256(fft_path)
    for variant in ("even_implicit_n", "odd_implicit_n", "odd_explicit_n"):
        strains = []
        for ifo in ("H1", "L1"):
            entry = next(r for r in fft["results"] if r["window"] == "integer" and r["variant"] == variant and r["detector"] == ifo)
            artifact = ROOT / entry["artifact"]
            if sha256(artifact) != entry["artifact_sha256"]:
                raise ValueError("FFT artifact changed")
            with np.load(artifact) as data:
                x = data["local_strain"].copy()
                y = x-data["delta_strain"]
            strains.append(x/1e-21)
            if variant == "even_implicit_n":
                frequency, cross = csd(x, y, fs=4096, nperseg=512)
                _, power = welch(x, fs=4096, nperseg=512)
                transfer = cross/power
                selected = (frequency >= 200) & (frequency <= 1800)
                delay = np.angle(transfer[selected])/(2*np.pi*frequency[selected])
                np.savez(out/f"cross_spectrum_{ifo}.npz", frequency=frequency, transfer=transfer)
                report["spectral_diagnostics"].append({"detector": ifo,
                    "delay_us_q05_median_q95": (np.quantile(delay, [.05,.5,.95])*1e6).tolist(),
                    "range_hz": [200,1800], "welch_nperseg": 512, "expected_midpoint_fft_warp_us": .5/16384*1e6,
                    "limitation": "Short nonstationary segment; descriptive phase statistic, not a fitted physical delay"})
        logl = np.array([marginal_log_likelihood(strains, reference["inputs"][2], m) for m in designs])
        report["input_variants"].append({"variant": variant, "log_likelihood": logl.tolist(),
            "max_ratio_difference_from_released": float(np.max(np.abs((logl-logl[0])-(baseline-baseline[0]))))})
        print(json.dumps({"input_variant": variant, "max_ratio_difference": report["input_variants"][-1]["max_ratio_difference_from_released"]}), flush=True)
        save()
    report["status"] = "COMPLETED"
    report["limitations"] = ["37 development points do not bound the full posterior or all processing uncertainty",
        "Condition numbers are estimates; backward-stable factorization does not imply small forward errors",
        "No covariance regularization or installed algorithm changes were made",
        "Reproducing odd-length behavior does not establish exact private input provenance"]
    report["artifact_sha256"] = {p.name: sha256(p) for p in out.glob("*.npz")}
    save()
    print(str(path), flush=True)


if __name__ == "__main__":
    main()
