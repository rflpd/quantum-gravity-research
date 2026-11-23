#!/usr/bin/env python3
"""Acquire or verify the approved bounded primary reading set; no science runs."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess

from geometry_bridge_benchmark import ROOT, digest, source_records

CONFIG = ROOT / "config/unification_claim_sources_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/unification-claim-v1"
OUT = ROOT / "data/derived/unification-claim-v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    if digest((ROOT / "scripts/geometry_bridge_benchmark.py").read_bytes()) != "4c60374be74729367dae6d22e95ea1d6ae59cfd45955c56bfa50e2eed8799c27":
        raise ValueError("Source helper changed")
    plan = ROOT / "docs/unification_next_steps_plan_20260921.md"
    if digest(plan.read_bytes()) != config["plan_sha256"]:
        raise ValueError("Approved plan changed")
    if len(config["sources"]) > 6:
        raise ValueError("Reading-set cap exceeded")
    if shutil.disk_usage(ROOT).free < 100 * 1024**3 + 50 * 1024**2:
        raise ValueError("Disk reserve would be breached")
    cached = []
    for relative in config.get("cached_sources", []):
        path = ROOT / relative
        receipt = json.loads(path.with_suffix(path.suffix + ".receipt.json").read_text())
        payload = path.read_bytes()
        if digest(payload) != receipt["sha256"] or len(payload) != receipt["bytes"]:
            raise ValueError(f"Cached receipt mismatch: {relative}")
        cached.append({"path": relative, **receipt})
    records = source_records(config, fetch=args.fetch, raw=RAW)
    OUT.mkdir(parents=True, exist_ok=True)
    for record in records:
        path = ROOT / record["path"]
        target = OUT / (path.stem + ".txt")
        result = subprocess.run(["pdftotext", "-layout", str(path), str(target)],
                                capture_output=True, text=True, check=True)
        record["extraction_stderr"] = result.stderr
        record["text_path"] = str(target.relative_to(ROOT))
        record["text_sha256"] = digest(target.read_bytes())
    acquired = sum(p.stat().st_size for p in RAW.iterdir() if p.is_file())
    retained = acquired + sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())
    if retained + 1024**2 > config["resources"]["total_new_retained_bytes_max"]:
        raise ValueError("Retained material plus documentation reserve exceeds cap")
    duplicates = [{"retained_copy": record["path"], "cached_copy": old["path"],
                   "bytes": record["bytes"], "sha256": record["sha256"]}
                  for record in records for old in cached
                  if record["sha256"] == old["sha256"]]
    report = {"created_utc": datetime.now(timezone.utc).isoformat(),
              "classification": "SOURCE_INTEGRITY_NOT_SCIENCE_VALIDATION",
              "sources": records, "verified_cached_sources": cached,
              "redundant_downloads": duplicates,
              "new_acquisition_bytes": acquired,
              "cumulative_counted_acquisition_bytes": 2200823347 + acquired,
              "retained_source_and_derived_bytes_before_report": retained,
              "free_bytes": shutil.disk_usage(ROOT).free,
              "config_sha256": digest(CONFIG.read_bytes()),
              "script_sha256": digest(Path(__file__).read_bytes())}
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    target = OUT / f"sources_{stamp}.json"
    with target.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
