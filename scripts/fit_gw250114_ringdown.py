#!/usr/bin/env python3
"""Bounded real-strain development fit using the established ringdown likelihood."""

import argparse
from datetime import datetime, timezone
import importlib.metadata
import json
import os
from pathlib import Path
import resource
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config/gw250114_ringdown_development_v1.json")
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--cpus", required=True, help="Explicit comma-separated CPU affinity")
    parser.add_argument("--smoke", action="store_true", help="32 warmup/draw steps; never accepted as science")
    args = parser.parse_args()
    cpus = {int(value) for value in args.cpus.split(",")}
    if not cpus or not cpus.issubset(os.sched_getaffinity(0)) or len(cpus) > 32:
        raise ValueError("Invalid bounded CPU affinity")
    os.sched_setaffinity(0, cpus)
    config_path = ROOT / args.config
    config = json.loads(config_path.read_text())
    sampling = config["sampling"]
    if args.seed not in sampling["seeds"] or len(cpus) < sampling["chains_per_seed"]:
        raise ValueError("Seed or CPU allocation violates run configuration")
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS",
                "TF_NUM_INTRAOP_THREADS", "TF_NUM_INTEROP_THREADS"):
        os.environ[key] = "1"
    os.environ["JAX_ENABLE_X64"] = "true"
    os.environ["JAX_PLATFORMS"] = "cpu"
    os.environ["XLA_FLAGS"] = (f"--xla_force_host_platform_device_count={sampling['chains_per_seed']} "
                               "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
    os.environ["MPLBACKEND"] = "Agg"
    import arviz as az
    import jax
    import lal
    import numpy as np
    import ringdown as rd
    from gw_ringdown_inputs import read_strain_window, reference_sample, sha256

    started = time.monotonic()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / "data/derived/gw250114-ringdown" / f"{stamp}_seed{args.seed}{'_smoke' if args.smoke else ''}"
    output.mkdir(parents=True, exist_ok=False)
    archive = ROOT / "data/raw/physics-bridge-references/GW250114_data_release.tar.gz"
    if sha256(archive) != config["reference_bundle_sha256"]:
        raise ValueError("Reference archive integrity mismatch")
    ref, ref_hash = reference_sample(archive, config["reference_sample_member"])
    peak = ref["geocent_time"]
    target = peak + config["start_offset_final_mass_units"] * ref["final_mass"] * lal.MTSUN_SI
    fit = rd.Fit(modes=[tuple(mode) for mode in config["modes"]], strain_scale=1e-21)
    manifest_name = "gw250114_native_rate_manifest.json" if config["input_sampling_rate_hz"] == 16384 else "gw250114_pilot_manifest.json"
    manifest_path = ROOT / "data/index" / manifest_name
    manifest = json.loads(manifest_path.read_text())
    inputs = {}
    for product in manifest["products"]:
        if product["kind"] != "strain":
            continue
        path = ROOT / product["path"]
        if sha256(path) != product["sha256"]:
            raise ValueError("Strain file integrity mismatch")
        t, strain, flags = read_strain_window(path, peak + config["conditioning_window_seconds"][0],
            peak + config["conditioning_window_seconds"][1], config["input_sampling_rate_hz"])
        fit.add_data(strain, time=t, ifo=product["detector"])
        inputs[product["detector"]] = {"path": product["path"], "sha256": product["sha256"], **flags}
    if sorted(fit.ifos) != ["H1", "L1"]:
        raise ValueError("Expected two-detector fit")
    fit.set_target(target, ra=ref["ra"], dec=ref["dec"], psi=ref["psi"], duration=config["duration_seconds"])
    if config["input_sampling_rate_hz"] % config["output_sampling_rate_hz"]:
        raise ValueError("Nonintegral downsampling factor")
    fit.condition_data(ds=config["input_sampling_rate_hz"] // config["output_sampling_rate_hz"], **config["conditioning"])
    for ifo, data in fit.data.items():
        low, high = [peak + value for value in config["noise_window_seconds"]]
        noise = data[(data.index >= low) & (data.index < high)]
        if len(noise) < 8 * config["welch"]["nperseg"] or not np.isfinite(noise).all():
            raise ValueError("Insufficient contiguous finite off-source noise")
        fit.acfs[ifo] = noise.get_acf(f_min=config["psd_censor_hz"][0], f_max=config["psd_censor_hz"][1], **config["welch"])
        inputs[ifo]["noise_gps_seconds"] = [float(noise.index[0]), float(noise.index[-1])]
        inputs[ifo]["noise_samples"] = len(noise)
    fit.update_model(**config["model"])
    run = {"created_utc": datetime.now(timezone.utc).isoformat(), "config": config,
           "config_sha256": sha256(config_path), "protocol_sha256": sha256(ROOT / "config/physics_bridge_protocol_v1.json"),
           "script_sha256": sha256(Path(__file__)), "input_helper_sha256": sha256(ROOT / "scripts/gw_ringdown_inputs.py"),
           "reference_sample_sha256": ref_hash, "inputs": inputs, "manifest_sha256": sha256(manifest_path),
           "command": sys.argv, "seed": args.seed, "smoke": args.smoke, "pid": os.getpid(),
           "cpu_affinity": sorted(cpus), "jax_devices": [str(device) for device in jax.devices()],
           "jax_x64": bool(jax.config.x64_enabled), "geocenter_target_gps": target,
           "actual_analysis_start_gps": {ifo: float(data.index[0]) for ifo, data in fit.analysis_data.items()},
           "analysis_samples_per_detector": fit.n_analyze,
           "versions": {key: importlib.metadata.version(key) for key in ("ringdown", "jax", "jaxlib", "numpyro", "numpy", "scipy", "arviz", "lalsuite", "qnm")}}
    (output / "run_inputs.json").write_text(json.dumps(run, indent=2) + "\n")
    print(f"Fitting real strain: {output.relative_to(ROOT)}, {fit.n_analyze} samples/detector, {len(cpus)} CPU limit", flush=True)
    fit.run(prng=args.seed, num_chains=sampling["chains_per_seed"], chain_method="parallel",
            num_warmup=32 if args.smoke else sampling["warmup"], num_samples=32 if args.smoke else sampling["draws"],
            target_accept_prob=sampling["target_accept_prob"], max_tree_depth=sampling["max_tree_depth"],
            progress_bar=False, min_ess=None, predictive=True, store_h_det=True, store_h_det_mode=False)
    fit.result.to_netcdf(output / "posterior.nc")
    summary = az.summary(fit.result, kind="all", round_to="none")
    summary.to_csv(output / "parameter_diagnostics.csv")
    diagnostic = {"rhat_max": float(summary["r_hat"].max()), "bulk_ess_min": float(summary["ess_bulk"].min()),
                  "tail_ess_min": float(summary["ess_tail"].min()),
                  "divergences": int(fit.result.sample_stats["diverging"].sum())}
    protocol = json.loads((ROOT / "config/physics_bridge_protocol_v1.json").read_text())
    run.update({"sampling_diagnostics": diagnostic,
                "quantiles_05_50_95": {key: np.quantile(fit.result.posterior[key].values, [.05, .5, .95]).tolist()
                                       for key in ("m", "chi", "f", "g")},
                "wall_seconds": time.monotonic() - started, "cpu_seconds": time.process_time(),
                "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "posterior_sha256": sha256(output / "posterior.nc"),
                "published_reproduction_gate_passed": False,
                "interpretation": "Real-strain development estimate under a single-mode Kerr model; not a new black hole or independent test of GR."})
    # Retain all diagnostics; do not discard poorly mixing parameters to pass a gate.
    (output / "summary.json").write_text(json.dumps(run, indent=2, allow_nan=False) + "\n")
    print(json.dumps({"output": str(output), "diagnostics": diagnostic, "quantiles": run["quantiles_05_50_95"],
                      "wall_seconds": run["wall_seconds"], "cpu_seconds": run["cpu_seconds"]}, indent=2), flush=True)


if __name__ == "__main__":
    main()
