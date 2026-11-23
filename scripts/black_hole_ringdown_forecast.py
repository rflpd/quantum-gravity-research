#!/usr/bin/env python3
"""Parallel SYNTHETIC mode-level identifiability study; not a strain-data fit."""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[name] = "1"

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from datetime import datetime, timezone
import hashlib
import json
import multiprocessing
from pathlib import Path
import resource
import time

import numpy as np
from astropy.constants import G, M_sun, c
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
from scipy.stats import chi2
import scipy
import qnm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/black_hole_ringdown_forecast"
MODES = ((2, 2, 0), (3, 3, 0))
SOLAR_TIME = float((G * M_sun / c ** 3).to_value("s"))
TRUTH = (70., .7)
PRECISIONS = {"optimistic": np.array([.01, .02, .03, .06]),
              "loose": np.array([.05, .10, .15, .30])}
INTERPOLATOR = None


def physical_modes(mass_solar, spin, table):
    if not np.isfinite(mass_solar) or mass_solar <= 0 or not 0 <= spin <= .99:
        raise ValueError("Invalid detector-frame mass or spin")
    values = np.asarray(table(spin))
    frequency = values[::2] / (2 * np.pi * mass_solar * SOLAR_TIME)
    damping = -mass_solar * SOLAR_TIME / values[1::2]
    result = np.empty(4)
    result[::2], result[1::2] = frequency, damping
    if not np.all(np.isfinite(result)) or np.any(result <= 0):
        raise ValueError("Invalid QNM frequency or damping")
    return result


def make_table():
    spins = np.linspace(0, .99, 401)
    sequences = [qnm.modes_cache(s=-2, l=l, m=m, n=n) for l, m, n in MODES]
    values = []
    for spin in spins:
        row = []
        for sequence in sequences:
            omega = sequence(a=float(spin))[0]
            row.extend([float(omega.real), float(omega.imag)])
        values.append(row)
    values = np.array(values)
    table = PchipInterpolator(spins, values, extrapolate=False)
    errors = []
    for index in range(0, 400, 8):
        spin = float((spins[index] + spins[index + 1]) / 2)
        direct = np.array([part for sequence in sequences for part in
                           (sequence(a=spin)[0].real, sequence(a=spin)[0].imag)])
        errors.append(float(np.max(np.abs((table(spin) - direct) / direct))))
    if max(errors) > 1e-5:
        raise ValueError("Interpolation validation failed")
    return spins, values, {"midpoint_checks": len(errors), "max_relative_error": max(errors)}


def initialize(spins, values):
    global INTERPOLATOR
    INTERPOLATOR = PchipInterpolator(spins, values, extrapolate=False)


def fit_gr(log_observed, sigma, mode_count):
    n = mode_count * 2

    def residual(parameters):
        prediction = physical_modes(np.exp(parameters[0]), parameters[1], INTERPOLATOR)[:n]
        return (np.log(prediction) - log_observed[:n]) / sigma[:n]

    candidates = [least_squares(residual, [np.log(70), spin],
                    bounds=([np.log(20), 0], [np.log(200), .99]),
                    xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=150)
                  for spin in (.3, .8)]
    successful = [fit for fit in candidates if fit.success and np.all(np.isfinite(fit.fun))]
    if not successful:
        raise ValueError("Both optimizer starts failed")
    fit = min(successful, key=lambda fit: np.dot(fit.fun, fit.fun))
    return {"mass_solar_fit": float(np.exp(fit.x[0])), "spin_fit": float(fit.x[1]),
            "chi2": float(np.dot(fit.fun, fit.fun)), "at_bound": bool(np.any(fit.active_mask)),
            "failed_starts": len(candidates) - len(successful)}


def trial(job):
    precision, shift, modes, replicate = job
    # Separate fixed seed streams are reproducible, not blinded to the analyst.
    stream = np.random.SeedSequence([20260914, int(precision == "loose"), int(round(shift * 10000)), modes, replicate])
    rng = np.random.default_rng(stream)
    truth = physical_modes(*TRUTH, INTERPOLATOR)
    truth[0] *= 1 + shift
    sigma = PRECISIONS[precision]
    observed = np.log(truth) + rng.normal(size=4) * sigma
    result = fit_gr(observed, sigma, modes)
    return {"precision": precision, "injected_fractional_f220_shift": shift, "mode_count": modes,
            "replicate": replicate, "worker_pid": os.getpid(), **result}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--replicates", type=int, default=128)
    args = parser.parse_args()
    if not 1 <= args.workers <= min(32, os.cpu_count() or 1) or args.replicates < 1:
        parser.error("Workers must be 1..available CPUs (capped at 32); replicates positive")
    OUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    print("Building and validating Kerr mode table with qnm", flush=True)
    spins, values, validation = make_table()
    np.savez(OUT / "qnm_dimensionless_grid.npz", spin=spins, omega=values)
    initialize(spins, values)
    noiseless = []
    for shift in (0., .02, .05, .10):
        prediction = physical_modes(*TRUTH, INTERPOLATOR)
        prediction[0] *= 1 + shift
        for modes in (1, 2):
            noiseless.append({"injected_fractional_f220_shift": shift, "mode_count": modes,
                              **fit_gr(np.log(prediction), PRECISIONS["optimistic"], modes)})
    jobs = [(precision, shift, modes, replicate) for precision in PRECISIONS
            for shift in (0., .02, .05, .10) for modes in (1, 2) for replicate in range(args.replicates)]
    print(f"Starting {len(jobs)} synthetic recovery trials on {args.workers} processes, BLAS=1", flush=True)
    rows = []
    # Linux fork shares a read-only grid; workers never call the Numba-backed solver.
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context("fork"),
                             initializer=initialize, initargs=(spins, values)) as executor:
        for i, row in enumerate(executor.map(trial, jobs, chunksize=4), 1):
            rows.append(row)
            if i % 256 == 0:
                print(f"{i}/{len(jobs)} complete; distinct worker PIDs={len({r['worker_pid'] for r in rows})}", flush=True)
    with (OUT / "synthetic_recoveries.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summaries = []
    for precision in PRECISIONS:
        for shift in (0., .02, .05, .10):
            for modes in (1, 2):
                selected = [row for row in rows if (row["precision"], row["injected_fractional_f220_shift"], row["mode_count"]) == (precision, shift, modes)]
                # A single complex mode supplies two numbers for two fitted parameters.
                threshold = float(chi2.ppf(.95, 2)) if modes == 2 else None
                rejected = sum(row["chi2"] > threshold for row in selected) if threshold is not None else None
                rate = rejected / len(selected) if rejected is not None else None
                summaries.append({"precision": precision, "injected_fractional_f220_shift": shift, "mode_count": modes,
                    "trials": len(selected), "nominal_95_percent_chi2_threshold": threshold,
                    "rejection_rate": rate,
                    "monte_carlo_standard_error": float(np.sqrt(rate * (1 - rate) / len(selected))) if rate is not None else None,
                    "fits_at_parameter_bound": sum(row["at_bound"] for row in selected),
                    "failed_optimizer_starts": sum(row["failed_starts"] for row in selected),
                    "median_fitted_mass_solar": float(np.median([row["mass_solar_fit"] for row in selected])),
                    "median_fitted_spin": float(np.median([row["spin_fit"] for row in selected]))})
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    report = {"status": "SYNTHETIC FORECAST ONLY", "created_utc": datetime.now(timezone.utc).isoformat(),
        "truth_detector_mass_solar_spin": TRUTH, "observable_order": ["f220_Hz", "tau220_s", "f330_Hz", "tau330_s"],
        "truth_observables": physical_modes(*TRUTH, INTERPOLATOR).tolist(), "modes": MODES,
        "noise_log_standard_deviations": {k: v.tolist() for k, v in PRECISIONS.items()},
        "workers_requested": args.workers, "distinct_worker_pids": sorted({row["worker_pid"] for row in rows}),
        "trials": len(rows), "elapsed_seconds": time.monotonic() - started,
        "worker_cpu_seconds": usage.ru_utime + usage.ru_stime,
        "qnm_version": qnm.__version__, "numpy_version": np.__version__, "scipy_version": scipy.__version__,
        "solar_mass_time_seconds": SOLAR_TIME, "table_validation": validation,
        "noiseless_refits": noiseless, "summaries": summaries,
        "limitations": ["Not a fit to detector strain; no new black hole or GR violation found",
            "Assumed independently measured log-frequency/log-damping with arbitrary forecast errors, not event-derived likelihoods",
            "Assumes both 220 and 330 measurable; does not assert 330 detection in GW250114",
            "Ignores mode covariance, amplitude, start-time ambiguity, calibration, noise transients, selection and waveform errors",
            "Noiseless single-mode refits demonstrate a local degeneracy, not global equivalence of gravity theories",
            "Chi-square threshold is an approximate regular-model check, not a calibrated astrophysical discovery significance",
            "Phenomenological frequency shift is not yet derived from a consistent alternative field theory"],
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (OUT / "summary.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: report[k] for k in ("status", "trials", "elapsed_seconds", "worker_cpu_seconds", "truth_observables", "noiseless_refits")}, indent=2), flush=True)


if __name__ == "__main__":
    main()
