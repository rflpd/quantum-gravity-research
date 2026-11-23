#!/usr/bin/env python3
"""One bounded paired layout experiment; preserves the physical repair target."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import resource
import shutil
import signal
import subprocess
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/derived/gw250114-reference"
CONFIG = ROOT / "config/gw250114_multimode_layout_benchmark_v1.json"
BASE_CONFIG = ROOT / "config/gw250114_multimode_v1.json"
SOURCES = [Path(__file__), CONFIG, BASE_CONFIG,
    ROOT / "config/physics_bridge_protocol_v1.json",
    ROOT / "config/gw250114_multimode_repair_v1.json",
    ROOT / "data/index/gw250114_multimode_inputs_v1.json",
    ROOT / "scripts/gw_multimode_reparameterization.py",
    ROOT / "scripts/gw_multimode_likelihood.py",
    ROOT / "scripts/gw_ringdown_inputs.py",
    ROOT / "scripts/gaussian_ringdown_check.py"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_json(path, record):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def thread_limits():
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "NUMBA_NUM_THREADS"):
        os.environ[name] = "1"
    os.environ.update(JAX_ENABLE_X64="true", JAX_PLATFORMS="cpu", MPLBACKEND="Agg")


def validate_config(config):
    checks = [(BASE_CONFIG, "base_comparison_sha256"),
        (ROOT / "config/gw250114_multimode_repair_v1.json", "repair_config_sha256"),
        (ROOT / "data/index/gw250114_multimode_inputs_v1.json", "input_manifest_sha256")]
    for path, key in checks:
        if digest(path) != config[key]:
            raise ValueError(f"Changed frozen dependency: {path.name}")
    if (config["model"], config["start_M"], config["chains"], config["layout_order"]) != (
            "agnostic_two", 10, 4, ["pmap", "processes"]):
        raise ValueError("Unreviewed layout experiment")
    cpus = config["cpus"]
    if len(cpus) != 4 or len(set(cpus)) != 4 or not set(cpus) <= os.sched_getaffinity(0):
        raise ValueError("Require four available distinct CPUs")
    topology = []
    for cpu in cpus:
        folder = Path(f"/sys/devices/system/cpu/cpu{cpu}/topology")
        topology.append(((folder / "physical_package_id").read_text().strip(),
                         (folder / "core_id").read_text().strip()))
    if len(set(topology)) != 4:
        raise ValueError("Require four distinct physical cores")
    for stage in ("control", "pilot"):
        spec = config[stage]
        if min(spec[k] for k in ("warmup", "draws", "chunk", "seconds_limit")) <= 0:
            raise ValueError("Invalid run limits")
        if spec["draws"] % spec["chunk"]:
            raise ValueError("Draw count must divide into complete chunks")
    protocol = json.loads((ROOT / "config/physics_bridge_protocol_v1.json").read_text())
    if digest(ROOT / "config/physics_bridge_protocol_v1.json") != json.loads(BASE_CONFIG.read_text())["protocol_sha256"]:
        raise ValueError("Original protocol changed")
    if shutil.disk_usage(ROOT).free < protocol["resources"]["free_disk_bytes_min"] + 100_000_000:
        raise ValueError("Insufficient disk reserve")
    return topology


def preflight(reference, calculation, config):
    import jax
    import jax.numpy as jnp
    import numpy as np
    from numpyro.infer.util import log_density
    from gw_multimode_likelihood import damping_transform, fixed_points
    from gaussian_ringdown_check import marginal_log_likelihood

    original = jax.jit(jax.value_and_grad(calculation["likelihoods"]["library"]))
    optimized = jax.jit(jax.value_and_grad(calculation["likelihoods"]["whitened"]))
    rows = []
    independent, joint = [], []
    for i, point in enumerate(fixed_points("agnostic_two", reference["settings"], config)):
        theta = jnp.asarray(point)
        expected, grad = original(theta)
        value, actual = optimized(theta)
        rows.append({"theta": point.tolist(), "library_logl": float(expected), "whitened_logl": float(value),
                     "gradient_max_error": float(np.max(np.abs(np.asarray(actual - grad))))})
        if i < 3:
            matrix = np.asarray(calculation["designs"](theta))
            independent.append(float(value) - marginal_log_likelihood(reference["inputs"][1], reference["inputs"][2], matrix))
            old = calculation["original_parameters"](theta)
            old_joint = log_density(calculation["original_model"], (), {}, old)[0]
            old_jac = damping_transform(reference["settings"]).log_abs_det_jacobian(old["g_latent"], theta[2:4])
            joint.append(float(log_density(calculation["model"], (), {}, calculation["parameters"](theta))[0] - (old_joint - old_jac)))
    ratios = [(row["whitened_logl"] - rows[0]["whitened_logl"]) -
              (row["library_logl"] - rows[0]["library_logl"]) for row in rows]
    result = {"points": len(rows), "max_ratio_error": max(map(abs, ratios)),
        "max_gradient_error": max(row["gradient_max_error"] for row in rows),
        "max_independent_gaussian_error": max(map(abs, independent)),
        "max_joint_density_error": max(map(abs, joint))}
    result["passed"] = bool(np.isfinite([*ratios, *independent, *joint,
        *[row["gradient_max_error"] for row in rows]]).all()
        and max(result[k] for k in ("max_ratio_error", "max_independent_gaussian_error", "max_joint_density_error")) < config["fixed_point_logl_ratio_atol"]
        and result["max_gradient_error"] < config["fixed_point_gradient_atol"])
    return result, rows


def worker(root, task, chain_id):
    manifest = json.loads((root / "manifest.json").read_text())
    for path, expected in manifest["source_sha256"].items():
        if digest(ROOT / path) != expected:
            raise ValueError(f"Source changed since benchmark freeze: {path}")
    config = manifest["config"]
    stage, layout = task.split("_")
    if stage not in ("control", "pilot") or layout not in config["layout_order"]:
        raise ValueError("Undeclared task")
    if (layout == "pmap" and chain_id != -1) or (layout == "processes" and chain_id not in range(4)):
        raise ValueError("Invalid chain allocation")
    cpus = config["cpus"] if layout == "pmap" else [config["cpus"][chain_id]]
    os.sched_setaffinity(0, cpus)
    thread_limits()
    count = 4 if layout == "pmap" else 1
    os.environ["XLA_FLAGS"] = f"--xla_force_host_platform_device_count={count} --xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"
    out = root / task / ("all_chains" if chain_id == -1 else f"chain_{chain_id}")
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    spec = config[stage]
    report = {"status": "RUNNING", "stage": "imports", "task": task, "chain_id": chain_id,
        "cpu_affinity": cpus, "pid": os.getpid(), "saved_draws_per_chain": 0, "timings": {},
        "manifest_sha256": digest(root / "manifest.json")}

    def save():
        report.update(wall_seconds=time.monotonic() - started, cpu_seconds=time.process_time(),
                      peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        save_json(out / "summary.json", report)

    def stop(signum, frame):
        raise TimeoutError(f"Worker stopped by signal {signum}")

    signal.signal(signal.SIGALRM, stop)
    signal.signal(signal.SIGTERM, stop)
    signal.alarm(spec["seconds_limit"])
    save()
    try:
        import jax
        import jax.numpy as jnp
        import numpy as np
        import numpyro
        from numpyro import distributions as dist
        from numpyro.infer import MCMC, NUTS, init_to_value
        import numpyro.infer.mcmc as mcmc_module
        import numpyro.infer.hmc as hmc_module

        report["versions"] = {name: importlib.metadata.version(name) for name in
                              ("jax", "jaxlib", "numpyro", "numpy", "scipy", "ringdown", "arviz")}
        report["jax_x64"] = bool(jax.config.x64_enabled)
        report["local_device_count"] = jax.local_device_count()
        if not report["jax_x64"] or jax.local_device_count() != count:
            raise ValueError("JAX precision/device allocation mismatch")
        report["library_source_sha256"] = {}
        for module in (mcmc_module, hmc_module):
            source = Path(module.__file__)
            report["library_source_sha256"][str(source.relative_to(ROOT))] = digest(source)
            shutil.copy2(source, out / source.name)
        keys = jax.random.split(jax.random.PRNGKey(spec["seed"]), 4)
        key = keys if layout == "pmap" else keys[chain_id]
        report["initial_keys"] = np.asarray(keys if layout == "pmap" else keys[chain_id:chain_id+1]).tolist()
        base = json.loads(BASE_CONFIG.read_text())
        t = time.monotonic()
        if stage == "control":
            def model():
                numpyro.sample("x", dist.Normal(jnp.zeros(2), jnp.ones(2)).to_event(1))
            initial = {"x": jnp.array([.3, -.7])}
            report["preflight"] = {"passed": True, "kind": "known_standard_normal_target"}
        else:
            from gw_multimode_likelihood import load_multimode
            from gw_multimode_reparameterization import make_reparameterized
            from ringdown import model as rm, qnms
            for module in (rm, qnms):
                source = Path(module.__file__)
                report["library_source_sha256"][str(source.relative_to(ROOT))] = digest(source)
                shutil.copy2(source, out / source.name)
            reference = load_multimode(config["model"], config["start_M"])
            calculation = make_reparameterized(reference)
            report["provenance"] = reference["provenance"]
            report["preflight"], rows = preflight(reference, calculation, base)
            save_json(out / "fixed_points.json", rows)
            model = calculation["model"]
            initial = calculation["parameters"](jnp.array(config["physical_initial_value"]))
        report["timings"]["preflight"] = time.monotonic() - t
        report["initial_parameters"] = {k: np.asarray(v).tolist() for k, v in initial.items()}
        save()
        if not report["preflight"]["passed"]:
            raise ValueError("Physical likelihood/prior preflight failed")
        kernel = NUTS(model, init_strategy=init_to_value(values=initial), dense_mass=base["dense_mass"],
                      target_accept_prob=base["target_accept_prob"], max_tree_depth=base["max_tree_depth"])
        sampler = MCMC(kernel, num_chains=count, chain_method="parallel", num_warmup=spec["warmup"],
                       num_samples=spec["chunk"], progress_bar=False)
        report["stage"] = "warmup"
        save()
        t = time.monotonic()
        sampler.warmup(key)
        jax.block_until_ready(sampler.last_state)
        report["timings"]["warmup_including_compilation"] = time.monotonic() - t
        report["adapted_step_size"] = np.asarray(sampler.post_warmup_state.adapt_state.step_size).tolist()
        report["stage"] = "sampling"
        save()
        print(f"{task} chain {chain_id}: warmup complete", flush=True)
        samples, stats = [], []
        t = time.monotonic()
        for _ in range(spec["draws"] // spec["chunk"]):
            sampler.run(sampler.post_warmup_state.rng_key,
                        extra_fields=("num_steps", "accept_prob", "potential_energy"))
            jax.block_until_ready(sampler.last_state)
            samples.append({k: np.asarray(v) for k, v in sampler.get_samples(group_by_chain=True).items()})
            stats.append({k: np.asarray(v) for k, v in sampler.get_extra_fields(group_by_chain=True).items()})
            sampler.post_warmup_state = sampler.last_state
            joined = {k: np.concatenate([s[k] for s in samples], axis=1) for k in samples[0]}
            extra = {k: np.concatenate([s[k] for s in stats], axis=1) for k in stats[0]}
            np.savez(out / "samples.npz", **joined)
            np.savez(out / "sample_stats.npz", **extra)
            report["saved_draws_per_chain"] = joined[next(iter(joined))].shape[1]
            report["timings"]["sampling"] = time.monotonic() - t
            final_keys = np.asarray(sampler.last_state.rng_key).reshape(count, 2)
            report["final_keys"] = final_keys.tolist()
            save()
            print(f"{task} chain {chain_id}: saved {report['saved_draws_per_chain']}", flush=True)
        report["artifact_sha256"] = {p.name: digest(p) for p in (out / "samples.npz", out / "sample_stats.npz")}
        report.update(status="COMPLETED", stage="finished")
        save()
    except BaseException as error:
        report.update(status="STOPPED" if isinstance(error, TimeoutError) else "FAILED", error=str(error),
                      traceback=traceback.format_exc())
        save()
        raise
    finally:
        signal.alarm(0)


def combine(root, task, config):
    import numpy as np
    layout = task.split("_")[1]
    paths = [root / task / "all_chains"] if layout == "pmap" else [root / task / f"chain_{i}" for i in range(4)]
    reports = [json.loads((path / "summary.json").read_text()) for path in paths]
    expected_draws = config[task.split("_")[0]]["draws"]
    for report in reports:
        if report["status"] != "COMPLETED" or report["saved_draws_per_chain"] != expected_draws or not report["preflight"]["passed"]:
            raise ValueError("Incomplete or invalid worker cannot be aggregated")
        for key in ("versions", "library_source_sha256", "initial_parameters"):
            if report[key] != reports[0][key]:
                raise ValueError(f"Mismatched chain dependency: {key}")
    collections = []
    for filename in ("samples.npz", "sample_stats.npz"):
        entries = []
        for path, report in zip(paths, reports):
            if digest(path / filename) != report["artifact_sha256"][filename]:
                raise ValueError("Worker artifact hash mismatch")
            with np.load(path / filename, allow_pickle=False) as data:
                entries.append({k: data[k] for k in data.files})
        if any(set(entry) != set(entries[0]) for entry in entries):
            raise ValueError("Mismatched chain sites")
        merged = {k: np.concatenate([entry[k] for entry in entries], axis=0) for k in entries[0]}
        if any(v.shape[:2] != (4, expected_draws) or not np.isfinite(v).all() for v in merged.values()):
            raise ValueError("Unexpected chain/draw shape or nonfinite sample")
        np.savez(root / task / filename, **merged)
        collections.append(merged)
    return reports, *collections


def control_check(left, right, atol):
    import numpy as np
    left_reports, left_samples, left_stats = left
    right_reports, right_samples, right_stats = right
    if set(left_samples) != set(right_samples) or set(left_stats) != set(right_stats):
        raise ValueError("Layout sites differ")
    error = max(float(np.max(np.abs(left_samples[k] - right_samples[k]))) for k in left_samples)
    keys_match = all(left_reports[0][key] == [item for r in right_reports for item in r[key]]
                     for key in ("initial_keys", "final_keys"))
    discrete_match = all(np.array_equal(left_stats[k], right_stats[k]) for k in ("num_steps", "diverging"))
    dependencies_match = all(left_reports[0][key] == right_reports[0][key]
                             for key in ("versions", "library_source_sha256", "initial_parameters"))
    return {"passed": bool(np.isfinite(error) and error <= atol and keys_match and discrete_match and dependencies_match),
            "sample_max_abs_error": error, "keys_match": keys_match, "discrete_stats_match": discrete_match,
            "dependencies_match": dependencies_match, "atol": atol}


def diagnostic_summary(samples, extra, gate):
    import numpy as np
    expected = {"f", "g", "g_latent", "g_unit", "a_scale"}
    if set(samples) != expected:
        raise ValueError("Physical or latent diagnostic missing")
    import arviz as az
    summary = az.summary(az.from_dict(posterior=samples), round_to="none")
    finite = bool(np.isfinite(summary[["r_hat", "ess_bulk", "ess_tail"]]).all().all())
    values = {"rhat_max": float(summary.r_hat.max()), "ess_bulk_min": float(summary.ess_bulk.min()),
              "ess_tail_min": float(summary.ess_tail.min()), "divergences": int(extra["diverging"].sum()),
              "mean_steps_per_chain": extra["num_steps"].mean(axis=1).tolist(),
              "mean_acceptance_per_chain": extra["accept_prob"].mean(axis=1).tolist(),
              "tree_limit_fraction": float(np.mean(extra["num_steps"] >= 2**9 - 1))}
    passed = bool(finite and values["rhat_max"] <= gate["rhat_max"]
                  and values["ess_bulk_min"] >= gate["ess_bulk_min"] and values["ess_tail_min"] >= gate["ess_tail_min"]
                  and values["divergences"] == gate["divergences"])
    for key in ("rhat_max", "ess_bulk_min", "ess_tail_min"):
        if not np.isfinite(values[key]):
            values[key] = None
    return summary, dict(values, passed=passed, all_parameter_diagnostics_finite=finite)


def forecast_worker(report, pilot, target):
    timing = report["timings"]
    overhead = max(0., report["wall_seconds"] - sum(timing.values()))
    return (overhead + timing["preflight"]
            + timing["warmup_including_compilation"] * target["warmup"] / pilot["warmup"]
            + timing["sampling"] * target["draws"] / pilot["draws"])


def terminate(processes, grace):
    for process in processes:
        if process.poll() is None:
            try:
                os.killpg(process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
    deadline = time.monotonic() + grace
    for process in processes:
        try:
            process.wait(timeout=max(.01, deadline - time.monotonic()))
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()


def execute():
    config = json.loads(CONFIG.read_text())
    topology = validate_config(config)
    thread_limits()
    out = BASE / datetime.now(timezone.utc).strftime("multimode_layout_v1_%Y%m%dT%H%M%S%fZ")
    with (BASE / "multimode_layout_benchmark_v1.lock").open("x") as stream:
        json.dump({"path": str(out.relative_to(ROOT)), "pid": os.getpid(),
                   "purpose": "Permanent one-shot benchmark record; not a live-process signal"}, stream)
    out.mkdir(exist_ok=False)
    manifest = {"config": config, "source_sha256": {str(p.relative_to(ROOT)): digest(p) for p in SOURCES},
                "physical_cpu_topology": topology, "created_utc": datetime.now(timezone.utc).isoformat()}
    save_json(out / "manifest.json", manifest)
    for source in SOURCES:
        destination = out / "source_snapshot" / source.relative_to(ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    tasks = [f"{stage}_{layout}" for stage in ("control", "pilot") for layout in config["layout_order"]]
    report = {"status": "RUNNING", "tasks": {name: {"status": "NOT_RUN"} for name in tasks},
              "manifest_sha256": digest(out / "manifest.json"), "notes": config["notes"]}
    started = time.monotonic()
    active = []

    def save():
        report["wall_seconds"] = time.monotonic() - started
        save_json(out / "summary.json", report)

    def stop(signum, frame):
        raise TimeoutError(f"Batch interrupted by signal {signum}")

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGALRM, stop)
    signal.alarm(config["batch_seconds_limit"])
    save()
    print(f"Benchmark: {out.relative_to(ROOT)}", flush=True)
    combined = {}
    try:
        for task in tasks:
            stage, layout = task.split("_")
            if stage == "pilot" and not report["control_equivalence"]["passed"]:
                raise ValueError("Synthetic layout equivalence gate failed; no real pilots")
            validate_config(config)
            row = report["tasks"][task]
            row.update(status="RUNNING", workers=[])
            begin = time.monotonic()
            active, streams = [], []
            print(f"Starting {task}", flush=True)
            try:
                for chain in ([-1] if layout == "pmap" else range(4)):
                    log = out / f"{task}_chain{chain}.log"
                    stream = log.open("x")
                    streams.append(stream)
                    command = [str(ROOT / ".tools/ringdown/bin/python"), str(Path(__file__)),
                               "--worker-root", str(out), "--task", task, "--chain-id", str(chain)]
                    process = subprocess.Popen(command, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
                    active.append(process)
                    row["workers"].append({"pid": process.pid, "chain_id": chain, "command": command, "log": str(log.relative_to(ROOT))})
                    save()
                while any(process.poll() is None for process in active):
                    if time.monotonic() - begin > config[stage]["seconds_limit"]:
                        raise TimeoutError(f"{task} wall-time limit reached")
                    if any(process.poll() not in (None, 0) for process in active):
                        raise RuntimeError(f"{task} worker failed")
                    time.sleep(.5)
                if any(process.returncode != 0 for process in active):
                    raise RuntimeError(f"{task} worker failed")
            finally:
                terminate(active, config["termination_grace_seconds"])
                for process, entry in zip(active, row["workers"]):
                    entry["exit_code"] = process.returncode
                for stream in streams:
                    stream.close()
                row["execution_wall_seconds"] = time.monotonic() - begin
                save()
            combined[task] = combine(out, task, config)
            workers, samples, extra = combined[task]
            row.update(status="COMPLETED", worker_cpu_seconds=sum(r["cpu_seconds"] for r in workers),
                       sum_worker_peak_rss_kib=sum(r["peak_rss_kib"] for r in workers))
            if task == "control_processes":
                report["control_equivalence"] = control_check(combined["control_pmap"], combined[task], config["control_sample_atol"])
            if stage == "pilot":
                base = json.loads(BASE_CONFIG.read_text())
                diagnostics, row["diagnostics"] = diagnostic_summary(samples, extra, base["sampling_gate"])
                diagnostics.to_csv(out / task / "parameter_diagnostics.csv")
                row["forecast_worker_seconds"] = [forecast_worker(r, config["pilot"], config["forecast_only"]) for r in workers]
                # Workers run concurrently; the slowest worker controls layout completion.
                launch_overhead = max(0., row["execution_wall_seconds"] - max(r["wall_seconds"] for r in workers))
                row["forecast_layout_seconds"] = launch_overhead + max(row["forecast_worker_seconds"])
                row["forecast_below_1800s"] = row["forecast_layout_seconds"] < config["forecast_only"]["seconds_limit"]
                effective = min(row["diagnostics"][k] or 0 for k in ("ess_bulk_min", "ess_tail_min"))
                row["min_ess_per_execution_hour"] = effective / row["execution_wall_seconds"] * 3600
                row["raw_draws_per_execution_second"] = 4 * config["pilot"]["draws"] / row["execution_wall_seconds"]
            row["assessment_wall_seconds"] = time.monotonic() - begin - row["execution_wall_seconds"]
            row["aggregate_artifact_sha256"] = {p.name: digest(p) for p in (out / task).glob("*") if p.is_file()}
            save()
            print(f"Completed {task}: {json.dumps(row.get('diagnostics', {}))}", flush=True)
        left, right = report["tasks"]["pilot_pmap"], report["tasks"]["pilot_processes"]
        report["paired_pilot_comparison"] = {
            "execution_speedup_pmap_over_processes": left["execution_wall_seconds"] / right["execution_wall_seconds"],
            "min_ess_per_hour_ratio_processes_over_pmap": right["min_ess_per_execution_hour"] / left["min_ess_per_execution_hour"] if left["min_ess_per_execution_hour"] else None,
            "real_trajectory_diagnostic_not_equivalence_gate": control_check(combined["pilot_pmap"], combined["pilot_processes"], config["control_sample_atol"]),
            "long_fits": "NOT_AUTHORIZED_IN_THIS_BENCHMARK", "independent_seed_pairs": 0}
        report["status"] = "COMPLETED_BOUNDED_BENCHMARK"
        save()
        print(json.dumps({"output": str(out), "control": report["control_equivalence"],
                          "comparison": report["paired_pilot_comparison"]}, indent=2), flush=True)
    except BaseException as error:
        signal.alarm(0)
        terminate(active, config["termination_grace_seconds"])
        for row in report["tasks"].values():
            if row["status"] == "RUNNING":
                row["status"] = "STOPPED" if isinstance(error, TimeoutError) else "FAILED"
        report.update(status="STOPPED" if isinstance(error, TimeoutError) else "FAILED", error=str(error), traceback=traceback.format_exc())
        save()
        raise
    finally:
        signal.alarm(0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--worker-root", type=Path)
    parser.add_argument("--task")
    parser.add_argument("--chain-id", type=int, default=-1)
    args = parser.parse_args()
    if args.worker_root:
        root = args.worker_root.resolve()
        if args.execute or not root.is_relative_to(BASE) or not args.task:
            parser.error("Invalid internal worker invocation")
        worker(root, args.task, args.chain_id)
    elif args.execute:
        execute()
    else:
        config = json.loads(CONFIG.read_text())
        topology = validate_config(config)
        print(json.dumps({"status": "VERIFIED_CONFIGURATION_ONLY", "config_sha256": digest(CONFIG),
                          "physical_cpu_topology": topology, "config": config}, indent=2))


if __name__ == "__main__":
    main()
