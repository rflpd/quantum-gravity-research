#!/usr/bin/env python3
"""Check source identity and preserve the bounded, source-only closure batch."""

from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import io
import json
from pathlib import Path
import shutil
import sys
import tarfile
import time

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT/"data/index/collapse_validation_audit_v1.json"
RAW = ROOT/"data/raw/physics-bridge-references/collapse-validation-v1"
DERIVED = ROOT/"data/derived/collapse-validation-v1"
OUT = ROOT/"data/verification"
MIB = 1024**2
DISK_FLOOR = 100*1024**3


def read_json(path):
    return json.loads(Path(path).read_text())


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def relative(path):
    return str(Path(path).relative_to(ROOT))


def write_json(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")


def main():
    start = time.monotonic()
    ledger = read_json(INDEX)
    require(ledger["decision"] == "ALREADY_COVERED_CLOSE_DISCOVERY_BRANCH", "Wrong branch decision")
    require(ledger["new_synthetic_cases"] == ledger["new_numerical_science_runs"] == 0,
            "Source-only closure scope changed")
    for name, expected in ledger["frozen_files"].items():
        require(digest(ROOT/name) == expected, f"Frozen dependency changed: {name}")
    acquired = read_json(ROOT/ledger["acquisition_report"])
    config_path = ROOT/"config/discovery_collapse_validation_sources_v1.json"
    fetch_path = ROOT/"scripts/fetch_collapse_validation_sources.py"
    config = read_json(config_path)
    require(digest(config_path) == acquired["config_sha256"], "Acquisition config changed")
    require(digest(fetch_path) == acquired["script_sha256"], "Acquisition script changed")
    source_rows = {row["path"]: row for row in acquired["sources"]}
    sources = ledger["new_sources"]+ledger["reused_sources"]
    require(len(ledger["new_sources"]) == len(source_rows) == 3, "Unexpected new reading set")
    receipt_paths = set()
    for source in sources:
        path = ROOT/source["path"]
        require(digest(path) == source["sha256"], f"PDF hash mismatch: {path}")
        with path.open("rb") as stream:
            require(stream.read(5) == b"%PDF-", f"Not a PDF: {path}")
        receipt_path = Path(str(path)+".receipt.json")
        receipt = read_json(receipt_path)
        require(receipt["sha256"] == source["sha256"] and receipt["url"] == source["url"]
                and receipt["bytes"] == path.stat().st_size, f"Receipt mismatch: {path}")
        if source["path"] in source_rows:
            row = source_rows[source["path"]]
            require(receipt == {k: v for k, v in row.items() if k != "path"}, "Acquisition row changed")
        receipt_paths.add(receipt_path)
    retained = sum(p.stat().st_size for p in RAW.iterdir() if p.is_file())
    require(retained == acquired["new_retained_acquisition_bytes"] == ledger["new_retained_acquisition_bytes"],
            "Retained-byte accounting mismatch")
    require(retained <= 25*MIB, "Source cap exceeded")
    require(config["resources"]["previous_counted_acquisition_bytes"]+retained
            == ledger["cumulative_counted_acquisition_bytes"] == acquired["cumulative_counted_acquisition_bytes"],
            "Cumulative-byte accounting mismatch")

    files = {INDEX, Path(__file__), config_path, fetch_path, ROOT/ledger["report"],
             ROOT/ledger["approval_record"], ROOT/"README.md", ROOT/"AGENT_HANDOFF.md",
             ROOT/"docs/RESEARCH_STATE.md", ROOT/"requirements.txt"}
    files.update(ROOT/name for name in ledger["frozen_files"])
    files.update(ROOT/s["path"] for s in sources)
    files.update(receipt_paths)
    files.update(p for p in DERIVED.rglob("*") if p.is_file())
    require(not any(p.is_symlink() for p in files), "Unexpected symlink in bounded bundle")
    non_raw = {p for p in files if not relative(p).startswith("data/raw/")}
    old_outputs = {p for p in OUT.glob("collapse_validation_*") if p.is_file()}
    generated_before = sum(p.stat().st_size for p in non_raw | old_outputs)
    reservation = sum(p.stat().st_size for p in files)+MIB
    require(generated_before+reservation <= 50*MIB, "Generated output reservation exceeds cap")
    require(shutil.disk_usage(ROOT).free >= DISK_FLOOR+reservation, "Disk reserve would be breached")

    created = datetime.now(timezone.utc)
    stamp = created.strftime("%Y%m%dT%H%M%S%fZ")
    verification = OUT/f"collapse_validation_verification_{stamp}.json"
    archive_path = OUT/f"collapse_validation_checkpoint_{stamp}.tar.gz"
    write_json(verification, {
        "created_utc": created.isoformat(), "decision": ledger["decision"],
        "frozen_files_verified": len(ledger["frozen_files"]), "pdfs_and_receipts_verified": len(sources),
        "new_retained_acquisition_bytes": retained,
        "cumulative_counted_acquisition_bytes": ledger["cumulative_counted_acquisition_bytes"],
        "ledger_sha256": digest(INDEX), "checkpoint_script_sha256": digest(__file__),
        "new_synthetic_cases": 0, "new_science_runs": 0, "science_test_suite_rerun": False,
        "python": sys.version, "source_helper_dependencies": {p: version(p) for p in ("numpy", "scipy")},
        "checkpoint_planned_path": relative(archive_path),
        "limitation": "Hash/receipt verification is not a new science test or peer review; see checkpoint receipt"
    })
    files.add(verification)
    manifest = {relative(p): {"bytes": p.stat().st_size, "sha256": digest(p)} for p in sorted(files)}
    payload = (json.dumps(manifest, indent=2)+"\n").encode()
    with archive_path.open("xb") as output:
        with tarfile.open(fileobj=output, mode="w:gz") as archive:
            for path in sorted(files):
                archive.add(path, arcname=relative(path), recursive=False)
            member = tarfile.TarInfo("MANIFEST.json")
            member.size = len(payload)
            archive.addfile(member, io.BytesIO(payload))
    with tarfile.open(archive_path, "r:gz") as archive:
        names = archive.getnames()
        require(len(names) == len(manifest)+1 and set(names) == set(manifest)|{"MANIFEST.json"},
                "Archive member set differs")
        require(archive.extractfile("MANIFEST.json").read() == payload, "Archive manifest differs")
        for name, expected in manifest.items():
            member = archive.getmember(name)
            require(member.isfile() and member.size == expected["bytes"], f"Archive member invalid: {name}")
            with archive.extractfile(member) as stream:
                require(hashlib.file_digest(stream, "sha256").hexdigest() == expected["sha256"],
                        f"Archive content mismatch: {name}")
    generated_after = sum(p.stat().st_size for p in non_raw)
    generated_after += sum(p.stat().st_size for p in OUT.glob("collapse_validation_*") if p.is_file())
    require(generated_after+MIB <= 50*MIB, "Generated output cap exceeded")
    free = shutil.disk_usage(ROOT).free
    require(free >= DISK_FLOOR+MIB, "Disk reserve breached")
    receipt = OUT/f"collapse_validation_checkpoint_{stamp}.json"
    result = {"archive": relative(archive_path), "archive_sha256": digest(archive_path),
              "archive_bytes": archive_path.stat().st_size, "payload_files_verified": len(manifest),
              "every_member_readback_verified": True, "verification_report": relative(verification),
              "generated_bytes_before_this_receipt_conservative": generated_after,
              "receipt_reservation_bytes": MIB, "free_bytes_before_this_receipt": free,
              "wall_seconds": time.monotonic()-start,
              "scope": "Source-only closure batch; earlier full-project backups still needed"}
    write_json(receipt, result)
    print(json.dumps(dict(result, receipt=relative(receipt)), indent=2))


if __name__ == "__main__":
    main()
