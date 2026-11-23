#!/usr/bin/env python3
"""Fetch/check the bounded gate's papers, or archive its completed evidence."""

import argparse
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import shutil
import tarfile
import time

from geometry_bridge_benchmark import ROOT, digest, source_records

CONFIG = ROOT/"config/discovery_black_hole_prediction_gate_v1.json"
RAW = ROOT/"data/raw/physics-bridge-references/black-hole-prediction-gate-v1"
OUT = ROOT/"data/derived/black-hole-prediction-gate-v1"
INDEX = ROOT/"data/index/black_hole_prediction_gate_v1.json"
VERIFY = ROOT/"data/verification"
MIB = 1024**2


def sha(path):
    return digest(Path(path).read_bytes())


def read(path):
    return json.loads(Path(path).read_text())


def save(path, obj):
    with Path(path).open("x") as stream:
        json.dump(obj, stream, indent=2, allow_nan=False)
        stream.write("\n")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--fetch", action="store_true")
    mode.add_argument("--checkpoint", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    config = read(CONFIG)
    require(sha(ROOT/"docs/black_hole_prediction_selection_plan_20260921.md") == config["plan_sha256"], "Plan changed")
    require(sha(ROOT/"scripts/geometry_bridge_benchmark.py") == config["helper_sha256"], "Helper changed")
    require(len(config["sources"]) <= 4, "Reading cap exceeded")
    require(sum(s["maximum_bytes"] for s in config["sources"]) <= config["resources"]["new_stored_source_bytes_max"],
            "Source reservations exceed cap")
    records = source_records(config, fetch=args.fetch, raw=RAW)
    total = sum(p.stat().st_size for p in RAW.iterdir() if p.is_file())
    require(total-sum(s["bytes"] for s in records) <= config["resources"]["additional_metadata_reserve_bytes"], "Metadata cap")
    require(total <= 25*MIB, "Acquisition cap")
    created = datetime.now(timezone.utc)
    stamp = created.strftime("%Y%m%dT%H%M%S%fZ")
    report = {"created_utc": created.isoformat(), "classification": "SOURCE_AUDIT_NOT_OBSERVATIONS",
              "config_sha256": sha(CONFIG), "script_sha256": sha(__file__), "sources": records,
              "new_retained_acquisition_bytes": total,
              "cumulative_counted_acquisition_bytes": config["resources"]["previous_counted_acquisition_bytes"]+total,
              "free_bytes_after": shutil.disk_usage(ROOT).free}
    OUT.mkdir(parents=True, exist_ok=True)
    source_path = OUT/f"sources_{stamp}.json"
    save(source_path, report)
    if not args.checkpoint:
        print(json.dumps(dict(report=str(source_path), retained=total,
                              cumulative=report["cumulative_counted_acquisition_bytes"]), indent=2))
        return
    ledger = read(INDEX)
    require(total == ledger["new_retained_acquisition_bytes"], "Ledger bytes differ")
    require(report["cumulative_counted_acquisition_bytes"] == ledger["cumulative_counted_acquisition_bytes"], "Cumulative differs")
    for name, expected in ledger["frozen_files"].items():
        require(sha(ROOT/name) == expected, f"Frozen hash differs: {name}")
    acquired = read(ROOT/ledger["acquisition_report"])
    require(acquired["sources"] == records and acquired["config_sha256"] == sha(CONFIG)
            and acquired["script_sha256"] == sha(__file__), "Acquisition report differs")
    files = {INDEX, CONFIG, Path(__file__), ROOT/ledger["report"], ROOT/ledger["approval_record"],
             ROOT/"README.md", ROOT/"AGENT_HANDOFF.md", ROOT/"docs/RESEARCH_STATE.md", ROOT/"requirements.txt"}
    files.update(ROOT/name for name in ledger["frozen_files"])
    for source in ledger["reused_sources"]:
        path = ROOT/source["path"]
        require(sha(path) == source["sha256"], f"Reused PDF differs: {path}")
        receipt_path = Path(str(path)+".receipt.json")
        receipt = read(receipt_path)
        require(receipt["sha256"] == source["sha256"] and receipt["bytes"] == path.stat().st_size,
                f"Reused receipt differs: {path}")
        files.update((path, receipt_path))
    for directory in (RAW, OUT):
        files.update(p for p in directory.rglob("*") if p.is_file())
    require(not any(p.is_symlink() for p in files), "Symlink outside archive scope")
    nonraw = {p for p in files if not p.is_relative_to(ROOT/"data/raw")}
    previous = {p for p in VERIFY.glob("black_hole_prediction_gate_*") if p.is_file()}
    size = sum(p.stat().st_size for p in files)
    generated = sum(p.stat().st_size for p in nonraw | previous)
    require(generated+size+MIB <= 50*MIB, "Generated reservation exceeds cap")
    require(shutil.disk_usage(ROOT).free >= 100*1024**3+size+MIB, "Disk reserve")
    manifest = {str(p.relative_to(ROOT)): {"sha256": sha(p), "bytes": p.stat().st_size} for p in sorted(files)}
    payload = (json.dumps(manifest, indent=2)+"\n").encode()
    archive_path = VERIFY/f"black_hole_prediction_gate_{stamp}.tar.gz"
    with archive_path.open("xb") as output:
        with tarfile.open(fileobj=output, mode="w:gz") as archive:
            for path in sorted(files):
                archive.add(path, arcname=str(path.relative_to(ROOT)), recursive=False)
            entry = tarfile.TarInfo("MANIFEST.json")
            entry.size = len(payload)
            archive.addfile(entry, io.BytesIO(payload))
    with tarfile.open(archive_path, "r:gz") as archive:
        names = archive.getnames()
        require(len(names) == len(manifest)+1 and set(names) == set(manifest)|{"MANIFEST.json"}, "Member set differs")
        require(archive.extractfile("MANIFEST.json").read() == payload, "Manifest differs")
        for name, expected in manifest.items():
            member = archive.getmember(name)
            require(member.isfile() and member.size == expected["bytes"], "Archive member invalid")
            require(digest(archive.extractfile(member).read()) == expected["sha256"], f"Readback differs: {name}")
    generated_after = generated+archive_path.stat().st_size
    require(generated_after+MIB <= 50*MIB and shutil.disk_usage(ROOT).free >= 100*1024**3+MIB, "Final cap/reserve")
    result = {"archive": str(archive_path.relative_to(ROOT)), "sha256": sha(archive_path),
              "archive_bytes": archive_path.stat().st_size, "payload_files_verified": len(manifest),
              "every_member_readback_verified": True, "new_pdfs_verified": len(records),
              "reused_pdfs_verified": len(ledger["reused_sources"]),
              "frozen_files_verified": len(ledger["frozen_files"]),
              "generated_bytes_conservative_before_receipt": generated_after,
              "receipt_reservation_bytes": MIB, "free_bytes_before_receipt": shutil.disk_usage(ROOT).free,
              "wall_seconds": time.monotonic()-start, "decision": ledger["decision"],
              "limit": "Local byte identity, not publisher attestation or scientific validation"}
    receipt = VERIFY/f"black_hole_prediction_gate_{stamp}.json"
    save(receipt, result)
    print(json.dumps(dict(result, receipt=str(receipt.relative_to(ROOT))), indent=2))


if __name__ == "__main__":
    main()
