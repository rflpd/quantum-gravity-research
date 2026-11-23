#!/usr/bin/env python3
"""Verify tiny A/B differences against read-only internal light-time traces."""

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "data/derived/messenger_reference_residuals"


def ulp_difference(before, after):
    before, after = float(before), float(after)
    return (after - before) / np.spacing(before)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    stem = "mess_rs_15035_035_odf_media_c1"
    paths = [DIRECTORY / (stem + suffix + "_trace_light_times.json") for suffix in ("", "_precise_time")]
    runs = [json.loads(path.read_text()) for path in paths]
    before, after = [np.genfromtxt(DIRECTORY / (stem + suffix + ".csv"), delimiter=",", names=True)
                     for suffix in ("", "_precise_time")]
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in paths}
    for suffix in ("", "_precise_time"):
        original = DIRECTORY / (stem + suffix + ".csv")
        repeated = DIRECTORY / (stem + suffix + "_trace.csv")
        if digest(original) != digest(repeated):
            raise ValueError("Trace run failed exact full-arc CSV regression")
        hashes.update({str(path.relative_to(ROOT)): digest(path) for path in (original, repeated)})
    records = []
    for left, right in zip(runs[0]["traces"], runs[1]["traces"], strict=True):
        index = left["collection_index"]
        if index != right["collection_index"] or left["tdb_seconds_j2000"] != before["tdb_seconds_j2000"][index]:
            raise ValueError("Trace alignment failure")
        computed_delta = float(right["observation_hz"]) - float(left["observation_hz"])
        residual_delta = after["residual_hz"][index] - before["residual_hz"][index]
        np.testing.assert_allclose(computed_delta, -residual_delta, atol=2e-9, rtol=0)
        endpoints = {}
        for endpoint in ("start", "end"):
            old, new = left[endpoint], right[endpoint]
            if old["ideal_seconds"] != new["ideal_seconds"]:
                raise ValueError("Ideal geometry unexpectedly changed")
            legs = []
            for a, b in zip(old["legs"], new["legs"], strict=True):
                if a["ideal_seconds"] != b["ideal_seconds"]:
                    raise ValueError("Leg geometry changed")
                legs.append({"rounded_sum_change_ulps": ulp_difference(a["sum_seconds"], b["sum_seconds"]),
                             "correction_change_seconds": float(b["correction_seconds"]) - float(a["correction_seconds"])})
            old_sum = sum(float(leg["sum_seconds"]) for leg in old["legs"])
            new_sum = sum(float(leg["sum_seconds"]) for leg in new["legs"])
            endpoints[endpoint] = {"legs": legs, "round_trip_sum_change_ulps": ulp_difference(old_sum, new_sum),
                                   "double_round_trip_ulp_seconds": float(np.spacing(old_sum))}
        records.append({"collection_index": index, "residual_change_hz": residual_delta,
                        "traced_computed_change_hz": computed_delta, "endpoints": endpoints})
    changed = [row["collection_index"] for row in records if row["residual_change_hz"] != 0]
    if changed != [389, 390, 4533, 4534]:
        raise ValueError("Unexpected tiny-change pattern")
    for row in records:
        for endpoint in row["endpoints"].values():
            if any(leg["rounded_sum_change_ulps"] not in (0, 1) for leg in endpoint["legs"]):
                raise ValueError("Unexpected rounding magnitude")
    result = {"full_arc_regression": "Both trace runs exactly reproduce all 4721 residuals of their respective original runs",
        "rows": records, "input_sha256": hashes, "script_sha256": digest(Path(__file__)),
        "conclusion": "The four tiny A/B changes coincide with one-ULP changes of the rounded downlink light time at shared integration endpoints. Ideal geometry is identical; neighboring controls are unchanged. The change is numerical, not a new force.",
        "limitations": ["No production precision repair or long-double full-pipeline convergence test yet",
                        "Trace reports internal rounded leg values; not an independent orbit model",
                        "Main table-boundary artifacts and the raw ODF discontinuity remain separate documented effects"]}
    output = DIRECTORY / "doppler_roundoff_audit.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
