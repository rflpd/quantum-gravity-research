#!/usr/bin/env python3
"""Retain the bounded validation reading set with the existing source helper."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil

from geometry_bridge_benchmark import ROOT, digest, source_records

CONFIG = ROOT / "config/discovery_collapse_validation_sources_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/collapse-validation-v1"
OUT = ROOT / "data/derived/collapse-validation-v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    for name, key in (("docs/collapse_inference_validation_next_gate_20260921.md", "plan_sha256"),
                      ("scripts/geometry_bridge_benchmark.py", "helper_sha256")):
        if digest((ROOT/name).read_bytes()) != config[key]:
            raise ValueError(f"Frozen dependency changed: {name}")
    limits = config["resources"]
    if len(config["sources"]) > 4 or sum(s["maximum_bytes"] for s in config["sources"]) > limits["new_stored_source_bytes_max"]:
        raise ValueError("Reading set exceeds reservation")
    records = source_records(config, fetch=args.fetch, raw=RAW)
    pdf_bytes = sum(s["bytes"] for s in records)
    receipt_bytes = sum(p.stat().st_size for p in RAW.glob("*.receipt.json"))
    total = pdf_bytes+receipt_bytes
    if (receipt_bytes > limits["additional_metadata_reserve_bytes"]
            or total > limits["source_bytes_including_receipts_max"]):
        raise ValueError("Source/support cap exceeded")
    created = datetime.now(timezone.utc)
    report = {"created_utc": created.isoformat(), "classification": "PRIMARY_PAPERS_NOT_OBSERVATIONS",
              "config_sha256": digest(CONFIG.read_bytes()), "script_sha256": digest(Path(__file__).read_bytes()),
              "sources": records, "pdf_bytes": pdf_bytes, "receipt_bytes": receipt_bytes,
              "new_retained_acquisition_bytes": total,
              "cumulative_counted_acquisition_bytes": limits["previous_counted_acquisition_bytes"]+total,
              "free_bytes_after": shutil.disk_usage(ROOT).free,
              "integrity_limit": "Local content hashes are not publisher attestation or scientific validation"}
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT/f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
    with path.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps(dict(report= str(path), verified_sources=len(records), new_retained_bytes=total,
                          cumulative_counted_bytes=report["cumulative_counted_acquisition_bytes"]), indent=2))


if __name__ == "__main__":
    main()
