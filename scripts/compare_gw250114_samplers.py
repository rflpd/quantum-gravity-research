#!/usr/bin/env python3
"""Inventory every run and compare matching marginalized posterior parameters."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ["MPLBACKEND"] = "Agg"
    os.sched_setaffinity(0, {12})
    import arviz as az
    import h5py
    import numpy as np
    from gw_ringdown_inputs import sha256
    base = ROOT / "data/derived/gw250114-reference"
    out = base / datetime.now(timezone.utc).strftime("sampler_comparison_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True, exist_ok=False)
    config = json.loads((ROOT / "config/gw250114_reference_sampler_audit_v1.json").read_text())
    names = ("m", "chi", "a_scale", "f", "g")
    inventory, completed = [], []
    for path in sorted(base.glob("sampler_*/summary.json")):
        summary = json.loads(path.read_text())
        if summary["status"] == "RUNNING":
            raise ValueError(f"Active or unclosed run: {path}")
        row = {key: summary.get(key) for key in ("status", "stage", "phase", "variant", "seed", "chains",
            "saved_draws_per_chain", "timings", "wall_seconds", "cpu_seconds", "peak_rss_kib",
            "preflight", "diagnostics", "single_run_sampling_gate_passed", "error")}
        row.update(path=str(path.relative_to(ROOT)), sha256=sha256(path))
        if summary["status"] == "COMPLETED":
            if summary["reference_sha256"] != config["reference_sha256"] or summary["protocol_sha256"] != config["protocol_sha256"]:
                raise ValueError("Input/protocol mismatch")
            for name, digest in summary["sample_artifact_sha256"].items():
                if sha256(path.parent/name) != digest:
                    raise ValueError("Sampler artifact changed")
            with np.load(path.parent/"samples.npz") as data:
                posterior = {k: data[k].reshape(summary["chains"], -1) for k in names}
            diagnostics = az.summary(az.from_dict(posterior=posterior), round_to="none")
            row["parameters"] = diagnostics.to_dict(orient="index")
            row["quantiles_05_50_95"] = {k: np.quantile(v, [.05,.5,.95]).tolist() for k,v in posterior.items()}
            row["min_bulk_ess_per_cpu_hour"] = float(diagnostics.ess_bulk.min()) / (summary["cpu_seconds"]/3600)
            row["min_bulk_ess_per_wall_hour"] = float(diagnostics.ess_bulk.min()) / (summary["wall_seconds"]/3600)
            row["sampling_seconds_per_draw_per_chain"] = summary["timings"]["sampling"]/summary["saved_draws_per_chain"]
            completed.append(row)
        inventory.append(row)
    reference_path = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    if sha256(reference_path) != config["reference_sha256"]:
        raise ValueError("Reference hash changed")
    with h5py.File(reference_path) as file:
        posterior = {k:file[f"posterior/{k}"][:].reshape(4,-1)/(1e-21 if k == "a_scale" else 1.) for k in names}
    published = {"path":str(reference_path.relative_to(ROOT)), "sha256":sha256(reference_path),
        "parameters":az.summary(az.from_dict(posterior=posterior), round_to="none").to_dict(orient="index"),
        "quantiles_05_50_95":{k:np.quantile(v,[.05,.5,.95]).tolist() for k,v in posterior.items()}}
    pairs = [(a,b) for i,a in enumerate(completed) for b in completed[i+1:]
             if a["phase"] == b["phase"] and (a["seed"] == b["seed"] or a["variant"] == b["variant"])]
    pairs += [(row,published) for row in completed if row["phase"] == "validation"]
    comparisons = []
    for a,b in pairs:
        differences = {}
        for k in names:
            x,y = a["parameters"][k],b["parameters"][k]
            mcse = np.hypot(x["mcse_mean"],y["mcse_mean"])
            difference = abs(x["mean"]-y["mean"])
            differences[k] = {"absolute_mean_difference":difference, "combined_mcse":float(mcse),
                "difference_over_mcse":float(difference/mcse), "development_mean_check_passed":bool(difference <= config["comparison_mcse_multiplier"]*mcse)}
        comparisons.append({"a":a["path"], "b":b["path"], "parameters":differences,
                            "all_mean_checks_passed":all(d["development_mean_check_passed"] for d in differences.values())})
    valid = [r for r in completed if r["phase"] == "validation" and r["variant"] == "whitened"]
    report = {"status":"COMPLETED", "script_sha256":sha256(Path(__file__)), "inventory":inventory,
        "published_reference":published, "comparisons":comparisons,
        "two_seed_whitened_sampling_gate_passed":all(any(r["seed"] == seed and r["single_run_sampling_gate_passed"] for r in valid) for seed in config["seeds"]),
        "all_declared_mean_comparisons_passed":bool(comparisons) and all(c["all_mean_checks_passed"] for c in comparisons),
        "limitations":["Mean comparisons are development diagnostics, not full-distribution equivalence or discovery tests",
                       "Same seed across implementations can correlate Monte Carlo errors; combined MCSE is descriptive",
                       "Published posterior uses the same processed event, not independent astrophysical evidence",
                       "Pilot ESS/sec depends on adaptation and short-run noise; do not extrapolate blindly",
                       "Covariance precision, raw reconstruction, calibration and model adequacy remain separate gates"]}
    (out/"comparison.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(out), "runs":len(inventory), "completed":len(completed),
        "two_seed_sampling_gate":report["two_seed_whitened_sampling_gate_passed"],
        "mean_comparison_gate":report["all_declared_mean_comparisons_passed"]},indent=2))


if __name__ == "__main__":
    main()
