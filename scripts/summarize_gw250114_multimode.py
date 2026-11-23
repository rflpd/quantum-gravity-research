#!/usr/bin/env python3
"""Report all specified multimode runs and gated prior/posterior identifiability."""

import argparse
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true",JAX_PLATFORMS="cpu",MPLBACKEND="Agg")
ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/derived/gw250114-reference"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sensitivity",type=Path)
    parser.add_argument("--cpus",default="0,1")
    parser.add_argument("runs",nargs="+")
    args = parser.parse_args()
    cpus = {int(value) for value in args.cpus.split(",")}
    if not cpus or not cpus <= os.sched_getaffinity(0) or len(cpus)>4:
        parser.error("Require one to four available CPUs")
    os.sched_setaffinity(0,cpus)
    import jax
    import jax.numpy as jnp
    import matplotlib.pyplot as plt
    import numpy as np
    from gw_multimode_likelihood import CONFIG,load_multimode,make_multimode
    from gw_ringdown_inputs import sha256
    config = json.loads(CONFIG.read_text())
    out = BASE / datetime.now(timezone.utc).strftime("multimode_summary_%Y%m%dT%H%M%S%fZ")
    out.mkdir(exist_ok=False)
    report = {"status":"COMPLETED_DESCRIPTIVE_SUMMARY","runs":[],"comparisons":[],
        "config_sha256":sha256(CONFIG),"script_sha256":sha256(Path(__file__)),
        "limitations":config["notes"]+[
            "Marginal width ratios and covariance are descriptive, not detection statistics",
            "Same amplitude-scale bound at each start is not the same physical prior at a common epoch; start checks include this prior-reference change"]}
    runs = []
    for name in args.runs:
        path = BASE/name
        summary = json.loads((path/"summary.json").read_text())
        if summary["status"] == "RUNNING":
            raise ValueError("Cannot summarize a still-running batch")
        if summary["config"] != config:
            raise ValueError("Run used a different frozen comparison")
        row = {"path":str(path.relative_to(ROOT)),"summary_sha256":sha256(path/"summary.json"),
               **{key:summary.get(key) for key in ("status","stage","model","start_M","seed","phase","verify_only","diagnostics","sampling_gate_passed","wall_seconds","cpu_seconds","error")}}
        report["runs"].append(row)
        runs.append((path,summary))
    panels = []
    for kind in config["models"]:
        reference = load_multimode(kind,10)
        calculation = make_multimode(reference)
        settings = reference["settings"]
        rng = np.random.default_rng(config["prior_seed"])
        n = config["prior_draws"]
        if kind == "agnostic_two":
            f = rng.uniform(settings["f_min"],settings["f_max"],(n,2))
            g = np.sort(rng.uniform(settings["g_min"],settings["g_max"],(n,2)),axis=1)
            amplitude = rng.uniform(0,settings["a_scale_max"],(n,2))
        else:
            points = np.column_stack((rng.uniform(settings["m_min"],settings["m_max"],n),
                rng.uniform(settings["chi_min"],settings["chi_max"],n),rng.uniform(0,settings["a_scale_max"],(n,2))))
            f,g,amplitude = map(np.asarray,jax.jit(jax.vmap(calculation["physical"]))(jnp.asarray(points)))
        prior = np.column_stack((f,g,amplitude))
        names = ["f_0_Hz","f_1_Hz","g_0_per_s","g_1_per_s","a_scale_0_scaled","a_scale_1_scaled"]
        prior_quantiles = np.quantile(prior,[.05,.5,.95],axis=0)
        np.savez(out/f"prior_{kind}.npz",values=prior,names=np.array(names))
        for start in [10,8,12]:
            selected = [(path,summary) for path,summary in runs if summary["phase"] == "validation"
                        and summary["model"] == kind and summary["start_M"] == start and not summary["verify_only"]]
            seeds = [summary["seed"] for _,summary in selected]
            gate = sorted(seeds) == sorted(config["seeds"]) and all(summary.get("sampling_gate_passed",False) for _,summary in selected)
            comparison = {"model":kind,"start_M":start,"two_seed_sampling_gate_passed":gate,
                "available_seeds":seeds,"interpretation":"Conditional descriptive measurement" if gate else "Not interpretable: missing or failed sampling gate"}
            if gate:
                values = []
                for path,summary in selected:
                    if sha256(path/"samples.npz") != summary["sample_artifact_sha256"]["samples.npz"]:
                        raise ValueError("Posterior artifact changed")
                    with np.load(path/"samples.npz",allow_pickle=False) as samples:
                        values.append(np.concatenate([samples[key].reshape(-1,2) for key in ("f","g","a_scale")],axis=1))
                posterior = np.concatenate(values)
                quantiles = np.quantile(posterior,[.05,.5,.95],axis=0)
                comparison["parameters"] = {name:{"prior_q05_q50_q95":prior_quantiles[:,i].tolist(),
                    "posterior_q05_q50_q95":quantiles[:,i].tolist(),
                    "posterior_to_prior_90pct_width":float((quantiles[2,i]-quantiles[0,i])/(prior_quantiles[2,i]-prior_quantiles[0,i])),
                    "seed_mean_difference_in_pooled_sd":float((values[1][:,i].mean()-values[0][:,i].mean())/posterior[:,i].std(ddof=1))}
                    for i,name in enumerate(names)}
                comparison["covariance_order"] = names
                comparison["covariance"] = np.cov(posterior,rowvar=False).tolist()
                comparison["correlation"] = np.corrcoef(posterior,rowvar=False).tolist()
                if kind == "agnostic_two":
                    comparison["frequency_boundary_occupancy"] = {
                        "lower_5pct":(posterior[:,:2] < settings["f_min"]+.05*(settings["f_max"]-settings["f_min"])).mean(axis=0).tolist(),
                        "upper_5pct":(posterior[:,:2] > settings["f_max"]-.05*(settings["f_max"]-settings["f_min"])).mean(axis=0).tolist(),
                        "normalized_prior_expected_per_edge":.05}
                if start == 10:
                    panels.append((kind,prior,posterior))
            report["comparisons"].append(comparison)
    if panels:
        fig,axes = plt.subplots(len(panels),4,figsize=(13,3.5*len(panels)),squeeze=False,layout="constrained")
        for row,(kind,prior,posterior) in enumerate(panels):
            for col in range(4):
                lo,hi = np.quantile(prior[:,col],[.001,.999]) if kind != "agnostic_two" else ((140,280) if col<2 else (0,1500))
                zoom = ((100,400) if col<2 else ((0,600) if col==2 else (0,1800))) if kind != "agnostic_two" else (lo,hi)
                bins = np.unique(np.concatenate((np.linspace(lo,hi,61),np.linspace(*zoom,121))))
                axes[row,col].hist(prior[:,col],bins=bins,density=True,histtype="step",color="0.45",label="Prior")
                axes[row,col].hist(posterior[:,col],bins=bins,density=True,histtype="step",color="#167b6a",label="Conditional posterior")
                axes[row,col].set_xlabel(["Frequency 0 (Hz)","Frequency 1 (Hz)","Decay rate 0 (1/s)","Decay rate 1 (1/s)"][col])
                axes[row,col].set_title(kind.replace("_"," "),fontsize=10)
                axes[row,col].set_xlim(*zoom)
            axes[row,0].set_ylabel("Probability density")
        handles,labels = axes[0,0].get_legend_handles_labels()
        fig.legend(handles,labels,loc="outside lower center",ncol=2,frameon=False)
        fig.suptitle("GW250114, 10M: conditional fits; Kerr frequencies/decays share mass and spin",fontsize=12)
        fig.savefig(out/"prior_posterior.png",dpi=160)
        plt.close(fig)
    if args.sensitivity:
        audit_path = args.sensitivity.resolve()
        audit = json.loads(audit_path.read_text())
        if audit["status"] != "COMPLETED":
            raise ValueError("Sensitivity audit is incomplete")
        for source in audit["source_runs"]:
            if sha256(ROOT/source["path"]/"summary.json") != source["summary_sha256"]:
                raise ValueError("Sensitivity source run changed")
        categories = {"Residual/arithmetic":[],"FFT variant":[],"Noise SD stress":[]}
        warnings = []
        for row in audit["results"]:
            if "/" not in row["case"] or row["overlap_warning"]:
                warnings.append({key:row[key] for key in ("seed","case","pareto_k","raw_weight_ess_fraction","overlap_warning")})
                continue
            covariance,strain = row["case"].split("/")
            category = "Noise SD stress" if covariance.startswith("noise_sd") else (
                "Residual/arithmetic" if strain in ("released","integer_odd_implicit_n","peak_odd_implicit_n") else "FFT variant")
            categories[category].append(max(abs(value["psis"]["mean_shift_in_baseline_sd"]) for value in row["parameters"].values()))
        maxima = {name:max(values) for name,values in categories.items()}
        report["sensitivity"] = {"path":str(audit_path.relative_to(ROOT)),"sha256":sha256(audit_path),
            "conditional_max_abs_mean_shift_in_sd":maxima,"detector_or_overlap_checks":warnings,
            "interpretation":f"Only the accepted primary {audit['model']} model; not general bounds or independent GR tests"}
        fig,ax = plt.subplots(figsize=(8,4),layout="constrained")
        ax.barh(list(maxima),list(maxima.values()),color=["#167b6a","#cb8e2f","#526eb2"])
        ax.set_xscale("log")
        ax.set_xlim(1e-6,1.)
        ax.set_xlabel("Largest absolute mean shift / baseline posterior SD")
        ax.set_title(f"GW250114, 10M: conditional {audit['model']} stress tests",fontsize=12)
        for index,value in enumerate(maxima.values()):
            ax.text(value*1.1,index,f"{value:.3g}",va="center",fontsize=10)
        fig.savefig(out/"sensitivity.png",dpi=160)
        plt.close(fig)
    fields = ["path","model","start_M","seed","phase","status","sampling_gate_passed","wall_seconds",
              "rhat_max","ess_bulk_min","ess_tail_min","divergences"]
    with (out/"run_diagnostics.csv").open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=fields)
        writer.writeheader()
        for row in report["runs"]:
            values = dict(row,**(row["diagnostics"] or {}))
            writer.writerow({key:values.get(key) for key in fields})
    report["artifact_sha256"] = {path.name:sha256(path) for path in out.iterdir() if path.is_file()}
    (out/"summary.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    (out/Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    print(json.dumps({"output":str(out),"comparisons":report["comparisons"]},indent=2),flush=True)


if __name__ == "__main__":
    main()
