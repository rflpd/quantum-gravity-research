#!/usr/bin/env python3
"""Acquire or offline-verify the approved seven-paper mediation reading set."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import re
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT / "config/discovery_mediation_prior_art_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/mediation-prior-art-v1"
OUTPUT = ROOT / "data/derived/mediation-prior-art-v1"


def validate_config(config, free_bytes):
    resources = config["resources"]
    if resources["selected_papers_max"] != 7 or len(config["sources"]) != 7:
        raise ValueError("Frozen audit requires the seven selected sources")
    if type(resources["http_concurrency"]) is not int or resources["http_concurrency"] != 1:
        raise ValueError("Only serial source acquisition is permitted")
    if any(resources[key] is not False for key in ("science_runs", "paid_services", "automatic_deletion")):
        raise ValueError("This manifest authorizes reading, not science or paid work")
    ceilings = {"new_stored_source_bytes_max": 15_000_000,
                "additional_metadata_reserve_bytes": 1_000_000,
                "source_bytes_including_receipts_max": 16_000_000}
    for key, ceiling in ceilings.items():
        value = resources[key]
        if type(value) is not int or not 0 < value <= ceiling:
            raise ValueError("Invalid frozen resource ceiling")
    if resources["previous_counted_acquisition_bytes"] != 2_133_035_838:
        raise ValueError("Pre-batch acquisition count changed")
    if resources["new_stored_source_bytes_max"] + resources["additional_metadata_reserve_bytes"] > resources["source_bytes_including_receipts_max"]:
        raise ValueError("PDF and receipt reservations exceed total envelope")
    check_budget(config, free_bytes-resources["additional_metadata_reserve_bytes"])
    names, versions = set(), set()
    for item in config["sources"]:
        name, version = item["name"], item["arxiv_version"]
        if not re.fullmatch(r"[a-z0-9_][a-z0-9_.]*\.pdf", name) or name in names:
            raise ValueError("Unique local PDF names required")
        if not re.fullmatch(r"(?:\d{4}\.\d{4,5}|quant-ph/\d{7})v[1-9]\d*", version) or version in versions:
            raise ValueError("Unique pinned modern or legacy arXiv versions required")
        if item["url"] != f"https://arxiv.org/pdf/{version}":
            raise ValueError("Version and primary source URL disagree")
        if type(item["maximum_bytes"]) is not int or not 0 < item["maximum_bytes"] <= resources["new_stored_source_bytes_max"]:
            raise ValueError("Invalid PDF reservation")
        names.add(name)
        versions.add(version)
    if sum(s["maximum_bytes"] for s in config["sources"]) > resources["new_stored_source_bytes_max"]:
        raise ValueError("Individual reservations exceed total PDF allowance")
    for name, expected in config["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-sources", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    validate_config(config, shutil.disk_usage(ROOT).free)
    retained_bytes(config, RAW)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / ".acquisition.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created = datetime.now(timezone.utc)
        report = {"created_utc": created.isoformat(), "status": "STARTED",
                  "fetch_requested": args.fetch_sources, "manifest_sha256": digest(CONFIG.read_bytes()),
                  "script_sha256": digest(Path(__file__).read_bytes()),
                  "source_helper_sha256": digest((ROOT / "scripts/geometry_bridge_benchmark.py").read_bytes())}
        started = time.monotonic()
        failure = None
        try:
            report["sources"] = source_records(config, fetch=args.fetch_sources, raw=RAW)
            report["status"] = "SOURCES_VERIFIED_NOT_SCIENCE"
        except Exception as error:
            failure = error
            report["status"] = "FAILED_PRESERVED"
            report["error"] = f"{type(error).__name__}: {error}"
        finally:
            pdf_bytes, receipt_bytes = retained_bytes(config, RAW)
            report.update(pdf_bytes=pdf_bytes, receipt_bytes=receipt_bytes,
                source_bytes_including_receipts=pdf_bytes+receipt_bytes,
                cumulative_counted_acquisition_bytes=2_133_035_838+pdf_bytes+receipt_bytes,
                acquisition_or_verification_seconds=time.monotonic()-started,
                free_bytes_after=shutil.disk_usage(ROOT).free,
                limitation="Local byte identity, not scientific correctness or publisher attestation; no observation or science run")
            path = OUTPUT / f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
            with path.open("x") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
            print(json.dumps({"report": str(path), "status": report["status"],
                "verified_sources": len(report.get("sources", [])),
                "retained_source_bytes": pdf_bytes+receipt_bytes,
                "cumulative_counted_acquisition_bytes": report["cumulative_counted_acquisition_bytes"]}, indent=2))
        if failure:
            raise failure


if __name__ == "__main__":
    main()
