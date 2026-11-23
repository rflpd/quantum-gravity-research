#!/usr/bin/env python3
"""Record the frozen pilot cost gate without launching or accepting any new fit."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/"data/derived/gw250114-reference"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pilot",type=Path)
    args = parser.parse_args()
    pilot_path = args.pilot.resolve()
    if not pilot_path.is_relative_to(BASE):
        parser.error("Pilot must be local reference evidence")
    summary_path = pilot_path/"summary.json"
    pilot = json.loads(summary_path.read_text())
    repair_path = ROOT/"config/gw250114_multimode_repair_v1.json"
    repair = json.loads(repair_path.read_text())
    if (pilot["status"] != "COMPLETED" or pilot["phase"] != "pilot"
            or pilot["config"]["repair"] != repair or not pilot["preflight"]["passed"]
            or pilot["model"] != repair["model"] or pilot["start_M"] != repair["start_M"]
            or pilot["seed"] != repair["pilot_seed"] or pilot["verify_only"]):
        raise ValueError("Pilot provenance/completion gate failed")
    if (digest(ROOT/"config/gw250114_multimode_v1.json") != repair["base_comparison_sha256"]
            or digest(ROOT/"data/index/gw250114_multimode_inputs_v1.json") != repair["input_manifest_sha256"]):
        raise ValueError("Frozen baseline changed")
    verified = {}
    for name, sha in pilot["sample_artifact_sha256"].items():
        if digest(pilot_path/name) != sha:
            raise ValueError("Pilot sample artifact changed")
        verified[name] = sha
    for source, sha in pilot["source_sha256"].items():
        name = Path(source).name
        if digest(pilot_path/name) != sha:
            raise ValueError("Pilot source snapshot changed")
        verified[name] = sha
    timing = pilot["timings"]
    forecast = (timing["preflight"]
        + timing["warmup_including_compilation"]*repair["validation"]["warmup"]/repair["pilot"]["warmup"]
        + timing["sampling"]*repair["validation"]["draws"]/repair["pilot"]["draws"])
    affordable = forecast < repair["validation"]["seconds_limit"]
    import numpy as np
    with np.load(pilot_path/"sample_stats.npz",allow_pickle=False) as stats:
        chain_stats = {"mean_steps":stats["num_steps"].mean(axis=1).tolist(),
                       "mean_acceptance":stats["accept_prob"].mean(axis=1).tolist()}
    out = BASE/datetime.now(timezone.utc).strftime("multimode_repair_assessment_%Y%m%dT%H%M%S%fZ")
    out.mkdir(exist_ok=False)
    report = {"status":"ASSESSED","pilot_path":str(pilot_path.relative_to(ROOT)),
        "pilot_summary_sha256":digest(summary_path),"repair_config_sha256":digest(repair_path),
        "verified_pilot_artifacts":verified,"pilot_sampling_gate_passed":pilot["sampling_gate_passed"],
        "diagnostics":pilot["diagnostics"],"chain_stats":chain_stats,"timings":timing,
        "pilot_wall_seconds":pilot["wall_seconds"],"pilot_cpu_seconds":pilot["cpu_seconds"],
        "conservative_validation_forecast_seconds":forecast,
        "validation_seconds_limit":repair["validation"]["seconds_limit"],
        "cost_gate_passed":affordable,
        "validation_jobs":[{"seed":seed,"model":repair["model"],"start_M":repair["start_M"],
            "status":"ELIGIBLE_NOT_LAUNCHED" if affordable else "NOT_RUN_COST_GATE"} for seed in repair["seeds"]],
        "limitations":["Forecast is conservative extrapolation, not a measured long-run duration",
            "Pilot is not accepted as a measurement; zero divergences alone is insufficient",
            "One seed is not a controlled benchmark of all possible sampler configurations",
            "No conclusion about the presence or absence of a second physical mode",
            "Frozen budget/gates unchanged; no automatic retries or replacement seeds"]}
    (out/Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    report["script_sha256"] = digest(Path(__file__))
    (out/"summary.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(out),"forecast_seconds":forecast,"cost_gate_passed":affordable,
                      "validation_jobs":report["validation_jobs"]},indent=2))


if __name__ == "__main__":
    main()
