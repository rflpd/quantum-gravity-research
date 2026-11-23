#!/usr/bin/env python3
"""Evaluate every retained development draw under a declared finite control grid."""

from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import importlib.metadata
import json
import multiprocessing
import os
from pathlib import Path
import resource
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/derived/gw250114-reference"
CONFIG = ROOT / "config/gw250114_sensitivity_audit_v1.json"
FFT = BASE / "fft_length_20260914T155849650790Z/fft_length_audit.json"
NUMERICS = BASE / "numerics_20260914T160538561108Z/numerics_audit.json"
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ[key] = "1"
os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg",
    XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")


def save_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    temporary.replace(path)


def load_calculator(config):
    import h5py
    import numpy as np
    from scipy.linalg import cholesky,toeplitz
    from gw_reference_likelihood import load_reference,make_likelihoods,REFERENCE
    from gw_posterior_sensitivity import make_batched_likelihood
    from gw_ringdown_inputs import sha256
    ref = load_reference()
    if sha256(REFERENCE) != config["reference_sha256"] or sha256(ROOT/"config/physics_bridge_protocol_v1.json") != config["protocol_sha256"]:
        raise ValueError("Reference/protocol hash changed")
    with h5py.File(REFERENCE) as file:
        acfs = file["constant_data/acf"][:]
        gps = file["constant_data/time"][:]+file["constant_data/epoch"][:][:,None]
    fft = json.loads(FFT.read_text())
    if fft["status"] != "COMPLETED" or fft["reference_sha256"] != config["reference_sha256"]:
        raise ValueError("Unverified FFT controls")
    strains = [ref["inputs"][1]]
    for name in config["input_variants"][1:]:
        window, variant = name.split("_",1)
        values = []
        for d,ifo in enumerate(("H1","L1")):
            row = next(r for r in fft["results"] if (r["window"],r["variant"],r["detector"]) == (window,variant,ifo))
            path = ROOT/row["artifact"]
            if sha256(path) != row["artifact_sha256"]:
                raise ValueError("FFT data hash changed")
            with np.load(path) as data:
                np.testing.assert_array_equal(data["sample_gps"],gps[d])
                values.append(data["local_strain"].copy()/1e-21)
        strains.append(np.stack(values))
    groups = []
    for name in config["covariance_variants"]:
        if name == "scaled_acf_squared":
            groups.append(ref["inputs"][2])
        elif name == "scaled_acf_literal":
            groups.append(np.stack([cholesky(toeplitz(a/1e-42),lower=True) for a in acfs]))
        elif name == "unscaled_factor_then_scaled":
            groups.append(np.stack([cholesky(toeplitz(a),lower=True)/1e-21 for a in acfs]))
        else:
            raise ValueError("Unknown covariance control")
    calculation = make_likelihoods(ref)
    return make_batched_likelihood(calculation["designs"],groups,strains)


def worker(job):
    import numpy as np
    cpu,left,right,out = job
    os.sched_setaffinity(0,{cpu})
    started = time.monotonic()
    config = json.loads(CONFIG.read_text())
    out = Path(out)
    path = out/f"worker_{cpu}.json"
    row = {"status":"RUNNING","pid":os.getpid(),"cpu":cpu,"slice":[left,right],"evaluated":0}
    save_json(path,row)
    try:
        calculate = load_calculator(config)
        with np.load(out/"posterior_inputs.npz") as file:
            theta = file["theta"][left:right]
        step = config["evaluation_batch_size"]
        values = []
        for offset in range(0,len(theta),step):
            values.append(np.asarray(calculate(theta[offset:offset+step])))
            row["evaluated"] = offset+len(values[-1])
            if row["evaluated"] % 256 == 0:
                row["wall_seconds"] = time.monotonic()-started
                save_json(path,row)
                print(f"CPU {cpu}: {row['evaluated']}/{len(theta)} posterior points",flush=True)
        logl = np.concatenate(values)
        if not np.isfinite(logl).all():
            raise ValueError("Nonfinite likelihood")
        np.savez(out/f"likelihoods_{cpu}.npz",log_likelihood=logl)
        row.update(status="COMPLETED",wall_seconds=time.monotonic()-started,
                   cpu_seconds=time.process_time(),peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        save_json(path,row)
        return row
    except BaseException:
        row.update(status="FAILED",traceback=traceback.format_exc())
        save_json(path,row)
        raise


def summarize(logl, inputs, config):
    import arviz as az
    import numpy as np
    from gw_posterior_sensitivity import normalized_weights,weighted_shift,weighted_quantiles
    names = ("m","chi","a_scale","f","g")
    results, saved_weights = [], {}
    for seed_index,run in enumerate(config["reference_runs"]):
        start,stop = seed_index*4096,(seed_index+1)*4096
        data = {name:inputs[name][start:stop].reshape(4,1024) for name in names}
        diagnostic = az.summary(az.from_dict(posterior=data),round_to="none")
        reff = min(1.,float(diagnostic.ess_bulk.min())/4096)
        for c,covariance in enumerate(config["covariance_variants"]):
            for s,strain in enumerate(config["input_variants"]):
                delta = logl[start:stop,c,s]-logl[start:stop,0,0]
                raw = normalized_weights(delta)
                constant = bool(np.ptp(delta) == 0)
                if constant:
                    smooth,k = raw,None
                else:
                    lw,k = az.psislw(delta,reff=reff)
                    smooth = np.exp(lw)
                    k = float(k) if np.isfinite(k) else None
                row = {"run":run,"covariance":covariance,"strain":strain,"draws":4096,
                    "log_weight_range":float(np.ptp(delta)),"reff_from_min_bulk_ess":reff,
                    "pareto_k":k,"constant_weights":constant,
                    "importance_diagnostic_warning":not constant and (k is None or k >= config["psis_k_warning"]),
                    "raw_weight_ess_fraction":float(1/(4096*np.sum(raw**2))),
                    "smoothed_weight_ess_fraction":float(1/(4096*np.sum(smooth**2))),"parameters":{}}
                for name in names:
                    x = data[name].ravel()
                    sd = float(x.std(ddof=1))
                    detail = {"baseline_mean":float(x.mean()),"baseline_sd":sd,
                        "baseline_mean_mcse":float(diagnostic.loc[name,"mcse_mean"]),
                        "baseline_weighted_quantiles":weighted_quantiles(x,np.ones(len(x))).tolist()}
                    for label,w in (("raw",raw),("psis",smooth)):
                        shift,influence = weighted_shift(x,w)
                        mcse = 0. if constant else float(az.mcse(az.from_dict(posterior={"difference":influence.reshape(4,1024)}),method="mean")["difference"].values)
                        detail[label] = {"mean_shift":shift,"mean_shift_in_baseline_sd":shift/sd,
                            "paired_shift_mcse":mcse,"weighted_quantiles":weighted_quantiles(x,w).tolist()}
                    row["parameters"][name] = detail
                results.append(row)
                saved_weights[f"raw_{seed_index}_{c}_{s}"] = raw
                saved_weights[f"psis_{seed_index}_{c}_{s}"] = smooth
    return results,saved_weights


def main():
    os.sched_setaffinity(0,{15})
    import numpy as np
    from gw_ringdown_inputs import sha256
    config = json.loads(CONFIG.read_text())
    from gw_posterior_sensitivity import validate_audit_config
    validate_audit_config(config)
    started = time.monotonic()
    out = BASE/datetime.now(timezone.utc).strftime("sensitivity_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True,exist_ok=False)
    report = {"status":"RUNNING","config":config,"stage":"integrity","source_sha256":{},
        "versions":{name:importlib.metadata.version(name) for name in ("numpy","scipy","jax","jaxlib","arviz","ringdown")},
        "reference_runs":[],"fft_audit_sha256":sha256(FFT),"numerics_audit_sha256":sha256(NUMERICS)}
    path = out/"sensitivity.json"
    save_json(path,report)
    print(str(out),flush=True)
    try:
        for source in (Path(__file__),ROOT/"scripts/gw_posterior_sensitivity.py",ROOT/"scripts/gw_reference_likelihood.py",ROOT/"scripts/gw_ringdown_inputs.py",CONFIG):
            report["source_sha256"][str(source.relative_to(ROOT))] = sha256(source)
            (out/source.name).write_bytes(source.read_bytes())
        posterior = {name:[] for name in ("m","chi","a_scale","f","g")}
        for name in config["reference_runs"]:
            directory = BASE/name
            summary = json.loads((directory/"summary.json").read_text())
            if summary["status"] != "COMPLETED" or not summary["single_run_sampling_gate_passed"] or summary["chains"] != 4 or summary["saved_draws_per_chain"] != 1024:
                raise ValueError("Expected declared converged 4x1024 source run")
            if summary["reference_sha256"] != config["reference_sha256"] or summary["protocol_sha256"] != config["protocol_sha256"]:
                raise ValueError("Source run provenance mismatch")
            samples = directory/"samples.npz"
            if sha256(samples) != summary["sample_artifact_sha256"]["samples.npz"]:
                raise ValueError("Posterior hash changed")
            report["reference_runs"].append({"name":name,"summary_sha256":sha256(directory/"summary.json"),"samples_sha256":sha256(samples)})
            with np.load(samples) as file:
                for key in posterior:
                    posterior[key].append(file[key].reshape(-1))
        posterior = {k:np.concatenate(v) for k,v in posterior.items()}
        theta = np.stack([posterior[k] for k in ("m","chi","a_scale")],axis=1)
        np.savez(out/"posterior_inputs.npz",theta=theta,**posterior)
        report["stage"] = "preflight"
        save_json(path,report)
        calculate = load_calculator(config)
        old = json.loads(NUMERICS.read_text())
        points = np.array(old["parameters_mass_spin_scaled_amplitude"])
        check = np.asarray(calculate(points))
        comparisons = []
        for c,row in enumerate(old["covariance_variants"]):
            expected = np.array(row["log_likelihood"])
            comparisons.append(float(np.max(np.abs((check[:,c,0]-check[0,c,0])-(expected-expected[0])))))
        for s,row in enumerate(old["input_variants"],start=1):
            expected = np.array(row["log_likelihood"])
            comparisons.append(float(np.max(np.abs((check[:,0,s]-check[0,0,s])-(expected-expected[0])))))
        report["preflight"] = {"points":len(points),"max_ratio_error":max(comparisons),"comparisons":len(comparisons)}
        if max(comparisons) >= config["fixed_point_ratio_atol"]:
            raise ValueError("Batched likelihood preflight failed")
        report["stage"] = "posterior_evaluation"
        save_json(path,report)
        jobs = [(cpu,i*2048,(i+1)*2048,str(out)) for i,cpu in enumerate(config["worker_cpus"])]
        with ProcessPoolExecutor(max_workers=config["workers"],mp_context=multiprocessing.get_context("spawn")) as pool:
            report["workers"] = list(pool.map(worker,jobs))
        blocks = []
        for cpu in config["worker_cpus"]:
            with np.load(out/f"likelihoods_{cpu}.npz") as file:
                blocks.append(file["log_likelihood"].copy())
        logl = np.concatenate(blocks)
        if logl.shape != (8192,3,7):
            raise ValueError("Incomplete or misaligned posterior control grid")
        np.savez(out/"log_likelihoods.npz",log_likelihood=logl)
        report["stage"] = "importance_summaries"
        save_json(path,report)
        report["results"],weights = summarize(logl,posterior,config)
        np.savez(out/"importance_weights.npz",**weights)
        report.update(status="COMPLETED",stage="finished",wall_seconds=time.monotonic()-started,
            evaluated_posterior_draws=len(theta),likelihood_evaluations=int(logl.size),
            parent_cpu_seconds=time.process_time(),peak_parent_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        report["artifact_sha256"] = {p.name:sha256(p) for p in out.glob("*.npz")}
        save_json(path,report)
        print(json.dumps({"output":str(path),"draws":len(theta),"likelihood_evaluations":logl.size,
            "preflight":report["preflight"],"importance_warnings":sum(r["importance_diagnostic_warning"] for r in report["results"]),"wall_seconds":report["wall_seconds"]},indent=2),flush=True)
    except BaseException:
        report.update(status="FAILED",traceback=traceback.format_exc())
        save_json(path,report)
        raise


if __name__ == "__main__":
    main()
