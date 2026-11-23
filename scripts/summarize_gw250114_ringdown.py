#!/usr/bin/env python3
"""Compare independent sampler seeds and published reference; no discovery score."""

import argparse
import io
import json
import os
from pathlib import Path

os.environ["MPLBACKEND"] = "Agg"
import arviz as az
import h5py
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import solve_triangular

from gw_ringdown_inputs import archive_member, sha256

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("runs", nargs=2)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    paths = [ROOT / item for item in args.runs]
    summaries = [json.loads((path / "summary.json").read_text()) for path in paths]
    if any(item["smoke"] for item in summaries) or len({item["seed"] for item in summaries}) != 2:
        raise ValueError("Require two independent non-smoke seeds")
    if len({item["config_sha256"] for item in summaries}) != 1 or summaries[0]["inputs"] != summaries[1]["inputs"]:
        raise ValueError("Seeds must use identical configuration and observations")
    for path, item in zip(paths, summaries):
        if sha256(path / "posterior.nc") != item["posterior_sha256"]:
            raise ValueError("Posterior integrity mismatch")
    results = [az.from_netcdf(path / "posterior.nc") for path in paths]
    checks = json.loads((ROOT / "config/physics_bridge_protocol_v1.json").read_text())["baseline_checks"]
    diagnostics = [item["sampling_diagnostics"] for item in summaries]
    sampling_passed = all(d["rhat_max"] <= checks["sampling_rhat_max"] and
        d["bulk_ess_min"] >= checks["sampling_bulk_ess_min"] and d["tail_ess_min"] >= checks["sampling_tail_ess_min"] and
        d["divergences"] <= checks["sampling_divergences_max"] for d in diagnostics)
    pooled = {key: np.concatenate([result.posterior[key].values.ravel() for result in results]) for key in ("m", "chi", "f", "g")}
    pooled["tau_ms"] = 1000 / pooled["g"]
    config = summaries[0]["config"]
    archive = ROOT / "data/raw/physics-bridge-references/GW250114_data_release.tar.gz"
    if sha256(archive) != config["reference_bundle_sha256"]:
        raise ValueError("Reference integrity mismatch")
    payload = archive_member(archive, config["reference_posterior_member"])
    with h5py.File(io.BytesIO(payload), "r") as reference:
        published = {key: reference[name][:] for key, name in (("m", "M_f"), ("chi", "chi_f"))}
    output = ROOT / args.output
    output.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    for axis, key, title in zip(axes[0], ("m", "chi"), ("Detector-frame remnant mass [solar masses]", "Dimensionless remnant spin")):
        axis.hist(pooled[key], bins=45, density=True, histtype="step", color="#137a71", linewidth=1.6, label="Local development fit, two seeds")
        axis.hist(published[key], bins=45, density=True, histtype="step", color="#a53951", linewidth=1.3, label="Published 220 reference")
        axis.set(xlabel=title, ylabel="Posterior density")
        axis.legend(fontsize=8)
    for axis, ifo in zip(axes[1], ("H1", "L1")):
        result = results[0]
        clock = result.constant_data.time.sel(ifo=ifo).values * 1000
        observed = result.observed_data.strain.sel(ifo=ifo).values
        templates = result.posterior.h_det.sel(ifo=ifo).values.reshape(-1, len(clock))
        factor = result.constant_data.cholesky_factor.sel(ifo=ifo).values
        observed = solve_triangular(factor, observed, lower=True)
        templates = solve_triangular(factor, templates.T, lower=True).T
        low, middle, high = np.quantile(templates, [.05, .5, .95], axis=0)
        axis.plot(clock, observed, color="#666666", lw=.7, label="Covariance-whitened data")
        axis.fill_between(clock, low, high, color="#137a71", alpha=.25)
        axis.plot(clock, middle, color="#137a71", lw=1.5, label="Identically whitened Kerr fit, 90% interval")
        axis.set(xlabel="Time since selected ringdown start [ms]", ylabel=f"{ifo} whitened strain", xlim=(0, 35))
        axis.legend(fontsize=8)
    fig.suptitle("GW250114 development fit | Known event, not a new detection or a GR test", fontsize=12)
    fig.savefig(output / "ringdown_comparison.png", dpi=160)
    plt.close(fig)
    report = {"runs": [str(path.relative_to(ROOT)) for path in paths], "config_sha256": summaries[0]["config_sha256"],
        "summaries_sha256": {str(path.relative_to(ROOT)): sha256(path / "summary.json") for path in paths},
        "sampling_gate_passed": sampling_passed, "published_reproduction_gate_passed": False,
        "diagnostics_per_seed": diagnostics, "pooled_quantiles_05_50_95": {key: np.quantile(value, [.05, .5, .95]).tolist() for key, value in pooled.items()},
        "published_reference_quantiles_05_50_95": {key: np.quantile(value, [.05, .5, .95]).tolist() for key, value in published.items()},
        "published_reference_member": config["reference_posterior_member"],
        "combined_chain_diagnostics": az.summary(az.concat(results, dim="chain"), var_names=["m", "chi", "f", "g"], round_to="none").to_dict(),
        "remaining_differences": config["differences_from_published"], "remaining_systematics": config["remaining_systematics"],
        "interpretation": "Posterior overlap is a development sanity check, not independent evidence or completion of reproduction.",
        "figure_sha256": sha256(output / "ringdown_comparison.png"), "script_sha256": sha256(Path(__file__))}
    (output / "comparison.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
