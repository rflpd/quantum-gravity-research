#!/usr/bin/env python3
"""Verify sensitivity/layout artifacts and render a compact evidence summary."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/"data/derived/gw250114-reference"
SENSITIVITY = BASE/"sensitivity_20260914T163412554077Z/sensitivity.json"


def main():
    os.sched_setaffinity(0,{12})
    for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ["MPLBACKEND"] = "Agg"
    import matplotlib.pyplot as plt
    import numpy as np
    from scipy.stats import gaussian_kde
    from gw_ringdown_inputs import sha256
    config_path = ROOT/"config/gw250114_sensitivity_audit_v1.json"
    config = json.loads(config_path.read_text())
    sensitivity = json.loads(SENSITIVITY.read_text())
    if sensitivity["status"] != "COMPLETED" or sensitivity["config"] != config:
        raise ValueError("Incomplete or mismatched sensitivity run")
    for name,digest in sensitivity["artifact_sha256"].items():
        if sha256(SENSITIVITY.parent/name) != digest:
            raise ValueError("Sensitivity artifact changed")
    layouts = []
    for path in sorted(BASE.glob("layout_*/summary.json")):
        row = json.loads(path.read_text())
        if row["status"] == "RUNNING":
            raise ValueError(f"Unclosed layout: {path}")
        if row["variant"] != "whitened" or row["phase"] != "pilot" or row["seed"] != config["layout_benchmark"]["seed"]:
            raise ValueError("Unmatched layout variant/phase/seed")
        if row["reference_sha256"] != config["reference_sha256"] or row["protocol_sha256"] != config["protocol_sha256"]:
            raise ValueError("Layout input/protocol mismatch")
        entry = {k:row.get(k) for k in ("status","chains","cpu_affinity","devices","timings","wall_seconds",
            "cpu_seconds","peak_rss_kib","saved_draws_per_chain","diagnostics","preflight","single_run_sampling_gate_passed","error")}
        entry.update(path=str(path.relative_to(ROOT)),sha256=sha256(path))
        if row["status"] == "COMPLETED":
            for name,digest in row["sample_artifact_sha256"].items():
                if sha256(path.parent/name) != digest:
                    raise ValueError("Layout artifact changed")
            with np.load(path.parent/"sample_stats.npz") as stats:
                steps = int(stats["num_steps"].sum())
            count = row["chains"]*row["saved_draws_per_chain"]
            entry.update(retained_draws=count,retained_draws_per_wall_second=count/row["wall_seconds"],
                retained_draws_per_cpu_second=count/row["cpu_seconds"],recorded_sampling_leapfrog_steps=steps,
                leapfrog_steps_per_sampling_second=steps/row["timings"]["sampling"],
                min_bulk_ess_per_wall_hour=row["diagnostics"]["ess_bulk_min"]*3600/row["wall_seconds"],
                min_bulk_ess_per_cpu_hour=row["diagnostics"]["ess_bulk_min"]*3600/row["cpu_seconds"])
        layouts.append(entry)
    counts = config["layout_benchmark"]["logical_cpu_counts"]
    if sorted(r["chains"] for r in layouts) != counts:
        raise ValueError("Expected exactly one terminal measurement per declared layout")
    remaining = [r for r in sensitivity["results"] if r["strain"] in ("released","integer_odd_implicit_n","peak_odd_implicit_n")]
    max_remaining = max(abs(v["raw"]["mean_shift_in_baseline_sd"]) for r in remaining for v in r["parameters"].values())
    complete = [r for r in layouts if r["status"] == "COMPLETED"]
    fastest = max(complete,key=lambda r:r["retained_draws_per_wall_second"])
    efficient = max(complete,key=lambda r:r["min_bulk_ess_per_cpu_hour"])
    report = {"status":"COMPLETED","script_sha256":sha256(Path(__file__)),"config_sha256":sha256(config_path),
        "sensitivity_sha256":sha256(SENSITIVITY),"layouts":layouts,
        "max_remaining_control_mean_shift_sd":max_remaining,
        "max_finite_pareto_k":max(r["pareto_k"] for r in sensitivity["results"] if r["pareto_k"] is not None),
        "min_importance_weight_ess_fraction":min(r["raw_weight_ess_fraction"] for r in sensitivity["results"]),
        "pilot_fastest_draw_throughput_cpus":fastest["chains"],
        "pilot_highest_bulk_ess_per_cpu_hour_cpus":efficient["chains"],
        "limitations":["One pilot per layout; rankings are provisional and workload increases with chains",
            "Same root seed does not ensure paired chain trajectories when the PRNG is split into different chain counts",
            "Loop/tree lengths vary; recorded leapfrog counts are also reported",
            "The 32 logical CPUs share 16 physical cores; simultaneous independent-event jobs were not benchmarked",
            "No exact raw replication, calibration-complete posterior, full precision proof or new physics claim"]}
    out = BASE/datetime.now(timezone.utc).strftime("batch3_summary_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True,exist_ok=False)
    with np.load(SENSITIVITY.parent/"posterior_inputs.npz") as file:
        frequency = file["f"][:4096]
    with np.load(SENSITIVITY.parent/"importance_weights.npz") as file:
        even_weights = file["raw_0_0_1"]
    grid = np.linspace(231,257,300)
    fig,axes = plt.subplots(1,2,figsize=(12,4.4),layout="constrained")
    axes[0].plot(grid,gaussian_kde(frequency)(grid),color="#256c58",label="Released inputs")
    axes[0].plot(grid,gaussian_kde(frequency,weights=even_weights)(grid),color="#a53951",linestyle="--",label="Even-input control (reweighted)")
    axes[0].set(title="GW250114 single-mode frequency",xlabel="Frequency (Hz)",ylabel="Posterior density (1/Hz)")
    axes[0].legend(frameon=False,fontsize=9)
    axes[0].text(.02,.03,"Same event and model; seed 2026091404",transform=axes[0].transAxes,fontsize=8)
    axes[1].bar([str(r["chains"]) for r in complete],[r["retained_draws_per_wall_second"] for r in complete],color="#337a9b",width=.6)
    axes[1].set(title="Measured pilot throughput",xlabel="Logical CPUs / parallel chains",ylabel="Retained draws per wall second")
    for ax in axes:
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",alpha=.18)
        ax.set_axisbelow(True)
    figure = out/"sensitivity_and_scaling.png"
    fig.savefig(figure,dpi=160)
    plt.close(fig)
    report["figure_sha256"] = sha256(figure)
    (out/"summary.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(out),"max_remaining_shift_sd":max_remaining,
        "pilot_fastest_draw_throughput_cpus":report["pilot_fastest_draw_throughput_cpus"],
        "pilot_highest_bulk_ess_per_cpu_hour_cpus":report["pilot_highest_bulk_ess_per_cpu_hour_cpus"]},indent=2))


if __name__ == "__main__":
    main()
