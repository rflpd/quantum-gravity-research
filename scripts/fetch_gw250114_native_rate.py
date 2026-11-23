#!/usr/bin/env python3
"""Acquire the two native-rate pilot files using the existing verified fetcher."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
from urllib.parse import urlsplit

from fetch_gw250114_pilot import RAW, ROOT, download, sha256


def main():
    protocol_path = ROOT / "config/physics_bridge_protocol_v1.json"
    protocol = json.loads(protocol_path.read_text())
    event_path = RAW / "event_v1.json"
    event = next(iter(json.loads(event_path.read_text())["events"].values()))
    selected = [{**item, "kind": "strain", "filename": Path(urlsplit(item["url"]).path).name}
                for item in event["strain"] if item["format"] == "hdf5" and item["sampling_rate"] == 16384]
    if sorted(item["detector"] for item in selected) != ["H1", "L1"]:
        raise ValueError("Expected one native-rate file per detector")
    # Include the concurrently reserved companion bundle, not just completed bytes.
    references = ROOT / "data/raw/physics-bridge-references"
    reserved = 0
    for record, filename in ((16877102, "GW250114_data_release.tar.gz"),
                             (17018009, "TGR_companion_S250114ax_results.tar.gz")):
        metadata = json.loads((references / f"zenodo_{record}.json").read_text())
        reserved += next(item["size"] for item in metadata["files"] if item["key"] == filename)
    maximum_new_bytes = reserved + 2 * 200_000_000 + 1_000_000
    if maximum_new_bytes > protocol["resources"]["additional_data_bytes_max"]:
        raise ValueError("Combined acquisitions would exceed cycle limit")
    if shutil.disk_usage(ROOT).free - maximum_new_bytes < protocol["resources"]["free_disk_bytes_min"]:
        raise ValueError("Insufficient free reserve including concurrent downloads")
    with ThreadPoolExecutor(max_workers=2) as executor:
        products = list(executor.map(download, selected))
    result = {"products": products, "sampling_rate_hz": 16384, "http_workers": 2,
              "protocol_sha256": sha256(protocol_path), "event_metadata_sha256": sha256(event_path),
              "script_sha256": sha256(Path(__file__)), "reserved_cycle_acquisition_bytes": maximum_new_bytes,
              "interpretation": "Higher-rate version of the SAME development event, not independent evidence",
              "limitations": ["Local SHA256 and HDF5 structural verification; no publisher digest supplied",
                              "Calibration and injection flags still require analysis-level treatment"]}
    (ROOT / "data/index/gw250114_native_rate_manifest.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
