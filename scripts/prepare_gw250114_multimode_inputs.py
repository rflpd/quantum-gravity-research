#!/usr/bin/env python3
"""Bounded extraction of declared start-time input groups, not posterior groups."""

import ast
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tarfile

import h5py
import numpy as np

from extract_gw250114_multimode_configs import ARCHIVE_SHA
from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]


def parsed(section):
    return {key: ast.literal_eval(value) for key, value in section.items()}


def read_inputs(payload, expected_time):
    with h5py.File(io.BytesIO(payload), "r") as source:
        config = json.loads(source.attrs["config"])
        if float(config["target"]["t0"]) != expected_time:
            raise ValueError("Exact target time differs from declared release convention")
        np.testing.assert_array_equal(source["constant_data/scale"][:], [1.])
        arrays = {key: source[f"constant_data/{key}"][:] for key in ("time", "epoch", "acf", "fp", "fc")}
        arrays["strain"] = source["observed_data/strain"][:]
        if arrays["time"].shape != (2, 2458) or arrays["strain"].shape != (2, 2458):
            raise ValueError("Unexpected detector/sample dimensions")
        if not all(np.isfinite(value).all() for value in arrays.values()):
            raise ValueError("Nonfinite input")
        arrays["config_json"] = np.array(json.dumps(config, sort_keys=True))
    return arrays, config


def main():
    config_path = ROOT / "config/gw250114_multimode_v1.json"
    settings = json.loads(config_path.read_text())
    index_path = ROOT / "data/index/gw250114_reference_subset_manifest.json"
    index = json.loads(index_path.read_text())
    config_manifest = json.loads((ROOT / "data/index/gw250114_multimode_configs_v1.json").read_text())
    reviewed = config_manifest["products"]
    baseline = next(row["configuration"] for row in reviewed if row["path"].endswith("/220_0_10M.ini"))
    for row in reviewed:
        for section in ("data", "target", "condition", "acf"):
            if row["configuration"][section] != baseline[section]:
                raise ValueError(f"Unmatched input settings in {row['path']}: {section}")
    starts = [settings["primary_start_M"], *settings["control_starts_M"]]
    times = {n: float(settings["reference_peak_gps"])+n*settings["reference_mass_solar"]*settings["solar_mass_seconds"] for n in starts}
    prefix = "TGR_companion_S250114ax_results/gw250114_ringdown_results/results/220/start0M_stop30M_step1M_T0.6s_ds4_PSDsrate4kHz/engine/"
    wanted = {prefix + f"{times[n]:.6f}/result.nc": n for n in settings["control_starts_M"]}
    sizes = {row["name"]: row["bytes"] for row in index["archive_members"] if row["name"] in wanted}
    if set(sizes) != set(wanted) or sum(sizes.values()) > 2_000_000:
        raise ValueError("Missing or oversized start-time input members")
    output = ROOT / "data/derived/gw250114-reference" / datetime.now(timezone.utc).strftime("multimode_inputs_%Y%m%dT%H%M%S%fZ")
    output.mkdir(exist_ok=False)
    products = []

    def persist(payload, start, member):
        arrays, source_config = read_inputs(payload, times[start])
        for section in ("data", "condition", "acf"):
            if parsed(source_config[section]) != parsed(baseline[section]):
                raise ValueError(f"Start-time input mismatch: {section}")
        expected_target = dict(parsed(baseline["target"]), t0=times[start], target=None, force=False)
        if parsed(source_config["target"]) != expected_target:
            raise ValueError("Target settings differ")
        path = output / f"inputs_{start}M.npz"
        np.savez(path, **arrays)
        products.append({"start_M": start, "target_gps": str(times[start]),
            "archive_member": member, "source_member_sha256": hashlib.sha256(payload).hexdigest(),
            "path": str(path.relative_to(ROOT)), "sha256": sha256(path),
            "source_configuration": source_config})

    reference_path = ROOT / "data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc"
    if sha256(reference_path) != "e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8":
        raise ValueError("Primary reference changed")
    persist(reference_path.read_bytes(), 10, prefix+f"{times[10]:.6f}/result.nc")
    archive_path = ROOT / "data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz"
    if sha256(archive_path) != ARCHIVE_SHA:
        raise ValueError("Archive integrity mismatch")
    seen = set()
    with tarfile.open(archive_path, "r|gz") as archive:
        for member in archive:
            if member.name not in wanted:
                continue
            if member.name in seen or not member.isfile() or member.size != sizes[member.name]:
                raise ValueError("Invalid input member")
            seen.add(member.name)
            persist(archive.extractfile(member).read(member.size), wanted[member.name], member.name)
    if seen != set(wanted):
        raise ValueError("Missing required input member")
    result = {"status": "VERIFIED_RELEASED_INPUT_GROUPS", "products": sorted(products, key=lambda row: row["start_M"]),
        "archive_sha256": ARCHIVE_SHA, "config_sha256": sha256(config_path), "script_sha256": sha256(Path(__file__)),
        "input_setting_comparison": "All six reviewed configurations match data/target/condition/acf sections",
        "interpretation": "Conditional comparison on common released inputs, not proof of identical arrays in every mode-family result",
        "unread_groups": ["posterior", "sample_stats", "posterior_predictive"],
        "new_network_bytes": 0}
    (ROOT / "data/index/gw250114_multimode_inputs_v1.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
