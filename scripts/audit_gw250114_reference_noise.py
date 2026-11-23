#!/usr/bin/env python3
"""Check released noise covariance and independently reproduce conditioned samples."""

import json
import os
from pathlib import Path

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ["MPLBACKEND"] = "Agg"
import h5py
import numpy as np
import ringdown as rd
from scipy.linalg import cholesky, toeplitz, solve_triangular

from gw_ringdown_inputs import read_strain_window, sha256

ROOT = Path(__file__).resolve().parents[1]


def main():
    path = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    manifest = json.loads((ROOT / "data/index/gw250114_reference_subset_manifest.json").read_text())
    product = next(item for item in manifest["products"] if item["path"] == str(path.relative_to(ROOT)))
    if sha256(path) != product["sha256"]:
        raise ValueError("Published result integrity mismatch")
    with h5py.File(path) as source:
        settings = json.loads(source.attrs["config"])
        version = source.attrs["ringdown_version"]
        ifos = [value.decode() for value in source["constant_data/ifo"][:]]
        acfs = source["constant_data/acf"][:]
        epochs = source["constant_data/epoch"][:]
        times = source["constant_data/time"][:]
        strains = source["observed_data/strain"][:]
        scale = source["constant_data/scale"][:]
    np.testing.assert_array_equal(scale, [1.])
    if acfs.shape != strains.shape or times.shape != strains.shape or not np.isfinite(acfs).all():
        raise ValueError("Invalid reference dimensions or covariance values")
    fit = rd.Fit(modes=[(1, -2, 2, 2, 0)])
    native = json.loads((ROOT / "data/index/gw250114_native_rate_manifest.json").read_text())
    peak = 1420878141.235932112
    for item in native["products"]:
        data_path = ROOT / item["path"]
        if sha256(data_path) != item["sha256"]:
            raise ValueError("Native strain integrity mismatch")
        time, strain, _ = read_strain_window(data_path, peak - 317, peak + 317, 16384)
        fit.add_data(strain, time=time, ifo=item["detector"])
    target = settings["target"]
    fit.set_target(**{key: float(target[key]) for key in ("t0", "ra", "dec", "psi", "duration")})
    fit.condition_data(ds=4, f_min=10)
    output = []
    for i, ifo in enumerate(ifos):
        local = fit.analysis_data[ifo]
        if len(local) != len(strains[i]):
            raise ValueError("Analysis lengths differ")
        absolute_times = times[i] + epochs[i]
        difference = local.values - strains[i]
        covariance = toeplitz(acfs[i])
        factor = cholesky(covariance, lower=True)
        whitened = solve_triangular(factor, strains[i], lower=True)
        output.append({"detector": ifo, "samples": len(local),
            "sample_gps_identical": bool(np.array_equal(absolute_times, local.index.values)),
            "max_sample_time_difference_seconds": float(np.max(np.abs(absolute_times - local.index.values))),
            "max_conditioned_strain_difference": float(np.max(np.abs(difference))),
            "rms_conditioned_strain_difference": float(np.sqrt(np.mean(difference**2))),
            "reference_strain_rms": float(np.sqrt(np.mean(strains[i]**2))),
            "covariance_cholesky_passed": True,
            "reference_whitened_data_mean_square": float(np.mean(whitened**2)),
            "interpretation": "Whitened mean square includes the known signal; not a null p-value"})
    report = {"published_result_sha256": product["sha256"], "published_ringdown_version": version,
              "local_ringdown_version": rd.__version__, "reference_settings": settings, "detector_checks": output,
              "noise_source": "Actual high_f_cal autocovariance is embedded in the released result; do not substitute bilby_prod PSD",
              "limitations": ["Input/noise audit only; no new inference from this reference configuration",
                              "10M companion analysis differs from 10.5M discovery reference and has different amplitude prior",
                              "Conditioned sample differences must be understood, not silently zeroed or replaced"],
              "script_sha256": sha256(Path(__file__))}
    (ROOT / "data/index/gw250114_reference_noise_audit.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
