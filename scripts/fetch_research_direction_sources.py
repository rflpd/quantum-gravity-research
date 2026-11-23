#!/usr/bin/env python3
"""Fetch the approved, versioned selection reading set using the local helper."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil

from geometry_bridge_benchmark import ROOT, digest, source_records

CONFIG = ROOT / "config/discovery_research_direction_sources_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/research-direction-v1"
OUT = ROOT / "data/derived/research-direction-v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    for name, expected in (
        ("docs/research_direction_plan_20260920.md", config["plan_sha256"]),
        ("scripts/geometry_bridge_benchmark.py", config["helper_sha256"]),
    ):
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")
    if sum(x["maximum_bytes"] for x in config["sources"]) > config["resources"]["new_stored_source_bytes_max"]:
        raise ValueError("Source reservations exceed the approved limit")
    records = source_records(config, fetch=args.fetch, raw=RAW)
    payload_bytes = sum(item["bytes"] for item in records)
    receipt_bytes = sum(p.stat().st_size for p in RAW.glob("*.receipt.json"))
    total = payload_bytes + receipt_bytes
    if (receipt_bytes > config["resources"]["additional_metadata_reserve_bytes"]
            or total > config["resources"]["source_bytes_including_receipts_max"]):
        raise ValueError("Retained acquisition exceeds envelope")
    created = datetime.now(timezone.utc)
    report = {
        "created_utc": created.isoformat(), "classification": "SOURCES_NOT_OBSERVATIONS",
        "config_sha256": digest(CONFIG.read_bytes()),
        "script_sha256": digest(Path(__file__).read_bytes()), "sources": records,
        "pdf_bytes": payload_bytes, "receipt_bytes": receipt_bytes,
        "new_retained_acquisition_bytes": total,
        "cumulative_counted_acquisition_bytes": config["resources"]["previous_counted_acquisition_bytes"] + total,
        "free_bytes_after": shutil.disk_usage(ROOT).free,
        "limitation": "Local byte hashes do not attest scientific correctness or publisher identity",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
    with path.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps({"report": str(path), "verified_sources": len(records),
                      "new_retained_bytes": total, "cumulative_counted_bytes": report["cumulative_counted_acquisition_bytes"]}, indent=2))


if __name__ == "__main__":
    main()
