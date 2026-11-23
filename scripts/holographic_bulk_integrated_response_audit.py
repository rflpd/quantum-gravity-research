#!/usr/bin/env python3
"""Freeze/verify interval-7 inputs and documentary lineage, not physics completion."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/derived/holographic-bulk-integrated-response-audit-20261025"
REPORT = DEST / "report-v1.json"
PREVIOUS = "data/derived/holographic-bulk-harmonic-source-audit-20261025/report-v1.json"
NOTES = [
    "docs/holographic_bulk_integrated_modular_charge_20261025.md",
    "docs/holographic_bulk_integrated_charge_bounds_20261025.md",
    "docs/holographic_bulk_scalar_modular_mollifier_20261025.md",
    "docs/holographic_bulk_combined_source_domain_review_20261025.md",
    "docs/holographic_bulk_sourced_propagation_placement_review_20261025.md",
    "docs/holographic_bulk_reflecting_tensor_domain_review_20261025.md",
    "docs/holographic_bulk_integrated_response_results_20261025.md",
]
ALGEBRA = [
    "data/derived/holographic-bulk-integrated-modular-charge-20261025/algebra-v1.json",
    "data/derived/holographic-bulk-integrated-modular-charge-20261025/boundary-algebra-v1.json",
]
MUTABLE = ["AGENT_HANDOFF.md", "docs/RESEARCH_STATE.md",
           "docs/holographic_bulk_reconstruction_goal_20261001.md",
           "docs/holographic_bulk_physical_cycle_log_20261024.md"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes_ok(hashes):
    return all((ROOT / p).is_file() and sha(ROOT / p) == h for p, h in hashes.items())


def links_for(paths):
    links = []
    for p in paths:
        body = (ROOT / p).read_text()
        body = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "", body)
        body = re.sub(r"`[^`\n]*`", "", body)
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in target or target.startswith("#"):
                continue
            dest = ((ROOT / p).parent / target.split("#", 1)[0]).resolve()
            links.append({"source": p, "target": target,
                          "resolved": str(dest.relative_to(ROOT)),
                          "exists": dest.exists() or dest == REPORT})
    return links


def verify():
    data = json.loads(REPORT.read_text())
    checks = {"recorded_gates": all(data["gates"].values()),
              "working_hashes": hashes_ok(data["hashes"]),
              "snapshots": hashes_ok(data["snapshots"]),
              "links": all((ROOT / v["resolved"]).exists() for v in data["links"]),
              "scope": not any(data["unestablished_claims"].values())}
    print(json.dumps({"all_pass": all(checks.values()), "checks": checks,
                      "files": len(data["hashes"]), "snapshots": len(data["snapshots"]),
                      "links": len(data["links"])}, indent=2))
    return 0 if all(checks.values()) else 1


def freeze():
    if REPORT.exists():
        raise SystemExit("Frozen report exists; use --verify, do not overwrite.")
    prior = json.loads((ROOT / PREVIOUS).read_text())
    runs = [json.loads((ROOT / p).read_text()) for p in ALGEBRA]
    reviewed_text = (ROOT / NOTES[3]).read_text()
    reviewed = {p: h for h, p in re.findall(
        r"^([a-f0-9]{64})\n(docs/[^\n]+)$", reviewed_text, flags=re.M)}
    mollifier_hash = re.search(r"Reviewed parent input SHA256:\s*`([a-f0-9]{64})`", reviewed_text)
    if mollifier_hash:
        reviewed[NOTES[2]] = mollifier_hash.group(1)
    algebra_inputs = {}
    for run in runs:
        algebra_inputs.update(run["input_hashes"])
    links = links_for(NOTES)
    files = set(prior["hashes"]) | set(NOTES) | set(ALGEBRA)
    files |= set(reviewed) | set(algebra_inputs)
    files.update([PREVIOUS, str(Path(__file__).resolve().relative_to(ROOT))])
    for link in links:
        path = ROOT / link["resolved"]
        if path.is_file() and path != REPORT and link["resolved"] not in MUTABLE:
            files.add(link["resolved"])
    gates = {
        "prior_recorded_gates": all(prior["gates"].values()),
        "prior_55_hashes": len(prior["hashes"]) == 55 and hashes_ok(prior["hashes"]),
        "prior_15_snapshots": len(prior["snapshots"]) == 15 and hashes_ok(prior["snapshots"]),
        "prior_links": all((ROOT / v["resolved"]).exists() for v in prior["links"]),
        "exact_algebra_21_recorded_checks": sum(len(r["checks"]) for r in runs) == 21
             and all(r["all_pass"] and all(r["checks"].values()) for r in runs),
        "algebra_inputs_unchanged": hashes_ok(algebra_inputs),
        "five_reviewed_parent_inputs": len(reviewed) == 5 and hashes_ok(reviewed),
        "local_links": all(v["exists"] for v in links),
    }
    hashes = {p: sha(ROOT / p) for p in sorted(files)}
    snapshots = {}
    for p in NOTES + MUTABLE:
        dst = DEST / "snapshot-v1" / p
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            raise SystemExit(f"Snapshot already exists: {dst}")
        dst.write_bytes((ROOT / p).read_bytes())
        snapshots[str(dst.relative_to(ROOT))] = sha(dst)
    gates["snapshot_match"] = all(sha(ROOT / p) == sha(DEST / "snapshot-v1" / p)
                                  for p in NOTES + MUTABLE)
    data = {"created_utc": datetime.now(timezone.utc).isoformat(),
            "scope": "Integrity and recorded algebra/review disposition; no source calculation replay or physics-completion audit.",
            "gates": gates, "all_pass": all(gates.values()),
            "hashes": hashes, "snapshots": snapshots, "links": links,
            "review_input_hashes": reviewed, "algebra_input_hashes": algebra_inputs,
            "reviewers_completed_and_closed": [
                "01a16efb-5647-77c2-95ea-5c4a5b576579",
                "01a16efb-5696-7503-80f0-7b91367df763",
                "01a172c2-ad36-7e90-a95b-83f2cb89a179"],
            "unestablished_claims": {
                "full_original_metric_source_and_edge_domain": False,
                "selected_EL_residual_evaluated": False,
                "full_entropy_coefficient_computed": False,
                "novel_physics_proved": False},
            "new_numerical_source_campaigns": 0,
            "note": "Mutable handoff/log files are preserved in snapshots, not locked against later working updates. Internal AI review is not external peer review."}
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
