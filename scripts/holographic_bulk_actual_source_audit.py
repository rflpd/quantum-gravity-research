#!/usr/bin/env python3
"""Freeze/verify interval8 documentary lineage; not a physics-completion test."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/derived/holographic-bulk-actual-source-audit-20261025"
REPORT = DEST / "report-v1.json"
PREVIOUS = "data/derived/holographic-bulk-integrated-response-audit-20261025/report-v1.json"
ALGEBRA = "data/derived/holographic-bulk-actual-source-extension-20261025/constraint-algebra-v1.json"
NOTES = [
    "docs/holographic_bulk_actual_constraint_trace_20261025.md",
    "docs/holographic_bulk_actual_weight_conversion_review_20261025.md",
    "docs/holographic_bulk_actual_weight_cut_review_20261025.md",
    "docs/holographic_bulk_actual_prepared_domain_review_20261025.md",
    "docs/holographic_bulk_edge_sewing_literature_20261025.md",
    "docs/holographic_bulk_actual_source_extension_results_20261025.md",
]
MUTABLE = ["AGENT_HANDOFF.md", "docs/RESEARCH_STATE.md",
           "docs/holographic_bulk_reconstruction_goal_20261001.md",
           "docs/holographic_bulk_physical_cycle_log_20261024.md"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes_ok(hashes):
    return all((ROOT/p).is_file() and sha(ROOT/p) == h for p, h in hashes.items())


def local_links():
    links = []
    for p in NOTES:
        body = (ROOT/p).read_text()
        body = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "", body)
        body = re.sub(r"`[^`\n]*`", "", body)
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in target or target.startswith("#"):
                continue
            dest = ((ROOT/p).parent / target.split("#", 1)[0]).resolve()
            links.append({"source": p, "target": target,
                          "resolved": str(dest.relative_to(ROOT)),
                          "exists": dest.exists() or dest == REPORT})
    return links


def verify():
    data = json.loads(REPORT.read_text())
    checks = {"recorded_gates": all(data["gates"].values()),
              "working_hashes": hashes_ok(data["hashes"]),
              "snapshots": hashes_ok(data["snapshots"]),
              "links": all((ROOT/v["resolved"]).exists() for v in data["links"])}
    print(json.dumps({"all_pass": all(checks.values()), "checks": checks,
                      "files": len(data["hashes"]), "snapshots": len(data["snapshots"]),
                      "links": len(data["links"])}, indent=2))
    return 0 if all(checks.values()) else 1


def freeze():
    if REPORT.exists():
        raise SystemExit("Frozen report exists; use --verify, do not overwrite.")
    prior = json.loads((ROOT/PREVIOUS).read_text())
    run = json.loads((ROOT/ALGEBRA).read_text())
    literature = ROOT / "data/derived/holographic-bulk-edge-literature-20261025"
    receipt = json.loads((literature/"2212.03193v3-receipt.json").read_text())
    reviewed_text = (ROOT/NOTES[3]).read_text()
    reviewed = {p: h for h, p in re.findall(r"^([a-f0-9]{64})\n(docs/[^\n]+)$", reviewed_text, flags=re.M)}
    parent_match = re.search(r"Reviewed parent constraint input SHA256:\s*`([a-f0-9]{64})`", reviewed_text)
    if parent_match:
        reviewed[NOTES[0]] = parent_match.group(1)
    links = local_links()
    files = set(prior["hashes"]) | set(NOTES) | set(run["input_hashes"])
    files.update(reviewed)
    files.update([PREVIOUS, ALGEBRA, str(Path(__file__).resolve().relative_to(ROOT))])
    for link in links:
        path = ROOT / link["resolved"]
        if path.is_file() and path != REPORT and link["resolved"] not in MUTABLE:
            files.add(link["resolved"])
    gates = {
        "prior_recorded_gates": all(prior["gates"].values()),
        "prior_75_hashes": len(prior["hashes"]) == 75 and hashes_ok(prior["hashes"]),
        "prior_11_snapshots": len(prior["snapshots"]) == 11 and hashes_ok(prior["snapshots"]),
        "prior_links": all((ROOT/v["resolved"]).exists() for v in prior["links"]),
        "exact_algebra_23_recorded_checks": len(run["checks"]) == 23 and run["all_pass"] and all(run["checks"].values()),
        "algebra_inputs_unchanged": hashes_ok(run["input_hashes"]),
        "five_reviewed_parent_inputs": len(reviewed) == 5 and hashes_ok(reviewed),
        "primary_pdf_receipt": sha(literature/"2212.03193v3.pdf") == receipt["sha256"],
        "primary_text_receipt": sha(literature/"2212.03193v3.txt") == receipt["text_sha256"],
        "local_links": all(v["exists"] for v in links),
    }
    hashes = {p: sha(ROOT/p) for p in sorted(files)}
    snapshots = {}
    for p in NOTES+MUTABLE:
        dst = DEST / "snapshot-v1" / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            raise SystemExit(f"Snapshot exists: {dst}")
        dst.write_bytes((ROOT/p).read_bytes())
        snapshots[str(dst.relative_to(ROOT))] = sha(dst)
    gates["snapshot_match"] = all(sha(ROOT/p) == sha(DEST/"snapshot-v1"/p) for p in NOTES+MUTABLE)
    data = {"created_utc": datetime.now(timezone.utc).isoformat(),
            "scope": "Integrity and recorded exact algebra; not a verification of analytic proofs, physical-cut completion or novelty.",
            "all_pass": all(gates.values()), "gates": gates,
            "hashes": hashes, "snapshots": snapshots, "links": links,
            "review_input_hashes": reviewed,
            "claims_not_established": ["full selected EL remainder", "full entropy coefficient", "new physics or quantum-gravity unification"],
            "new_numerical_source_campaigns": 0,
            "note": "Mutable handoff/logs are snapshotted, not locked. Internal AI reviews are not external peer review."}
    REPORT.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({"report": str(REPORT.relative_to(ROOT)), "all_pass": data["all_pass"],
                      "gates": gates, "files": len(hashes), "snapshots": len(snapshots),
                      "links": len(links)}, indent=2))
    return 0 if data["all_pass"] else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--freeze", action="store_true")
    group.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    raise SystemExit(verify() if args.verify else freeze())
