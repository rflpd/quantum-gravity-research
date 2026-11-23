#!/usr/bin/env python3
"""Freeze/verify interval-6 provenance. This does not test a physics claim."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/derived/holographic-bulk-harmonic-source-audit-20261025"
REPORT = DEST / "report-v1.json"
PREVIOUS = "data/derived/holographic-bulk-harmonic-cut-audit-20261025/report-v2.json"
LIT = "data/derived/holographic-bulk-harmonic-literature-20261025"
NOTES = [
    "docs/holographic_bulk_harmonic_resolvent_candidate_20261025.md",
    "docs/holographic_bulk_harmonic_vacuum_candidate_20261025.md",
    "docs/holographic_bulk_harmonic_scalar_cancellation_20261025.md",
    "docs/holographic_bulk_harmonic_literature_check_20261025.md",
    "docs/holographic_bulk_ordered_geodesic_row_review_20261025.md",
    "docs/holographic_bulk_harmonic_resolvent_review_20261025.md",
    "docs/holographic_bulk_harmonic_join_review_20261025.md",
    "docs/holographic_bulk_ordered_source_ward_review_20261025.md",
    "docs/holographic_bulk_original_source_cut_assignment_20261025.md",
    "docs/holographic_bulk_initial_ward_constraint_match_20261025.md",
    "docs/holographic_bulk_harmonic_source_results_20261025.md",
]
MUTABLE = [
    "AGENT_HANDOFF.md",
    "docs/RESEARCH_STATE.md",
    "docs/holographic_bulk_reconstruction_goal_20261001.md",
    "docs/holographic_bulk_physical_cycle_log_20261024.md",
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes_ok(mapping):
    return all((ROOT / p).is_file() and sha(ROOT / p) == h
               for p, h in mapping.items())


def local_links(paths):
    found = []
    for p in paths:
        text = (ROOT / p).read_text()
        text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "", text)
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            path = ((ROOT / p).parent / target.split("#", 1)[0]).resolve()
            found.append({"source": p, "target": target,
                          "resolved": str(path.relative_to(ROOT)),
                          "exists": path.exists() or path == REPORT})
    return found


def verify():
    data = json.loads(REPORT.read_text())
    checks = {
        "recorded_gates": all(data["gates"].values()),
        "working_hashes": hashes_ok(data["hashes"]),
        "snapshot_hashes": hashes_ok(data["snapshots"]),
        "local_links": all((ROOT / v["resolved"]).exists()
                           for v in data["links"]),
        "scoped_claims": not any(data["unestablished_claims"].values()),
    }
    answer = {"all_pass": all(checks.values()), "checks": checks,
              "files": len(data["hashes"]),
              "snapshots": len(data["snapshots"]),
              "links": len(data["links"])}
    print(json.dumps(answer, indent=2))
    return 0 if answer["all_pass"] else 1


def freeze():
    if REPORT.exists():
        raise SystemExit("Frozen report exists; use --verify, not overwrite.")
    previous = json.loads((ROOT / PREVIOUS).read_text())
    records = json.loads((ROOT / LIT / "retrieval-v1.json").read_text())
    records.append(json.loads((ROOT / LIT / "faizal-retrieval-v1.json").read_text()))
    literature = {}
    literature_details = []
    for rec in records:
        pdf = f"{LIT}/{rec['id']}.pdf"
        txt = f"{LIT}/{rec['id']}.txt"
        literature[pdf] = rec["pdf_sha256"]
        literature[txt] = rec["text_sha256"]
        literature_details.append({"id": rec["id"], "url": rec["url"],
                                   "size_match": (ROOT / pdf).stat().st_size == rec["bytes"],
                                   "pdf_magic": (ROOT / pdf).read_bytes().startswith(b"%PDF-")})
    files = set(previous["hashes"]) | set(NOTES) | set(literature)
    files.update([PREVIOUS, f"{LIT}/retrieval-v1.json",
                  f"{LIT}/faizal-retrieval-v1.json",
                  str(Path(__file__).resolve().relative_to(ROOT))])
    links = local_links(NOTES)
    gates = {
        "previous_recorded_gates": all(previous["gates"].values()),
        "prior_34_working_hashes": len(previous["hashes"]) == 34 and hashes_ok(previous["hashes"]),
        "prior_7_snapshot_hashes": len(previous["snapshots"]) == 7 and hashes_ok(previous["snapshots"]),
        "prior_links": all((ROOT / v["resolved"]).exists() for v in previous["links"]),
        "three_versioned_papers": len(records) == 3 and hashes_ok(literature)
             and all(v["size_match"] and v["pdf_magic"] for v in literature_details),
        "local_links": all(v["exists"] for v in links),
    }
    hashes = {p: sha(ROOT / p) for p in sorted(files)}
    snapshots = {}
    for p in NOTES + MUTABLE:
        dest = DEST / "snapshot-v1" / p
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            raise SystemExit(f"Snapshot already exists: {dest}")
        dest.write_bytes((ROOT / p).read_bytes())
        snapshots[str(dest.relative_to(ROOT))] = sha(dest)
    gates["snapshot_match"] = all(
        sha(DEST / "snapshot-v1" / p) == sha(ROOT / p) for p in NOTES + MUTABLE)
    report = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Documentary integrity and recorded review disposition only; no scientific rerun.",
        "previous_report": PREVIOUS,
        "gates": gates, "all_pass": all(gates.values()),
        "hashes": hashes, "snapshots": snapshots, "links": links,
        "literature": literature_details,
        "reviewers_completed_and_closed": [
            "01a16efb-5647-77c2-95ea-5c4a5b576579",
            "01a16efb-5696-7503-80f0-7b91367df763",
            "01a172c2-ad36-7e90-a95b-83f2cb89a179",
        ],
        "unestablished_claims": {
            "full_reflecting_tensor_domain_proved": False,
            "physical_right_cut_constructed": False,
            "original_full_selected_residual_computed": False,
            "full_entropy_computed": False,
            "novel_physics_established": False,
        },
        "new_numerical_campaigns": 0,
        "note": "Mutable handoff and clock files are snapshotted; their future working edits are allowed. Internal reviews are not external peer review.",
    }
    REPORT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"report": str(REPORT.relative_to(ROOT)),
                      "all_pass": report["all_pass"], "gates": gates,
                      "files": len(hashes), "snapshots": len(snapshots),
                      "links": len(links)}, indent=2))
    return 0 if report["all_pass"] else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--freeze", action="store_true")
    group.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    raise SystemExit(verify() if args.verify else freeze())
