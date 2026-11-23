#!/usr/bin/env python3
"""Controlled odd/even FFT-length diagnosis on the development reference only."""

from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
import multiprocessing
import os
from pathlib import Path
from unittest.mock import patch

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[key] = "1"
os.environ["MPLBACKEND"] = "Agg"

ROOT = Path(__file__).resolve().parents[1]


def reduce_case(job):
    import h5py
    import numpy as np
    import ringdown as rd
    from scipy.linalg import cholesky, toeplitz, solve_triangular
    from gw_ringdown_inputs import read_strain_window, sha256
    window, start, variant, product, out = job
    rate = 16384
    stop = start + 634 + (1/rate if variant.startswith("odd") else 0)
    time, raw, flags = read_strain_window(ROOT / product["path"], start, stop, rate)
    reference = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    with h5py.File(reference) as file:
        ifos = [s.decode() for s in file["constant_data/ifo"][:]]
        i = ifos.index(product["detector"])
        config = json.loads(file.attrs["config"])
        y = file["observed_data/strain"][i]
        acf = file["constant_data/acf"][i] / (1e-21)**2
        gps = file["constant_data/time"][i] + file["constant_data/epoch"][i]
    fit = rd.Fit(modes=[(1, -2, 2, 2, 0)])
    fit.add_data(raw, time=time, ifo=product["detector"])
    fit.set_target(**{k:float(config["target"][k]) for k in ("t0","ra","dec","psi","duration")})
    if variant == "odd_explicit_n":
        original = np.fft.irfft
        def inverse(a, *args, **kwargs):
            if args or "n" in kwargs or len(a) != len(raw)//2+1:
                raise ValueError("Unexpected inverse FFT call")
            return original(a, n=len(raw), **kwargs)
        # Isolated worker diagnostic; no installed source or archived data changes.
        with patch("numpy.fft.irfft", side_effect=inverse):
            fit.condition_data(ds=4, f_min=10)
    else:
        fit.condition_data(ds=4, f_min=10)
    local = fit.analysis_data[product["detector"]]
    np.testing.assert_array_equal(local.index.values, gps)
    delta = local.values-y
    factor = cholesky(toeplitz(acf), lower=True)
    white_delta = solve_triangular(factor, delta / 1e-21, lower=True)
    path = Path(out) / f"{window}_{variant}_{product['detector']}.npz"
    np.savez(path, sample_gps=gps, local_strain=local.values, delta_strain=delta, whitened_delta=white_delta)
    return {"window":window, "variant":variant, "detector":product["detector"], "pid":os.getpid(),
        "input_flags":flags, "native_samples":len(raw), "native_length_odd":bool(len(raw)%2),
        "implicit_inverse_fft_length":2*(len(raw)//2), "sample_gps_identical":True,
        "rms_delta_strain":float(np.sqrt(np.mean(delta**2))), "max_abs_delta_strain":float(abs(delta).max()),
        "whitened_delta_rms":float(np.sqrt(np.mean(white_delta**2))), "whitened_delta_norm":float(np.linalg.norm(white_delta)),
        "near_midpoint_expected_time_warp_s": .5/rate if variant == "odd_implicit_n" else 0.,
        "artifact":str(path.relative_to(ROOT)), "artifact_sha256":sha256(path)}


def main():
    from gw_ringdown_inputs import sha256
    os.sched_setaffinity(0, {12,13,14,15})
    manifest_path = ROOT / "data/index/gw250114_native_rate_manifest.json"
    products = json.loads(manifest_path.read_text())["products"]
    for product in products:
        if sha256(ROOT/product["path"]) != product["sha256"]:
            raise ValueError("Native hash changed")
    reference = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    if sha256(reference) != "e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8":
        raise ValueError("Reference hash changed")
    out = ROOT / "data/derived/gw250114-reference" / datetime.now(timezone.utc).strftime("fft_length_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True,exist_ok=False)
    jobs = [(name,start,variant,product,str(out)) for name,start in (("integer",1420877824.),("peak",1420878141.235932112-317))
            for variant in ("even_implicit_n","odd_implicit_n","odd_explicit_n") for product in products]
    report = {"status":"RUNNING", "hypothesis":"Implicit irfft reconstructs N-1 points for odd N, causing a half-native-sample warp near the segment midpoint",
        "jobs":jobs, "script_sha256":sha256(Path(__file__)), "manifest_sha256":sha256(manifest_path),
        "reference_sha256":sha256(reference), "results":[], "workers":4,
        "scope":"Controlled processing experiment, not a physical time-delay fit or new gravity"}
    path = out / "fft_length_audit.json"
    path.write_text(json.dumps(report,indent=2)+"\n")
    with ProcessPoolExecutor(max_workers=4, mp_context=multiprocessing.get_context("spawn")) as executor:
        for row in executor.map(reduce_case,jobs):
            report["results"].append(row)
            path.write_text(json.dumps(report,indent=2)+"\n")
            print(json.dumps({k:row[k] for k in ("window","variant","detector","whitened_delta_rms")}),flush=True)
    report["status"]="COMPLETED"
    report["limitations"]=["Matching an algorithmic artifact is not validating it for science",
        "Exact original private channel and dependency environment remain unverified",
        "Explicit-n diagnostic is not installed into ringdown or substituted into old data products"]
    path.write_text(json.dumps(report,indent=2)+"\n")
    print(str(path),flush=True)


if __name__ == "__main__":
    main()
