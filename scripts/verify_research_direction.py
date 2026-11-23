#!/usr/bin/env python3
"""Verify the fixed selection evidence and archive only this bounded batch."""

from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import io
import json
import os
from pathlib import Path
import platform
import resource
import shutil
import subprocess
import sys
import tarfile
import time

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "data/index/research_direction_sources_v1.json"
OUT = ROOT / "data/verification"
DERIVED = ROOT / "data/derived/research-direction-v1"
RAW = ROOT / "data/raw/physics-bridge-references/research-direction-v1"
MIB = 1024**2
DISK_FLOOR = 100*1024**3


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, data):
    with Path(path).open("x") as stream:
        json.dump(data, stream, indent=2, allow_nan=False)
        stream.write("\n")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def relative(path):
    return str(Path(path).relative_to(ROOT))


def main():
    started = time.monotonic()
    ledger = read_json(INDEX)
    for name, expected in ledger["frozen_files"].items():
        require(digest(ROOT/name) == expected, f"Frozen file changed: {name}")
    primary, replay = (read_json(ROOT/ledger[key]) for key in ("primary", "replay"))
    require(primary["science"] == replay["science"], "Scientific replay differs")
    require(primary["science"]["C"]["empirical_replacement_bound"] is None,
            "Unexpected empirical bound")
    require(primary["science"]["C"]["new_physics"] is False, "Unexpected discovery label")
    for run in (primary, replay):
        require(run["script_sha256"] == digest(ROOT/"scripts/research_direction_feasibility.py"),
                "Run/code mismatch")
        require(run["config_sha256"] == digest(ROOT/"config/discovery_research_direction_feasibility_v1.json"),
                "Run/config mismatch")
        require(run["workers"] == run["actual_process_threads_after"] == 1,
                "Unexpected process/thread count")
    acquired = read_json(ROOT/ledger["source_report"])
    for name, key in (("config/discovery_research_direction_sources_v1.json", "config_sha256"),
                      ("scripts/fetch_research_direction_sources.py", "script_sha256")):
        require(acquired[key] == digest(ROOT/name), f"Acquisition dependency changed: {name}")
    source_rows = {row["path"]: row for row in acquired["sources"]}
    counts = {candidate: sum(candidate in s["candidates"] for s in ledger["sources"])
              for candidate in ("A", "B", "C")}
    require(len(ledger["sources"]) == 9 and max(counts.values()) <= 4, "Source scope exceeded")
    for source in ledger["sources"]:
        path = ROOT/source["path"]
        require(digest(path) == source["sha256"], f"Source hash failed: {path}")
        with path.open("rb") as stream:
            require(stream.read(5) == b"%PDF-", f"Not a PDF: {path}")
        if source["path"] in source_rows:
            row = source_rows[source["path"]]
            require(source["url"] == row["url"] and source["sha256"] == row["sha256"],
                    "Source ledger/acquisition mismatch")
            receipt = read_json(Path(str(path)+".receipt.json"))
            require(receipt == {k: v for k, v in row.items() if k != "path"},
                    f"Receipt differs: {path}")
            require(path.stat().st_size == row["bytes"], f"Source size differs: {path}")
    acquired_bytes = sum(path.stat().st_size for path in RAW.iterdir() if path.is_file())
    require(acquired_bytes == ledger["new_retained_acquisition_bytes"] == acquired["new_retained_acquisition_bytes"],
            "Acquisition accounting mismatch")
    require(acquired_bytes <= 50*MIB, "Source cap exceeded")
    require(ledger["cumulative_counted_acquisition_bytes"] == acquired["cumulative_counted_acquisition_bytes"],
            "Cumulative acquisition mismatch")

    files = {INDEX, ROOT/"README.md", ROOT/"AGENT_HANDOFF.md", ROOT/"docs/RESEARCH_STATE.md",
             ROOT/"requirements.txt", Path(__file__),
             ROOT/"scripts/fetch_research_direction_sources.py",
             ROOT/"tests/test_research_direction_feasibility.py",
             ROOT/"config/discovery_research_direction_sources_v1.json",
             ROOT/"docs/research_direction_selection_contract_20260920.md",
             ROOT/ledger["report"], ROOT/ledger["next_proposed_contract"]}
    files.update(ROOT/name for name in ledger["frozen_files"])
    files.update(ROOT/s["path"] for s in ledger["sources"])
    for directory in (DERIVED, RAW):
        files.update(p for p in directory.rglob("*") if p.is_file())
    require(not any(p.is_symlink() for p in files), "Symlink outside bounded archive contract")
    size = sum(p.stat().st_size for p in files)
    non_raw = {p for p in files if not relative(p).startswith("data/raw/")}
    previous_outputs = {p for p in OUT.glob("research_direction_*") if p.is_file()}
    generated_before = sum(p.stat().st_size for p in non_raw | previous_outputs)
    require(generated_before + size + MIB <= 100*MIB, "Generated-output reservation exceeds cap")
    require(shutil.disk_usage(ROOT).free >= DISK_FLOOR+size+MIB, "Insufficient disk reserve")

    created = datetime.now(timezone.utc)
    stamp = created.strftime("%Y%m%dT%H%M%S%fZ")
    command = [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p",
               "test_research_direction_feasibility.py", "-v"]
    environment = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    tick = time.monotonic()
    tests = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, timeout=120)
    test_wall = time.monotonic()-tick
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    test_cpu = after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime
    test_log = OUT/f"research_direction_tests_{stamp}.log"
    with test_log.open("xb") as stream:
        stream.write(tests.stdout+tests.stderr)
    require(tests.returncode == 0, f"Tests failed; retained log: {test_log}")
    calculation_cpu = primary["cpu_seconds_calculation"]+replay["cpu_seconds_calculation"]
    require(calculation_cpu+test_cpu < 3600, "Numerical CPU envelope exceeded")

    report_path = OUT/f"research_direction_verification_{stamp}.json"
    archive_path = OUT/f"research_direction_checkpoint_{stamp}.tar.gz"
    report = {
        "created_utc": created.isoformat(), "classification": "LOCAL_REPRODUCIBILITY_NOT_PEER_REVIEW",
        "frozen_files_verified": len(ledger["frozen_files"]), "source_pdfs_verified": 9,
        "full_text_counts_by_candidate": counts, "scientific_replay_exact": True,
        "primary": ledger["primary"], "replay": ledger["replay"],
        "source_ledger_sha256": digest(INDEX), "verifier_sha256": digest(__file__),
        "new_retained_acquisition_bytes": acquired_bytes,
        "tests": {"command": command, "exit_code": tests.returncode,
                  "wall_seconds": test_wall, "child_cpu_seconds": test_cpu,
                  "log": relative(test_log), "log_sha256": digest(test_log),
                  "scope": "Focused selection tests only; not full historical project suite"},
        "primary_plus_replay_calculation_cpu_seconds": calculation_cpu,
        "environment": {"python": sys.version, "platform": platform.platform(),
                        "packages": {name: version(name) for name in ("numpy", "scipy", "mpmath")}},
        "checkpoint_planned_path": relative(archive_path),
        "checkpoint_scope": "Batch-only, not a replacement for older full-project backups",
        "limit": "See separate checkpoint receipt for completed archive verification; no external review"
    }
    write_json(report_path, report)
    files.update((test_log, report_path))
    manifest = {relative(p): {"bytes": p.stat().st_size, "sha256": digest(p)} for p in sorted(files)}
    manifest_bytes = (json.dumps(manifest, indent=2)+"\n").encode()
    with archive_path.open("xb") as output:
        with tarfile.open(fileobj=output, mode="w:gz") as archive:
            for path in sorted(files):
                archive.add(path, arcname=relative(path), recursive=False)
            entry = tarfile.TarInfo("MANIFEST.json")
            entry.size = len(manifest_bytes)
            archive.addfile(entry, io.BytesIO(manifest_bytes))
    with tarfile.open(archive_path, "r:gz") as archive:
        names = archive.getnames()
        require(len(names) == len(manifest)+1 and set(names) == set(manifest)|{"MANIFEST.json"},
                "Unexpected archive members")
        require(archive.extractfile("MANIFEST.json").read() == manifest_bytes, "Manifest changed")
        for name, expected in manifest.items():
            member = archive.getmember(name)
            require(member.isfile() and member.size == expected["bytes"], f"Archive member invalid: {name}")
            with archive.extractfile(member) as stream:
                require(hashlib.file_digest(stream, "sha256").hexdigest() == expected["sha256"],
                        f"Archive readback hash failed: {name}")
    receipt_path = OUT/f"research_direction_checkpoint_{stamp}.json"
    generated_after = sum(p.stat().st_size for p in non_raw)
    generated_after += sum(p.stat().st_size for p in OUT.glob("research_direction_*") if p.is_file())
    require(generated_after+MIB <= 100*MIB, "Generated-output cap exceeded")
    free = shutil.disk_usage(ROOT).free
    require(free >= DISK_FLOOR+MIB, "Disk reserve breached")
    receipt = {"archive": relative(archive_path), "archive_sha256": digest(archive_path),
               "archive_bytes": archive_path.stat().st_size, "payload_files_verified": len(manifest),
               "every_member_readback_verified": True, "verification_report": relative(report_path),
               "generated_bytes_before_this_receipt_conservative": generated_after,
               "receipt_reservation_bytes": MIB, "free_bytes_before_this_receipt": free,
               "wall_seconds_verification_and_checkpoint": time.monotonic()-started,
               "scope": "Small selection evidence bundle; broad research goal unfinished"}
    write_json(receipt_path, receipt)
    print(json.dumps(dict(receipt, receipt=relative(receipt_path)), indent=2))


if __name__ == "__main__":
    main()
