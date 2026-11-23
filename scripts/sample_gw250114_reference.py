#!/usr/bin/env python3
"""Time-bounded, checkpointed sampler comparison on published processed inputs."""

import argparse
from datetime import datetime, timezone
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
    parser.add_argument("--variant", choices=("library", "whitened", "cached"), required=True)
    parser.add_argument("--cpus", required=True)
    parser.add_argument("--chains", type=int, default=4)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--validation", action="store_true")
    parser.add_argument("--layout-benchmark", action="store_true")
    args = parser.parse_args()
    cpus = {int(x) for x in args.cpus.split(",")}
    if not cpus <= os.sched_getaffinity(0) or not 1 <= args.chains <= len(cpus) <= 32:
        parser.error("Invalid bounded CPU allocation")
    os.sched_setaffinity(0, cpus)
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg",
        XLA_FLAGS=f"--xla_force_host_platform_device_count={args.chains} --xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
    config_path = ROOT / "config/gw250114_reference_sampler_audit_v1.json"
    config = json.loads(config_path.read_text())
    if args.seed not in config["seeds"]:
        parser.error("Seed not declared in config")
    phase = "validation" if args.validation else "pilot"
    if args.layout_benchmark and args.validation:
        parser.error("Layout benchmarks use the declared pilot settings")
    settings = config[phase]
    started = time.monotonic()
    prefix = "layout" if args.layout_benchmark else "sampler"
    out = ROOT / "data/derived/gw250114-reference" / (datetime.now(timezone.utc).strftime(f"{prefix}_%Y%m%dT%H%M%S%fZ") + f"_{args.variant}_seed{args.seed}_{phase}_{args.chains}chains")
    out.mkdir(parents=True, exist_ok=False)
    report = {"status": "RUNNING", "stage": "imports", "config": config, "phase": phase,
        "command": sys.argv, "variant": args.variant, "seed": args.seed, "chains": args.chains,
        "cpu_affinity": sorted(cpus), "pid": os.getpid(), "timings": {}, "saved_draws_per_chain": 0,
        "purpose": "CPU layout throughput benchmark" if args.layout_benchmark else "sampler verification",
        "interpretation": "Software/sampler audit on reused published data, not independent raw reconstruction or a GR test"}

    def save():
        report["wall_seconds"] = time.monotonic() - started
        report["cpu_seconds"] = time.process_time()
        report["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (out / "summary.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")

    def stop(signum, frame):
        raise TimeoutError(f"Bounded run stopped by signal {signum}")

    signal.signal(signal.SIGALRM, stop)
    signal.signal(signal.SIGTERM, stop)
    signal.alarm(settings["seconds_limit"])
    save()
    print(f"Run: {out.relative_to(ROOT)}", flush=True)
    try:
        import arviz as az
        import jax
        import jax.numpy as jnp
        import numpy as np
        from numpyro import handlers
        from numpyro.infer import MCMC, NUTS, init_to_value
        from numpyro.infer.util import log_density
        from gw_reference_likelihood import load_reference, make_likelihoods, sampling_model, REFERENCE
        from gw_ringdown_inputs import sha256
        report["versions"] = {name: importlib.metadata.version(name) for name in ("ringdown", "numpy", "scipy", "jax", "jaxlib", "numpyro", "arviz", "qnm")}
        report["jax_x64"] = bool(jax.config.x64_enabled)
        report["devices"] = [str(d) for d in jax.devices()]
        report["source_sha256"] = {}
        for path in (Path(__file__), ROOT / "scripts/gw_reference_likelihood.py", ROOT / "scripts/gw_ringdown_inputs.py", config_path):
            report["source_sha256"][str(path.relative_to(ROOT))] = sha256(path)
            (out / path.name).write_bytes(path.read_bytes())
        report["reference_sha256"] = sha256(REFERENCE)
        report["protocol_sha256"] = sha256(ROOT / "config/physics_bridge_protocol_v1.json")
        if report["reference_sha256"] != config["reference_sha256"] or report["protocol_sha256"] != config["protocol_sha256"]:
            raise ValueError("Frozen reference/protocol changed")
        report["stage"] = "preflight"
        t = time.monotonic()
        reference = load_reference()
        calculation = make_likelihoods(reference, cache_inverse=args.variant == "cached")
        model = sampling_model(reference, calculation, args.variant)
        report["reference_settings"] = reference["config"]
        profile_path = ROOT / "data/derived/gw250114-reference/profile_20260914T131430436144Z/profile.json"
        profile = json.loads(profile_path.read_text())
        report["preflight_reference_profile_sha256"] = sha256(profile_path)
        value_gradient = jax.jit(jax.value_and_grad(calculation["likelihoods"][args.variant]))
        rows = []
        for expected in profile["fixed_points"]:
            point = jnp.array(expected["parameters_mass_spin_scaled_amplitude"])
            value, gradient = value_gradient(point)
            rows.append({"logl": float(value), "gradient_max_error": float(np.max(np.abs(np.asarray(gradient) - expected["library_gradient"])))})
        ratio_errors = [abs((row["logl"]-rows[0]["logl"]) - (expected["library_logl"]-profile["fixed_points"][0]["library_logl"]))
                        for row, expected in zip(rows, profile["fixed_points"])]
        report["preflight"] = {"points": len(rows), "max_ratio_error": max(ratio_errors),
            "max_gradient_error": max(row["gradient_max_error"] for row in rows)}
        if max(ratio_errors) >= config["fixed_point_logl_ratio_atol"] or report["preflight"]["max_gradient_error"] >= config["fixed_point_gradient_atol"]:
            raise ValueError("Preflight likelihood gate failed")
        # Compare priors AND likelihood using NumPyro's public density interface.
        baseline = sampling_model(reference, calculation, "library")
        joint_errors = []
        for point in ([73., .75, 1.4], [65., .6, 2.], [90., .9, 10.]):
            values = {"m": jnp.array(point[0]), "chi": jnp.array(point[1]), "a_scale": jnp.array(point[2:])}
            joint_errors.append(float(log_density(model, (), {}, values)[0] - log_density(baseline, (), {}, values)[0]))
        report["preflight"]["max_joint_density_error"] = max(abs(x) for x in joint_errors)
        if report["preflight"]["max_joint_density_error"] >= 1e-7:
            raise ValueError("Joint prior/likelihood gate failed")
        report["timings"]["preflight"] = time.monotonic()-t
        # Dispersed starts are initialization choices only, not priors or data cuts.
        centers = {2026091404: (60., .5, .8), 2026091405: (84., .85, 3.)}
        center = centers[args.seed]
        initializer = init_to_value(values={"m": center[0], "chi": center[1], "a_scale": jnp.array(center[2:])})
        kernel = NUTS(model, init_strategy=initializer, dense_mass=config["dense_mass"],
            target_accept_prob=config["target_accept_prob"], max_tree_depth=config["max_tree_depth"])
        sampler = MCMC(kernel, num_chains=args.chains, chain_method="parallel", num_warmup=settings["warmup"],
                       num_samples=settings["chunk"], progress_bar=False)
        report["stage"] = "warmup"
        save()
        print(f"Preflight passed; {settings['warmup']} warmup per chain", flush=True)
        t = time.monotonic()
        sampler.warmup(jax.random.PRNGKey(args.seed))
        jax.block_until_ready(sampler.last_state)
        report["timings"]["warmup_including_compilation"] = time.monotonic()-t
        print(f"Warmup done in {report['timings']['warmup_including_compilation']:.2f}s", flush=True)
        samples, extras = [], []
        report["stage"] = "sampling"
        save()
        t = time.monotonic()
        for chunk in range(settings["draws"] // settings["chunk"]):
            sampler.run(sampler.post_warmup_state.rng_key, extra_fields=("num_steps", "accept_prob", "potential_energy"))
            jax.block_until_ready(sampler.last_state)
            samples.append({key: np.asarray(value) for key, value in sampler.get_samples(group_by_chain=True).items()})
            extras.append({key: np.asarray(value) for key, value in sampler.get_extra_fields(group_by_chain=True).items()})
            sampler.post_warmup_state = sampler.last_state
            joined = {key: np.concatenate([s[key] for s in samples], axis=1) for key in samples[0]}
            extra = {key: np.concatenate([s[key] for s in extras], axis=1) for key in extras[0]}
            np.savez(out / "samples.npz", **joined)
            np.savez(out / "sample_stats.npz", **extra)
            report["saved_draws_per_chain"] = (chunk+1) * settings["chunk"]
            report["timings"]["sampling"] = time.monotonic()-t
            save()
            print(f"Saved {report['saved_draws_per_chain']} draws/chain, sampling {report['timings']['sampling']:.2f}s", flush=True)
        data = az.from_dict(posterior=joined, sample_stats={"diverging": extra["diverging"]})
        summary = az.summary(data, round_to="none")
        summary.to_csv(out / "parameter_diagnostics.csv")
        report["diagnostics"] = {"rhat_max": float(summary.r_hat.max()), "ess_bulk_min": float(summary.ess_bulk.min()),
            "ess_tail_min": float(summary.ess_tail.min()), "divergences": int(extra["diverging"].sum()),
            "mean_accept_prob": float(extra["accept_prob"].mean()), "mean_num_steps": float(extra["num_steps"].mean()),
            "max_num_steps": int(extra["num_steps"].max()),
            "tree_limit_fraction": float(np.mean(extra["num_steps"] >= 2**config["max_tree_depth"]-1))}
        d = report["diagnostics"]
        report["single_run_sampling_gate_passed"] = bool(d["rhat_max"] <= 1.01 and min(d["ess_bulk_min"],d["ess_tail_min"]) >= 400 and d["divergences"] == 0)
        report["quantiles_05_50_95"] = {key: np.quantile(value, [.05, .5, .95]).tolist() for key, value in joined.items()}
        report["sample_artifact_sha256"] = {p.name: sha256(p) for p in (out/"samples.npz",out/"sample_stats.npz",out/"parameter_diagnostics.csv")}
        report["status"], report["stage"] = "COMPLETED", "finished"
        report["limitations"] = config["notes"] + ["Fixed reference sky/time/noise; no calibration uncertainty marginalization", "Repeated seeds/algorithms are not independent events"]
        save()
        print(json.dumps({"output": str(out), "diagnostics": d, "timings": report["timings"],
                         "sampling_gate": report["single_run_sampling_gate_passed"]}, indent=2), flush=True)
    except BaseException as error:
        report["status"] = "STOPPED" if isinstance(error, TimeoutError) else "FAILED"
        report["error"] = str(error)
        report["traceback"] = traceback.format_exc()
        save()
        raise
    finally:
        signal.alarm(0)


if __name__ == "__main__":
    main()
