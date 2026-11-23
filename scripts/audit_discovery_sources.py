#!/usr/bin/env python3
"""Acquire/recheck a bounded versioned reading set; never run science fits."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil

from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT / "config/discovery_source_audit_v2.json"
RAW = ROOT / "data/raw/physics-bridge-references/discovery-audit-v1"
OUTPUT = ROOT / "data/derived/discovery-audit-v1"


def validate_config(config, free_bytes):
    resources = config["resources"]
    if resources["selected_papers_max"] != 12 or not 1 <= len(config["sources"]) <= 12:
        raise ValueError("Approved reading set permits at most 12 papers")
    if resources["http_concurrency"] != 1 or any(
        resources[key] is not False for key in ("science_runs", "paid_services", "automatic_deletion")
    ):
        raise ValueError("This manifest authorizes only serial source acquisition")
    for key in ("new_stored_source_bytes_max", "additional_metadata_reserve_bytes",
                "source_bytes_including_receipts_max", "previous_counted_acquisition_bytes"):
        if type(resources[key]) is not int or resources[key] <= 0:
            raise ValueError("Budgets must be positive integer bytes")
    total = resources["new_stored_source_bytes_max"] + resources["additional_metadata_reserve_bytes"]
    if total > resources["source_bytes_including_receipts_max"] or total > 40_000_000:
        raise ValueError("Source and receipt ceilings exceed the approved envelope")
    if resources["previous_counted_acquisition_bytes"] != 2_114_997_815:
        raise ValueError("Pre-batch counted acquisition changed; amend the manifest explicitly")
    check_budget(config, free_bytes - resources["additional_metadata_reserve_bytes"])
    names, versions = set(), set()
    for item in config["sources"]:
        name, version = item["name"], item["arxiv_version"]
        if not re.fullmatch(r"[a-z0-9_.]+\.pdf", name) or name in names:
            raise ValueError("Source paths must be unique local PDF filenames")
        if not re.fullmatch(r"\d{4}\.\d{4,5}v[1-9]\d*", version) or version in versions:
            raise ValueError("Sources must have unique explicit arXiv versions")
        if item["url"] != f"https://arxiv.org/pdf/{version}":
            raise ValueError("Source URL does not match the pinned version")
        if type(item["maximum_bytes"]) is not int or not 0 < item["maximum_bytes"] <= resources["new_stored_source_bytes_max"]:
            raise ValueError("Invalid individual PDF ceiling")
        names.add(name)
        versions.add(version)
    if sum(item["maximum_bytes"] for item in config["sources"]) > resources["new_stored_source_bytes_max"]:
        raise ValueError("Individual reservations exceed PDF budget")
    for name, expected in config["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")


def retained_bytes(config, raw=RAW):
    raw = Path(raw)
    expected = {item["name"] for item in config["sources"]}
    expected |= {name + ".receipt.json" for name in list(expected)}
    if raw.exists() and any(path.name not in expected or not path.is_file() or path.is_symlink()
                            for path in raw.iterdir()):
        raise ValueError("Unexpected source-cache member; inspect without deleting")
    pdf_bytes = sum(path.stat().st_size for path in raw.glob("*.pdf"))
    receipt_bytes = sum(path.stat().st_size for path in raw.glob("*.receipt.json"))
    resources = config["resources"]
    if (pdf_bytes > resources["new_stored_source_bytes_max"]
            or receipt_bytes > resources["additional_metadata_reserve_bytes"]
            or pdf_bytes + receipt_bytes > resources["source_bytes_including_receipts_max"]):
        raise ValueError("Retained source or receipt budget exceeded")
    return pdf_bytes, receipt_bytes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-sources", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    validate_config(config, shutil.disk_usage(ROOT).free)
    retained_bytes(config)
    records = source_records(config, fetch=args.fetch_sources, raw=RAW)
    pdf_bytes, receipt_bytes = retained_bytes(config)
    created = datetime.now(timezone.utc)
    report = {
        "created_utc": created.isoformat(), "status": "SOURCES_VERIFIED_NOT_SCIENCE",
        "manifest_sha256": digest(CONFIG.read_bytes()),
        "script_sha256": digest(Path(__file__).read_bytes()),
        "sources": records, "pdf_bytes": pdf_bytes, "receipt_bytes": receipt_bytes,
        "source_bytes_including_receipts": pdf_bytes + receipt_bytes,
        "cumulative_counted_acquisition_bytes": (
            config["resources"]["previous_counted_acquisition_bytes"] + pdf_bytes + receipt_bytes),
        "free_bytes_after": shutil.disk_usage(ROOT).free,
        "limitation": "Hashes establish local byte identity, not correctness or independent publisher attestation"
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
    with path.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps({"report": str(path), "verified_sources": len(records),
                      "retained_bytes": pdf_bytes + receipt_bytes,
                      "cumulative_counted_acquisition_bytes": report["cumulative_counted_acquisition_bytes"]}, indent=2))


if __name__ == "__main__":
    main()
