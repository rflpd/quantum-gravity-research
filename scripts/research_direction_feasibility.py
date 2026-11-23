#!/usr/bin/env python3
"""Small source reproductions and identifiability checks, not observations."""

from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import resource
import shutil
import time

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/discovery_research_direction_feasibility_v1.json"
OUT = ROOT / "data/derived/research-direction-v1"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def positive(value):
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Expected finite positive value")
    return value


def hybrid_diffusions(alpha, beta):
    a, b = Fraction(str(alpha)), Fraction(str(beta))
    if a <= 0 or a - 3*b <= 0:
        raise ValueError("Outside nonsingular positive domain")
    return (3*a-8*b)/(a*(a-3*b)), 1/a


def hybrid_inverse(scalar, tensor):
    s, t = Fraction(str(scalar)), Fraction(str(tensor))
    if t <= 0 or s/t <= Fraction(8, 3):
        raise ValueError("No finite parameters in the declared domain")
    y = s/t
    ratio = (y-3)/(3*y-8)
    return 1/t, ratio/t


def rn_scales(eta, chi_h, mu, coupling):
    eta, chi_h, mu, g = map(positive, (eta, chi_h, mu, coupling))
    if eta >= 1:
        raise ValueError("This check is nonextremal, 0<eta<1")
    q = chi_h*mu**2/g
    mass_ratio = g*math.sqrt(2*eta)/(math.sqrt(8*math.pi)*mu*chi_h)
    radius_planck = mu/mass_ratio
    return {"q": q, "m_over_Mplanck": mass_ratio,
            "rplus_over_lplanck": radius_planck,
            "eta_reconstructed": 4*math.pi*q*q/radius_planck**2,
            "chi_reconstructed": g*q/mu**2,
            "mu_inverse_squared_diagnostic": mu**-2,
            "loop_log_diagnostic_not_remainder_bound": g*g*math.log1p(chi_h)/(12*math.pi**2)}


def collapse_bounds(psd, settings, constants, mass_key="atomic_mass"):
    s = positive(psd)
    m, rho, b, rc, a = (positive(settings[k]) for k in
                       ("mass_kg", "density_kg_m3", "side_m", "r_c_m", "lattice_m"))
    hbar, G, m0 = (positive(constants[k]) for k in ("hbar", "G", mass_key))
    rate = s*m0*m0*m*m/(32*math.pi*hbar*hbar*rc*rc*rho*rho*b*b)
    cutoff = a*(2*hbar*G*rho/(3*math.sqrt(math.pi)*m*s))**(1/3)
    return {"csl_per_second": rate, "dp_cutoff_m": cutoff}


def spectra(background, collapse, excess):
    b, e, c = np.asarray(background, dtype=float), np.asarray(excess, dtype=float), float(collapse)
    if (b.ndim != 1 or e.ndim != 1 or not b.size or not e.size
            or not np.isfinite(b).all() or not np.isfinite(e).all()
            or not math.isfinite(c) or np.any(b < 0) or np.any(e < 0) or c < 0):
        raise ValueError("Expected nonnegative finite noise components")
    return b[:, None]+e[None, :]+c


def log_likelihood(periodograms, predicted, averages):
    p, s = np.asarray(periodograms, dtype=float), np.asarray(predicted, dtype=float)
    m = positive(averages)
    if (p.shape != s.shape or not p.size or not np.isfinite(p).all()
            or not np.isfinite(s).all() or np.any(p <= 0) or np.any(s <= 0)):
        raise ValueError("Invalid periodogram or prediction")
    return float(-m*np.sum(np.log(s)+p/s))


def calculate(config):
    a_rows = []
    for alpha, beta in config["A"]["alpha_beta"]:
        ds, dt = hybrid_diffusions(alpha, beta)
        recovered = hybrid_inverse(ds, dt)
        if recovered != (Fraction(alpha), Fraction(beta)):
            raise AssertionError("Exact inversion failed")
        a_rows.append({"alpha": alpha, "beta": beta, "Ds": str(ds), "Dt": str(dt),
                       "recovered": [str(x) for x in recovered]})
    b = config["B"]
    const = config["constants"]
    planck_kg = math.sqrt(float(const["hbar"])*float(const["c"])/float(const["G"]))
    b_rows = []
    for chi in b["chi_h"]:
        row = rn_scales(b["eta"], chi, b["mu"], b["g"])
        row.update({"chi_h": chi, "particle_mass_kg": row["m_over_Mplanck"]*planck_kg,
                    "particle_mass_GeV": row["m_over_Mplanck"]*planck_kg*float(const["c"])**2
                    /(1e9*float(const["joules_per_eV"]))})
        b_rows.append(row)
    c = config["C"]
    bounds = []
    for i, psd in enumerate(c["psd_m2_s4_per_Hz"]):
        row = collapse_bounds(psd, c, const)
        row.update({"input_psd": psd, "interpretation": "total_2016_PSD" if i == 0 else "quoted_2024_uncertainty_NOT_residual",
                    "proton_normalized_csl_per_second": collapse_bounds(psd, c, const, "proton_mass")["csl_per_second"]})
        row["relative_to_quoted_csl"] = abs(row["csl_per_second"]/float(c["published_csl_per_s"][i])-1)
        row["relative_to_quoted_dp"] = abs(row["dp_cutoff_m"]/float(c["published_dp_m"][i])-1)
        if max(row["relative_to_quoted_csl"], row["relative_to_quoted_dp"]) > config["checks"]["published_relative_tolerance"]:
            raise AssertionError("Published-number reproduction outside frozen rounding tolerance")
        bounds.append(row)
    background = np.asarray(c["synthetic_backgrounds"], dtype=float)
    excess = np.asarray(c["synthetic_excess"], dtype=float)
    observed = spectra(background, 0, excess)
    base_ll = log_likelihood(observed, observed, c["synthetic_averages"])
    shifts = []
    for raw in c["synthetic_shifts"]:
        delta = float(raw)
        predicted = spectra(background-delta, delta, excess)
        difference = log_likelihood(observed, predicted, c["synthetic_averages"])-base_ll
        if not np.array_equal(predicted, observed) or difference != 0:
            raise AssertionError("Exact nuisance equivalence failed")
        fixed = log_likelihood(observed, spectra(background, delta, excess), c["synthetic_averages"])-base_ll
        shifts.append({"C": delta, "background": (background-delta).tolist(),
                       "max_spectral_difference": float(np.max(np.abs(predicted-observed))),
                       "loglik_difference": difference, "fixed_background_loglik_difference": fixed})
    return {"A": {"classification": "KNOWN_PARAMETER_MAP", "cases": a_rows},
            "B": {"classification": "PHYSICAL_SCALE_DIAGNOSTIC_NOT_EFT_ERROR_BOUND", "cases": b_rows,
                  "electron_over_Mplanck": float(const["electron_mass"])/planck_kg},
            "C": {"classification": "REPRODUCTION_PLUS_CONDITIONAL_IDENTIFIABILITY_LIMIT",
                  "bounds": bounds, "synthetic_noise_units": "arbitrary; illustrative fm^2 s^-4/Hz, NOT measured",
                  "synthetic_periodograms": observed.tolist(), "nuisance_equivalent_cases": shifts,
                  "empirical_replacement_bound": None, "new_physics": False}}


def main():
    config = json.loads(CONFIG.read_text())
    if digest(ROOT/"docs/research_direction_plan_20260920.md") != config["plan_sha256"]:
        raise ValueError("Parent plan changed")
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise ValueError("Disk reserve breached")
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    start, cpu = time.monotonic(), time.process_time()
    science = calculate(config)
    elapsed, used = time.monotonic()-start, time.process_time()-cpu
    created = datetime.now(timezone.utc)
    report = {"created_utc": created.isoformat(), "config_sha256": digest(CONFIG),
              "script_sha256": digest(__file__), "science": science,
              "wall_seconds": elapsed, "cpu_seconds_calculation": used,
              "workers": 1, "native_thread_limit": 1,
              "actual_process_threads_after": len(list(Path("/proc/self/task").iterdir())),
              "numpy_version": np.__version__}
    payload = json.dumps(report, indent=2, allow_nan=False)+"\n"
    if len(payload.encode()) > config["resources"]["per_run_output_bytes_max"]:
        raise ValueError("Output cap exceeded")
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT/f"feasibility_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
    with path.open("x") as stream:
        stream.write(payload)
    print(json.dumps({"report": str(path), "sha256": digest(path),
                      "wall_seconds": elapsed, "cpu_seconds": used, "workers": 1}, indent=2))


if __name__ == "__main__":
    main()
