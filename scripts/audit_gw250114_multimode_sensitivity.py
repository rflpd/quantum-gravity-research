#!/usr/bin/env python3
"""Bounded primary-start importance audit, conditional on both sampling gates."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import json
import multiprocessing
import os
from pathlib import Path
import time
import traceback

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMBA_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true",JAX_PLATFORMS="cpu",MPLBACKEND="Agg",
    XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/derived/gw250114-reference"
CONFIG = ROOT / "config/gw250114_multimode_sensitivity_v1.json"
FFT = BASE / "fft_length_20260914T155849650790Z/fft_length_audit.json"


def save(path,report):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    temporary.replace(path)


def calculators(kind,config):
    import jax.numpy as jnp
    import numpy as np
    from scipy.linalg import cholesky,toeplitz
    from gw_multimode_likelihood import load_multimode,make_multimode
    from gw_posterior_sensitivity import make_batched_likelihood
    from gw_ringdown_inputs import sha256
    ref = load_multimode(kind,10)
    calculation = make_multimode(ref)
    fft = json.loads(FFT.read_text())
    if fft["status"] != "COMPLETED":
        raise ValueError("Unverified FFT audit")
    gps = ref["arrays"]["time"]+ref["arrays"]["epoch"][:,None]
    strains = [ref["inputs"][1]]
    for label in config["input_variants"][1:]:
        window,variant = label.split("_",1)
        arrays = []
        for detector,ifo in enumerate(("H1","L1")):
            row = next(row for row in fft["results"] if (row["window"],row["variant"],row["detector"]) == (window,variant,ifo))
            path = ROOT/row["artifact"]
            if sha256(path) != row["artifact_sha256"]:
                raise ValueError("Changed FFT artifact")
            with np.load(path,allow_pickle=False) as data:
                np.testing.assert_array_equal(data["sample_gps"],gps[detector])
                arrays.append(data["local_strain"].copy()/1e-21)
        strains.append(np.stack(arrays))
    acf = ref["arrays"]["acf"]
    factors = ref["inputs"][2]
    groups = [factors,np.stack([cholesky(toeplitz(a/1e-42),lower=True) for a in acf]),
        np.stack([cholesky(toeplitz(a),lower=True)/1e-21 for a in acf]),factors*.9,factors*1.1]
    expected = ["scaled_acf_squared","scaled_acf_literal","unscaled_factor_then_scaled","noise_sd_0.9","noise_sd_1.1"]
    if config["covariance_variants"] != expected or config["detector_controls"] != ["H1_only","L1_only"]:
        raise ValueError("Unreviewed sensitivity case order")
    grid = make_batched_likelihood(calculation["designs"],groups,strains)
    detector_calculators = [make_batched_likelihood(lambda theta,d=d:calculation["designs"](theta)[d:d+1],
        [factors[d:d+1]],[strains[0][d:d+1]]) for d in range(2)]

    def evaluate(points):
        return jnp.concatenate([grid(points).reshape((len(points),-1)),
            *[function(points).reshape((len(points),1)) for function in detector_calculators]],axis=1)

    return evaluate,ref,calculation


def worker(job):
    import numpy as np
    out,kind,cpu,left,right = job
    out = Path(out)
    os.sched_setaffinity(0,{cpu})
    row = {"status":"RUNNING","cpu":cpu,"pid":os.getpid(),"slice":[left,right],"evaluated":0}
    started = time.monotonic()
    try:
        config = json.loads(CONFIG.read_text())
        function,_,_ = calculators(kind,config)
        with np.load(out/"posterior_inputs.npz",allow_pickle=False) as file:
            points = file["theta"][left:right]
        results = []
        size = config["evaluation_batch_size"]
        for offset in range(0,len(points),size):
            results.append(np.asarray(function(points[offset:offset+size])))
            row["evaluated"] = offset+len(results[-1])
            row["wall_seconds"] = time.monotonic()-started
            save(out/f"worker_{cpu}.json",row)
        values = np.concatenate(results)
        if not np.isfinite(values).all():
            raise ValueError("Nonfinite sensitivity likelihoods")
        np.savez(out/f"likelihoods_{cpu}.npz",log_likelihood=values)
        row.update(status="COMPLETED",wall_seconds=time.monotonic()-started,cpu_seconds=time.process_time())
        save(out/f"worker_{cpu}.json",row)
        return values
    except BaseException as error:
        row.update(status="FAILED",error=str(error),traceback=traceback.format_exc())
        save(out/f"worker_{cpu}.json",row)
        raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model",choices=("kerr_220_221","agnostic_two"),required=True)
    parser.add_argument("--cpus",default="12,13,14,15")
    parser.add_argument("runs",nargs=2)
    args = parser.parse_args()
    cpus = [int(value) for value in args.cpus.split(",")]
    if len(set(cpus)) != 4 or not set(cpus) <= os.sched_getaffinity(0) or not set(cpus) <= set(range(32)):
        parser.error("Require four available distinct logical CPUs within the machine-wide ceiling")
    os.sched_setaffinity(0,{cpus[0]})
    import arviz as az
    import jax.numpy as jnp
    import numpy as np
    from gaussian_ringdown_check import marginal_log_likelihood
    from gw_multimode_likelihood import fixed_points
    from gw_posterior_sensitivity import normalized_weights,weighted_quantiles,weighted_shift
    from gw_ringdown_inputs import sha256
    config = json.loads(CONFIG.read_text())
    fit_config = json.loads((ROOT/"config/gw250114_multimode_v1.json").read_text())
    out = BASE/datetime.now(timezone.utc).strftime(f"multimode_sensitivity_%Y%m%dT%H%M%S%fZ_{args.model}")
    out.mkdir(exist_ok=False)
    started = time.monotonic()
    report = {"status":"RUNNING","model":args.model,"config":config,"source_runs":[],"cpus":cpus,
        "limitations":config["notes"],"source_sha256":{}}
    save(out/"summary.json",report)
    try:
        for source in (Path(__file__),ROOT/"scripts/gw_multimode_likelihood.py",ROOT/"scripts/gw_posterior_sensitivity.py",
                       ROOT/"scripts/gw_ringdown_inputs.py",ROOT/"scripts/gaussian_ringdown_check.py",CONFIG):
            report["source_sha256"][str(source.relative_to(ROOT))] = sha256(source)
            (out/source.name).write_bytes(source.read_bytes())
        data,theta,summaries = [],[],[]
        for run in args.runs:
            path = BASE/run
            summary = json.loads((path/"summary.json").read_text())
            if not (summary["model"] == args.model and summary["start_M"] == 10 and summary["phase"] == "validation"
                    and summary["status"] == "COMPLETED" and summary["sampling_gate_passed"] and summary["config"] == fit_config):
                raise ValueError("Primary source run failed the sampling/provenance gate")
            if sha256(path/"samples.npz") != summary["sample_artifact_sha256"]["samples.npz"]:
                raise ValueError("Changed source draws")
            with np.load(path/"samples.npz",allow_pickle=False) as samples:
                data.append(np.concatenate([samples[key].reshape(-1,2) for key in ("f","g","a_scale")],axis=1))
                if args.model == "agnostic_two":
                    theta.append(data[-1])
                else:
                    theta.append(np.column_stack((samples["m"].ravel(),samples["chi"].ravel(),samples["a_scale"].reshape(-1,2))))
            report["source_runs"].append({"path":str(path.relative_to(ROOT)),"summary_sha256":sha256(path/"summary.json")})
            summaries.append(summary)
        if sorted(s["seed"] for s in summaries) != sorted(fit_config["seeds"]) or any(len(values) != 4096 for values in data):
            raise ValueError("Need both declared seeds and all 8192 retained draws")
        np.savez(out/"posterior_inputs.npz",theta=np.concatenate(theta),values=np.concatenate(data))
        evaluate,reference,calculation = calculators(args.model,config)
        points = fixed_points(args.model,reference["settings"],fit_config)
        checked = np.asarray(evaluate(points))
        independent = np.array([marginal_log_likelihood(reference["inputs"][1],reference["inputs"][2],
            np.asarray(calculation["designs"](jnp.asarray(point)))) for point in points])
        error = float(np.max(np.abs((checked[:,0]-checked[0,0])-(independent-independent[0]))))
        report["preflight_ratio_error"] = error
        if error >= fit_config["fixed_point_logl_ratio_atol"]:
            raise ValueError("Batched primary likelihood failed independent preflight")
        del evaluate,calculation,reference
        jobs = [(str(out),args.model,cpu,index*2048,(index+1)*2048) for index,cpu in enumerate(cpus)]
        with ProcessPoolExecutor(max_workers=4,mp_context=multiprocessing.get_context("spawn")) as pool:
            values = np.concatenate(list(pool.map(worker,jobs)))
        np.savez(out/"log_likelihoods.npz",log_likelihood=values)
        names = ["f_0_Hz","f_1_Hz","g_0_per_s","g_1_per_s","a_scale_0_scaled","a_scale_1_scaled"]
        cases = [f"{covariance}/{strain}" for covariance in config["covariance_variants"] for strain in config["input_variants"]]+config["detector_controls"]
        rows,weights = [],{}
        for index,(draws,summary) in enumerate(zip(data,summaries)):
            reff = min(1.,summary["diagnostics"]["ess_bulk_min"]/4096)
            for column,case in enumerate(cases):
                delta = values[index*4096:(index+1)*4096,column]-values[index*4096:(index+1)*4096,0]
                raw = normalized_weights(delta)
                constant = bool(np.ptp(delta) == 0)
                if constant:
                    smooth,k = raw,None
                else:
                    lw,k = az.psislw(delta,reff=reff)
                    smooth = np.exp(lw)
                    k = float(k) if np.isfinite(k) else None
                row = {"seed":summary["seed"],"case":case,"pareto_k":k,"constant_weights":constant,
                    "overlap_warning":not constant and (k is None or k>=config["psis_k_warning"]),
                    "raw_weight_ess_fraction":float(1/(4096*np.sum(raw**2))),
                    "psis_weight_ess_fraction":float(1/(4096*np.sum(smooth**2))),"parameters":{}}
                for col,name in enumerate(names):
                    x = draws[:,col]
                    detail = {}
                    for label,w in (("raw",raw),("psis",smooth)):
                        shift,influence = weighted_shift(x,w)
                        mcse = 0. if constant else float(az.mcse(az.from_dict(posterior={"shift":influence.reshape(4,1024)}),method="mean")["shift"].values)
                        detail[label] = {"mean_shift":shift,"mean_shift_in_baseline_sd":shift/float(x.std(ddof=1)),
                            "paired_shift_mcse":mcse,"q05_q50_q95":weighted_quantiles(x,w).tolist()}
                    row["parameters"][name] = detail
                rows.append(row)
                weights[f"raw_{index}_{column}"] = raw
                weights[f"psis_{index}_{column}"] = smooth
        np.savez(out/"importance_weights.npz",**weights)
        report.update(status="COMPLETED",results=rows,wall_seconds=time.monotonic()-started,
            evaluated_draws=len(values),likelihood_evaluations=int(values.size),
            overlap_warning_count=sum(row["overlap_warning"] for row in rows))
        report["artifact_sha256"] = {path.name:sha256(path) for path in out.glob("*.npz")}
        save(out/"summary.json",report)
        print(json.dumps({"output":str(out),"likelihood_evaluations":int(values.size),
            "overlap_warnings":report["overlap_warning_count"],"wall_seconds":report["wall_seconds"]},indent=2),flush=True)
    except BaseException as error:
        report.update(status="FAILED",error=str(error),traceback=traceback.format_exc())
        save(out/"summary.json",report)
        raise


if __name__ == "__main__":
    main()
