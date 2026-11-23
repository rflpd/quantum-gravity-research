#!/usr/bin/env python3
"""Index already downloaded companion members without inspecting posteriors."""

from collections import defaultdict
from decimal import Decimal
import hashlib
import json
from pathlib import Path,PurePosixPath

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT/"data/index/gw250114_reference_subset_manifest.json"
    manifest = json.loads(source.read_text())
    groups = defaultdict(list)
    prefix = ("TGR_companion_S250114ax_results","gw250114_ringdown_results","results")
    for member in manifest["archive_members"]:
        path = PurePosixPath(member["name"])
        if path.parts[:3] == prefix and path.name == "result.nc":
            groups[path.parts[3]].append(member)
    target = Decimal("1420878141.2393017")
    rows = {}
    for family,members in sorted(groups.items()):
        candidates = [m for m in members if abs(Decimal(PurePosixPath(m["name"]).parent.name)-target) <= Decimal("0.000001")]
        candidates.sort(key=lambda m:m["name"])
        rows[family] = {"result_files":len(members),"bytes_range":[min(m["bytes"] for m in members),max(m["bytes"] for m in members)],
            "near_existing_10M_target":candidates,
            "matching_config_members":[m for m in manifest["archive_members"] if m["name"] in
                {str(PurePosixPath(c["name"]).with_name("config.ini")) for c in candidates}]}
    output = {"status":"METADATA_ONLY","archive_sha256_from_existing_manifest":manifest["archive_sha256"],
        "source_manifest_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "selection":"All result families, and their rounded folder epochs within one microsecond of the already selected 10M benchmark",
        "reference_target_gps":str(target),"families":rows,
        "limitations":["No additional result.nc or configuration contents were extracted or inspected",
            "Family names are archive labels, not confirmed mode detections, verified priors or independent observations",
            "Exact target time and complete settings must be checked inside each configuration before inference",
            "This is already inspected development event GW250114, not held-out validation selection"]}
    path = ROOT/"data/index/gw250114_multimode_metadata_v1.json"
    path.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"output":str(path),"families":{k:v["result_files"] for k,v in rows.items()},
        "near_target_results":sum(len(v["near_existing_10M_target"]) for v in rows.values())},indent=2))


if __name__ == "__main__":
    main()
