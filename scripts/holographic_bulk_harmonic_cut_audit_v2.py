#!/usr/bin/env python3
"""Freeze or verify interval-5 documentary integrity; no scientific rerun."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/derived/holographic-bulk-harmonic-cut-audit-20261025"
REPORT = DEST / "report-v2.json"
NOTES = [
    "docs/holographic_bulk_harmonic_cut_candidate_20261025.md",
    "docs/holographic_bulk_harmonic_euclidean_extension_20261025.md",
    "docs/holographic_bulk_internal_preparation_derivative_20261025.md",
    "docs/holographic_bulk_momentum_cut_review_20261025.md",
    "docs/holographic_bulk_cut_reduction_review_20261025.md",
    "docs/holographic_bulk_harmonic_constraint_results_20261025.md",
    "docs/holographic_bulk_harmonic_cut_audit_correction_20261025.md",
]
PREVIOUS = "data/derived/holographic-bulk-occupied-bank-audit-20261025/closeout-v1.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify():
    data = json.loads(REPORT.read_text())
    checks = {
        "recorded_gates": all(data["gates"].values()),
        "working_hashes": all((ROOT / p).is_file() and sha(ROOT / p) == h
                              for p, h in data["hashes"].items()),
        "snapshot_hashes": all((ROOT / p).is_file() and sha(ROOT / p) == h
                               for p, h in data["snapshots"].items()),
        "local_links": all((ROOT / p["resolved"]).exists() for p in data["links"]),
        "scoped_claims": not any(data["unestablished_claims"].values()),
    }
    result = {"all_pass": all(checks.values()), "checks": checks,
              "files": len(data["hashes"]), "snapshots": len(data["snapshots"]),
              "links": len(data["links"])}
    print(json.dumps(result, indent=2))
    return 0 if result["all_pass"] else 1


def freeze():
    if REPORT.exists():
        raise SystemExit("Frozen report exists; use --verify, do not overwrite it.")
    old = json.loads((ROOT / PREVIOUS).read_text())
    old_ok = all(sha(ROOT / p) == h for p, h in old["hashes"].items())
    momentum = (ROOT / NOTES[3]).read_text()
    reviewed = dict((p, h) for h, p in re.findall(
        r"^([a-f0-9]{64})\n(docs/[^\n]+)$", momentum, flags=re.M))
    derivative_hash = re.search(r"SHA256 `([a-f0-9]{64})`", momentum).group(1)
    reviewed[NOTES[2]] = derivative_hash
    reviewed_ok = all(sha(ROOT / p) == h for p, h in reviewed.items())
    files = set(NOTES) | set(old["hashes"]) | set(reviewed)
    files.update([PREVIOUS, "docs/quantum_gravity_resource_decision_20261024.md",
                  "scripts/holographic_bulk_harmonic_cut_audit.py",
                  "scripts/holographic_bulk_harmonic_cut_audit_v2.py"])
    hashes = {p: sha(ROOT / p) for p in sorted(files)}
    links = []
    for p in NOTES:
        body = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "", (ROOT / p).read_text())
        body = re.sub(r"`[^`\n]*`", "", body)
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in target or target.startswith("#"):
                continue
            path = ((ROOT / p).parent / target.split("#", 1)[0]).resolve()
            links.append({"source": p, "target": target,
                          "resolved": str(path.relative_to(ROOT)),
                          "exists": path.exists() or path == REPORT})
    gates = {"prior_16_hashes_unchanged": len(old["hashes"]) == 16 and old_ok,
             "review_input_hashes": len(reviewed) == 11 and reviewed_ok,
             "local_links": all(p["exists"] for p in links)}
    DEST.mkdir(parents=True, exist_ok=True)
    snapshots = {}
    for p in NOTES:
        dst = DEST / "snapshot-v2" / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            raise SystemExit(f"Snapshot already exists: {dst}")
        dst.write_bytes((ROOT / p).read_bytes())
        snapshots[str(dst.relative_to(ROOT))] = sha(dst)
    gates["snapshot_match"] = all(
        sha(DEST / "snapshot-v2" / p) == hashes[p] for p in NOTES)
    data = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Documentary integrity and scoped review disposition only.",
        "gates": gates, "all_pass": all(gates.values()),
        "hashes": hashes, "snapshots": snapshots, "links": links,
        "review_input_hashes": reviewed,
        "workers_completed_and_closed": [
            "01a16efb-5647-77c2-95ea-5c4a5b576579",
            "01a16efb-5696-7503-80f0-7b91367df763"],
        "unestablished_claims": {
            "physical_lorentzian_cut_constructed": False,
            "selected_source_residual_computed": False,
            "full_entropy_computed": False,
            "continuum_limit_proved": False,
            "novelty_assessed": False,
            "external_peer_review": False,
            "new_physics_discovered": False},
        "new_numerical_source_campaigns": 0,
    }
    REPORT.write_text(json.dumps(data, indent=2) + "\n")
    return verify()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="Read-only integrity check")
    args = parser.parse_args()
    raise SystemExit(verify() if args.verify else freeze())
