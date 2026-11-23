#!/usr/bin/env python3
"""Parallel development-only conditioning audit; preserve all tested windows."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
import multiprocessing
import os
from pathlib import Path
import time

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[key] = "1"
os.environ["MPLBACKEND"] = "Agg"

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
PEAK = 1420878141.235932112


def worker(job):
    import h5py
    import numpy as np
    import ringdown as rd
    from scipy.linalg import cholesky, solve_triangular, toeplitz
    from gw_ringdown_inputs import read_strain_window
    name, start, stop, item, output = job
    begun = time.monotonic()
    with h5py.File(REFERENCE) as file:
        settings = json.loads(file.attrs["config"])
        ifos = [x.decode() for x in file["constant_data/ifo"][:]]
        i = ifos.index(item["detector"])
        strain = file["observed_data/strain"][i]
        acf = file["constant_data/acf"][i]
        gps = file["constant_data/time"][i] + file["constant_data/epoch"][i]
    t, raw, flags = read_strain_window(ROOT / item["path"], start, stop, 16384)
    fit = rd.Fit(modes=[(1, -2, 2, 2, 0)])
    fit.add_data(raw, time=t, ifo=item["detector"])
    fit.set_target(**{k: float(settings["target"][k]) for k in ("t0", "ra", "dec", "psi", "duration")})
    fit.condition_data(ds=4, f_min=10)
    local = fit.analysis_data[item["detector"]]
    if not np.array_equal(local.index.values, gps):
        raise ValueError("Sample alignment mismatch")
    delta = local.values - strain
    factor = cholesky(toeplitz(acf / 1e-42), lower=True)
    white_delta = solve_triangular(factor, delta / 1e-21, lower=True)
    white_reference = solve_triangular(factor, strain / 1e-21, lower=True)
    path = Path(output) / f"{name}_{item['detector']}.npz"
    np.savez(path, sample_gps=gps, local_strain=local.values, delta_strain=delta, whitened_delta=white_delta)
    return {"window": name, "detector": item["detector"], "requested_start_stop_gps": [start, stop],
        "input_flags": flags, "samples": len(local), "sample_gps_identical": True,
        "max_abs_delta_strain": float(np.max(np.abs(delta))), "rms_delta_strain": float(np.sqrt(np.mean(delta**2))),
        "whitened_delta_rms": float(np.sqrt(np.mean(white_delta**2))),
        "whitened_delta_norm": float(np.linalg.norm(white_delta)),
        "whitened_reference_rms": float(np.sqrt(np.mean(white_reference**2))),
        "cpu_affinity": sorted(os.sched_getaffinity(0)), "pid": os.getpid(),
        "wall_seconds": time.monotonic() - begun, "artifact": str(path.relative_to(ROOT))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cpus", default="8,9,10,11")
    args = parser.parse_args()
    cpus = {int(c) for c in args.cpus.split(",")}
    if not cpus or not cpus <= os.sched_getaffinity(0) or not 1 <= args.workers <= len(cpus) <= 32:
        parser.error("Invalid bounded pool")
    os.sched_setaffinity(0, cpus)
    from gw_ringdown_inputs import sha256
    if sha256(REFERENCE) != "e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8":
        raise ValueError("Reference integrity mismatch")
    manifest_path = ROOT / "data/index/gw250114_native_rate_manifest.json"
    manifest = json.loads(manifest_path.read_text())
    for item in manifest["products"]:
        if sha256(ROOT / item["path"]) != item["sha256"]:
            raise ValueError("Native data integrity mismatch")
    out = ROOT / "data/derived/gw250114-reference" / datetime.now(timezone.utc).strftime("windows_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True, exist_ok=False)
    windows = [("peak_634s", PEAK - 317, PEAK + 317),
               ("integer_634s", 1420877824., 1420878458.),
               ("peak_512s", PEAK - 256, PEAK + 256),
               ("integer_512s", 1420877885., 1420878397.)]
    jobs = [(name, start, stop, item, str(out)) for name, start, stop in windows for item in manifest["products"]]
    report = {"status": "RUNNING", "jobs": jobs, "results": [], "workers": args.workers,
        "manifest_sha256": sha256(manifest_path), "reference_sha256": sha256(REFERENCE),
        "script_sha256": sha256(Path(__file__)), "helper_sha256": sha256(ROOT / "scripts/gw_ringdown_inputs.py"),
        "protocol_sha256": sha256(ROOT / "config/physics_bridge_protocol_v1.json"),
        "interpretation": "Window comparison only; known development event, not hypothesis selection on holdouts"}
    path = out / "window_audit.json"
    path.write_text(json.dumps(report, indent=2) + "\n")
    with ProcessPoolExecutor(max_workers=args.workers, mp_context=multiprocessing.get_context("spawn")) as executor:
        for row in executor.map(worker, jobs):
            row["artifact_sha256"] = sha256(ROOT / row["artifact"])
            report["results"].append(row)
            path.write_text(json.dumps(report, indent=2) + "\n")
            print(json.dumps({k: row[k] for k in ("window", "detector", "whitened_delta_rms", "wall_seconds", "pid")}), flush=True)
    report["status"] = "COMPLETED"
    report["distinct_worker_pids"] = sorted({r["pid"] for r in report["results"]})
    report["limitations"] = ["Window variants are diagnostic, not proof of exact reference conditioning",
        "Whitened mismatch norm is not astrophysical significance", "All processing variants retained",
        "Calibration and dependency-version differences still require separate checks"]
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(str(path), flush=True)


if __name__ == "__main__":
    main()
