#!/usr/bin/env python3
"""Bounded multimode sampling with original-prior and likelihood preflight gates."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=("kerr_220_221","agnostic_two"),required=True)
    parser.add_argument("--start",type=int,choices=(8,10,12),default=10)
    parser.add_argument("--seed",type=int,required=True)
    parser.add_argument("--cpus",required=True)
    parser.add_argument("--validation",action="store_true")
    parser.add_argument("--verify-only",action="store_true")
    parser.add_argument("--repair-v1",action="store_true")
    parser.add_argument("--pilot-run",type=Path)
    args = parser.parse_args()
    config_path = ROOT / "config/gw250114_multimode_v1.json"
    config = json.loads(config_path.read_text())
    repair_path = ROOT / "config/gw250114_multimode_repair_v1.json"
    repair = None
    pilot_forecast = None
    if args.repair_v1:
        # Keep NumPy/BLAS imports behind the CPU-affinity and thread-limit setup.
        def config_digest(path):
            return hashlib.sha256(path.read_bytes()).hexdigest()
        repair = json.loads(repair_path.read_text())
        if config_digest(config_path) != repair["base_comparison_sha256"]:
            parser.error("Repair base comparison changed")
        if config_digest(ROOT/"data/index/gw250114_multimode_inputs_v1.json") != repair["input_manifest_sha256"]:
            parser.error("Repair input manifest changed")
        if (args.model,args.start) != (repair["model"],repair["start_M"]):
            parser.error("Repair is limited to the declared primary agnostic model")
        config = dict(config,seeds=repair["seeds"],pilot=repair["pilot"],validation=repair["validation"],
                      repair=repair,notes=config["notes"]+repair["notes"])
        if not args.validation and args.seed != repair["pilot_seed"]:
            parser.error("Only the declared repair pilot seed is allowed")
        if args.validation and not args.verify_only:
            if args.pilot_run is None:
                parser.error("Repair validation requires the completed pilot directory")
            pilot_path = args.pilot_run.resolve()
            if not pilot_path.is_relative_to(ROOT/"data/derived/gw250114-reference"):
                parser.error("Pilot must belong to the local reference evidence directory")
            pilot = json.loads((pilot_path/"summary.json").read_text())
            if (pilot["status"] != "COMPLETED" or pilot["phase"] != "pilot"
                    or pilot["config"] != config or not pilot["preflight"]["passed"]
                    or pilot["seed"] != repair["pilot_seed"] or pilot["verify_only"]):
                parser.error("Repair pilot does not satisfy provenance/software gates")
            estimate = (pilot["timings"]["preflight"]
                + pilot["timings"]["warmup_including_compilation"] * config["validation"]["warmup"] / config["pilot"]["warmup"]
                + pilot["timings"]["sampling"] * config["validation"]["draws"] / config["pilot"]["draws"])
            if not estimate < config["validation"]["seconds_limit"]:
                parser.error("Conservative repair pilot forecast exceeds the frozen limit")
            pilot_forecast = {"path":str(pilot_path.relative_to(ROOT)),
                              "summary_sha256":config_digest(pilot_path/"summary.json"),"seconds":estimate}
    elif args.pilot_run:
        parser.error("--pilot-run is only valid for the repair")
    cpus = {int(value) for value in args.cpus.split(",")}
    if len(cpus) != config["chains"] or not cpus <= os.sched_getaffinity(0) or not cpus <= set(range(16)):
        parser.error("Require four available physical cores among CPUs 0-15")
    if args.seed not in config["seeds"]:
        parser.error("Undeclared seed")
    os.sched_setaffinity(0,cpus)
    for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMBA_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ.update(JAX_ENABLE_X64="true",JAX_PLATFORMS="cpu",MPLBACKEND="Agg",
        XLA_FLAGS=f"--xla_force_host_platform_device_count={config['chains']} --xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
    phase = "validation" if args.validation else "pilot"
    settings = config[phase]
    started = time.monotonic()
    prefix = "multimode_repair_v1_" if repair else "multimode_"
    out = ROOT / "data/derived/gw250114-reference" / (datetime.now(timezone.utc).strftime(prefix+"%Y%m%dT%H%M%S%fZ")+f"_{args.model}_{args.start}M_seed{args.seed}_{phase}")
    if repair and not args.verify_only:
        lock = out.parent/f"multimode_repair_v1_{phase}_seed{args.seed}.lock"
        with lock.open("x") as stream:
            json.dump({"path":str(out.relative_to(ROOT)),"pid":os.getpid(),"purpose":"Permanent no-retry record, not a live-process signal"},stream,indent=2)
    out.mkdir(exist_ok=False)
    report = {"status":"RUNNING","stage":"imports","command":sys.argv,"model":args.model,
        "start_M":args.start,"seed":args.seed,"phase":phase,"verify_only":args.verify_only,
        "cpu_affinity":sorted(cpus),"chains":config["chains"],"pid":os.getpid(),"config":config,
        "timings":{},"saved_draws_per_chain":0,"limitations":config["notes"]}
    if pilot_forecast:
        report["pilot_cost_forecast"] = pilot_forecast

    def save():
        report.update(wall_seconds=time.monotonic()-started,cpu_seconds=time.process_time(),
            peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        temporary = out/"summary.tmp"
        temporary.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        temporary.replace(out/"summary.json")

    def stop(signum,frame):
        raise TimeoutError(f"Bounded run stopped by signal {signum}")

    signal.signal(signal.SIGTERM,stop)
    signal.signal(signal.SIGALRM,stop)
    signal.alarm(settings["seconds_limit"])
    save()
    print(f"Run: {out.relative_to(ROOT)}",flush=True)
    try:
        import arviz as az
        import jax
        import jax.numpy as jnp
        import numpy as np
        from numpyro.infer import MCMC,NUTS,init_to_value
        from numpyro.infer.util import log_density
        from gw_multimode_likelihood import load_multimode,make_multimode,fixed_points
        from gw_ringdown_inputs import sha256
        from gaussian_ringdown_check import marginal_log_likelihood
        from ringdown import model as rm, qnms
        report["source_sha256"] = {}
        sources = [Path(__file__),ROOT/"scripts/gw_multimode_likelihood.py",ROOT/"scripts/gw_ringdown_inputs.py",
                   ROOT/"scripts/gaussian_ringdown_check.py",config_path,Path(rm.__file__),Path(qnms.__file__)]
        if repair:
            sources.extend([repair_path,ROOT/"scripts/gw_multimode_reparameterization.py"])
        for source in sources:
            report["source_sha256"][str(source.relative_to(ROOT))] = sha256(source)
            (out/source.name).write_bytes(source.read_bytes())
        report["versions"] = {name:importlib.metadata.version(name) for name in ("ringdown","qnm","jax","jaxlib","numpyro","numpy","scipy","arviz")}
        report["jax_x64"] = bool(jax.config.x64_enabled)
        report["stage"] = "preflight"
        save()
        t = time.monotonic()
        reference = load_multimode(args.model,args.start)
        calculation = make_multimode(reference)
        if repair:
            from gw_multimode_reparameterization import make_reparameterized
            calculation = make_reparameterized(reference)
        report["provenance"] = reference["provenance"]
        points = fixed_points(args.model,reference["settings"],config)
        original = jax.jit(jax.value_and_grad(calculation["likelihoods"]["library"]))
        optimized = jax.jit(jax.value_and_grad(calculation["likelihoods"]["whitened"]))
        rows = []
        for point in points:
            theta = jnp.asarray(point)
            expected,gradient = original(theta)
            value,actual = optimized(theta)
            rows.append({"theta":point.tolist(),"library_logl":float(expected),"whitened_logl":float(value),
                "gradient_max_error":float(np.max(np.abs(np.asarray(actual-gradient)))),
                "library_gradient":np.asarray(gradient).tolist()})
        errors = [(row["whitened_logl"]-rows[0]["whitened_logl"])-(row["library_logl"]-rows[0]["library_logl"]) for row in rows]
        independent,joint = [],[]
        for point in points[:3]:
            theta = jnp.asarray(point)
            matrix = np.asarray(calculation["designs"](theta))
            independent.append(float(calculation["likelihoods"]["whitened"](theta))-marginal_log_likelihood(reference["inputs"][1],reference["inputs"][2],matrix))
            parameters = calculation["parameters"](theta)
            if repair:
                from gw_multimode_likelihood import damping_transform
                old_parameters = calculation["original_parameters"](theta)
                old_joint = log_density(calculation["original_model"],(),{},old_parameters)[0]
                old_jac = damping_transform(reference["settings"]).log_abs_det_jacobian(old_parameters["g_latent"],theta[2:4])
                # The new unit-square density equals old density minus the old Jacobian.
                joint.append(float(log_density(calculation["model"],(),{},parameters)[0] - (old_joint-old_jac)))
            else:
                joint.append(float(log_density(calculation["model"],(),{},parameters)[0]-log_density(calculation["original_model"],(),{},parameters)[0]))
        checks = {"points":len(rows),"max_ratio_error":max(map(abs,errors)),
            "max_gradient_error":max(row["gradient_max_error"] for row in rows),
            "max_independent_gaussian_error":max(map(abs,independent)),"max_joint_density_error":max(map(abs,joint))}
        checks["passed"] = bool(np.isfinite([*errors,*independent,*joint]).all()
            and checks["max_ratio_error"] < config["fixed_point_logl_ratio_atol"]
            and checks["max_gradient_error"] < config["fixed_point_gradient_atol"]
            and max(checks["max_independent_gaussian_error"],checks["max_joint_density_error"]) < config["fixed_point_logl_ratio_atol"])
        report["preflight"] = checks
        if repair:
            report["preflight"]["density_comparison"] = "Matched coordinate densities; normalized ordered physical prior has density 2/(g_max-g_min)^2"
        (out/"fixed_points.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        report["timings"]["preflight"] = time.monotonic()-t
        save()
        if not checks["passed"]:
            raise ValueError("Multimode likelihood/prior verification gate failed")
        print(f"Preflight passed: {checks}",flush=True)
        if args.verify_only:
            report.update(status="VERIFIED_ONLY",stage="finished")
            save()
            return
        center = config["initial_values"][args.model][config["seeds"].index(args.seed)]
        initializer = init_to_value(values=calculation["parameters"](jnp.asarray(center)))
        kernel = NUTS(calculation["model"],init_strategy=initializer,dense_mass=config["dense_mass"],
            target_accept_prob=config["target_accept_prob"],max_tree_depth=config["max_tree_depth"])
        sampler = MCMC(kernel,num_chains=config["chains"],chain_method="parallel",num_warmup=settings["warmup"],
                       num_samples=settings["chunk"],progress_bar=False)
        report["stage"] = "warmup"
        save()
        t = time.monotonic()
        sampler.warmup(jax.random.PRNGKey(args.seed))
        jax.block_until_ready(sampler.last_state)
        report["timings"]["warmup_including_compilation"] = time.monotonic()-t
        print(f"Warmup finished: {report['timings']['warmup_including_compilation']:.2f}s",flush=True)
        report["stage"] = "sampling"
        save()
        samples,extras = [],[]
        t = time.monotonic()
        for chunk in range(settings["draws"]//settings["chunk"]):
            sampler.run(sampler.post_warmup_state.rng_key,extra_fields=("num_steps","accept_prob","potential_energy"))
            jax.block_until_ready(sampler.last_state)
            samples.append({key:np.asarray(value) for key,value in sampler.get_samples(group_by_chain=True).items()})
            extras.append({key:np.asarray(value) for key,value in sampler.get_extra_fields(group_by_chain=True).items()})
            sampler.post_warmup_state = sampler.last_state
            joined = {key:np.concatenate([sample[key] for sample in samples],axis=1) for key in samples[0]}
            extra = {key:np.concatenate([sample[key] for sample in extras],axis=1) for key in extras[0]}
            np.savez(out/"samples.npz",**joined)
            np.savez(out/"sample_stats.npz",**extra)
            report["saved_draws_per_chain"] = (chunk+1)*settings["chunk"]
            report["timings"]["sampling"] = time.monotonic()-t
            save()
            print(f"Saved {report['saved_draws_per_chain']} draws/chain",flush=True)
        summary = az.summary(az.from_dict(posterior=joined),round_to="none")
        summary.to_csv(out/"parameter_diagnostics.csv")
        d = {"rhat_max":float(summary.r_hat.max()),"ess_bulk_min":float(summary.ess_bulk.min()),
            "ess_tail_min":float(summary.ess_tail.min()),"divergences":int(extra["diverging"].sum()),
            "mean_num_steps":float(extra["num_steps"].mean()),"mean_accept_prob":float(extra["accept_prob"].mean()),
            "tree_limit_fraction":float(np.mean(extra["num_steps"] >= 2**config["max_tree_depth"]-1))}
        report["diagnostics"] = d
        gate = config["sampling_gate"]
        report["sampling_gate_passed"] = bool(np.isfinite(summary[["r_hat","ess_bulk","ess_tail"]]).all().all()
            and d["rhat_max"] <= gate["rhat_max"] and d["ess_bulk_min"] >= gate["ess_bulk_min"]
            and d["ess_tail_min"] >= gate["ess_tail_min"] and d["divergences"] == 0)
        report["quantiles_05_50_95"] = {key:np.quantile(value,[.05,.5,.95],axis=(0,1)).tolist() for key,value in joined.items()}
        report["sample_artifact_sha256"] = {path.name:sha256(path) for path in (out/"samples.npz",out/"sample_stats.npz",out/"parameter_diagnostics.csv")}
        report.update(status="COMPLETED",stage="finished")
        save()
        print(json.dumps({"output":str(out),"diagnostics":d,"sampling_gate":report["sampling_gate_passed"],"timings":report["timings"]},indent=2),flush=True)
    except BaseException as error:
        report.update(status="STOPPED" if isinstance(error,TimeoutError) else "FAILED",error=str(error),traceback=traceback.format_exc())
        save()
        raise
    finally:
        signal.alarm(0)


if __name__ == "__main__":
    main()
