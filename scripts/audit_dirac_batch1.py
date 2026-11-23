#!/usr/bin/env python3
"""Fetch or offline-verify the approved matter-matching sources; no science runs."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT / "config/discovery_dirac_batch1_v1.json"
CONTRACT = ROOT / "docs/dirac_batch1_contract_20260918.md"
MANIFEST_HASH = "637e418d56189a3e2abd846c96d0c60918fdfa0a3fe93ebc32abdbfc2d7d8617"
CONTRACT_HASH = "80c3b1020bb3f6e2d60ac869260af2f869f56006f551cc5343e150194565144e"
RAW = ROOT / "data/raw/physics-bridge-references/dirac-batch1-v1"
OUTPUT = ROOT / "data/derived/dirac-batch1-v1"


def validate_inputs(payload, free_bytes):
    if digest(payload) != MANIFEST_HASH or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError("Frozen manifest or execution contract changed")
    config = json.loads(payload)
    check_budget(config, free_bytes - config["resources"]["additional_metadata_reserve_bytes"])
    for name, expected in config["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")
    return config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-sources", action="store_true")
    args = parser.parse_args()
    config = validate_inputs(CONFIG.read_bytes(), shutil.disk_usage(ROOT).free)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / ".acquisition.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        retained_bytes(config, RAW)
        created = datetime.now(timezone.utc)
        report = {"created_utc": created.isoformat(), "fetch_requested": args.fetch_sources,
                  "manifest_sha256": MANIFEST_HASH, "contract_sha256": CONTRACT_HASH,
                  "script_sha256": digest(Path(__file__).read_bytes()),
                  "verified_dependencies": config["dependencies"], "status": "STARTED"}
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
                source_bytes_including_receipts=pdf_bytes + receipt_bytes,
                cumulative_counted_acquisition_bytes=(
                    config["resources"]["previous_counted_acquisition_bytes"] + pdf_bytes + receipt_bytes),
                acquisition_or_verification_seconds=time.monotonic() - started,
                free_bytes_after=shutil.disk_usage(ROOT).free,
                limitation="Local byte identity, not publisher attestation; no numerical science run")
            path = OUTPUT / f"sources_{created.strftime('%Y%m%dT%H%M%S%fZ')}.json"
            with path.open("x") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
            print(json.dumps({"report": str(path), "status": report["status"],
                "verified_sources": len(report.get("sources", [])),
                "retained_source_bytes": pdf_bytes + receipt_bytes,
                "cumulative_counted_acquisition_bytes": report["cumulative_counted_acquisition_bytes"]}, indent=2))
        if failure:
            raise failure


if __name__ == "__main__":
    main()
