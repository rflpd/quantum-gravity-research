#!/usr/bin/env python3
"""Acquire a bounded, pinned public GW250114 pilot with provenance and checksums."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import time
from urllib.parse import urlsplit
from urllib.request import urlopen

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/gw250114-pilot"
EVENT_URL = "https://gwosc.org/eventapi/json/O4_Discovery_Papers/GW250114_082203/v1/"
ZENODO_URL = "https://zenodo.org/api/records/16877102"


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def snapshot(url, name):
    path = RAW / name
    if not path.exists():
        with urlopen(url, timeout=60) as response:
            payload = response.read(10_000_001)
        if len(payload) > 10_000_000:
            raise ValueError("Unexpected metadata size")
        json.loads(payload)
        path.write_bytes(payload)
    return json.loads(path.read_text())


def download(item):
    path = RAW / item["filename"]
    receipt = path.with_suffix(path.suffix + ".receipt.json")
    if path.exists() and receipt.exists():
        previous = json.loads(receipt.read_text())
        if previous["url"] == item["url"] and previous["sha256"] == sha256(path):
            return previous
        raise ValueError("Cached download provenance mismatch")
    for attempt in range(4):
        try:
            temporary = path.with_suffix(path.suffix + ".partial")
            with urlopen(item["url"], timeout=90) as response, temporary.open("wb") as stream:
                expected = response.headers.get("Content-Length")
                total = 0
                while block := response.read(1024 * 1024):
                    total += len(block)
                    if total > 200_000_000:
                        raise ValueError("Pilot product exceeds 200 MB bound")
                    stream.write(block)
            if expected and total != int(expected):
                raise ValueError("Incomplete response")
            if "publisher_size" in item and total != item["publisher_size"]:
                raise ValueError("Publisher size mismatch")
            if "publisher_checksum" in item:
                algorithm, value = item["publisher_checksum"].split(":", 1)
                with temporary.open("rb") as stream:
                    actual = hashlib.file_digest(stream, algorithm).hexdigest()
                if actual != value:
                    raise ValueError("Publisher checksum mismatch")
            with h5py.File(temporary, "r") as data:
                if item["kind"] == "strain":
                    strain = data["strain/Strain"]
                    if strain.shape != (item["sampling_rate"] * item["duration"],):
                        raise ValueError("Unexpected strain sample count")
                    if float(strain.attrs["Xspacing"]) != 1 / item["sampling_rate"]:
                        raise ValueError("Sample rate mismatch")
                    if float(strain.attrs["Xstart"]) != item["GPSstart"]:
                        raise ValueError("GPS start mismatch")
                    nonfinite = sum(int(np.count_nonzero(~np.isfinite(strain[i:i + 1048576])))
                                    for i in range(0, len(strain), 1048576))
                    item["nonfinite_samples"] = nonfinite
                    item["hdf5_quality_groups"] = list(data["quality"].keys())
                item["hdf5_root_groups"] = list(data.keys())
            temporary.replace(path)
            result = {**item, "path": str(path.relative_to(ROOT)), "bytes": total, "sha256": sha256(path),
                      "retrieved_utc": datetime.now(timezone.utc).isoformat()}
            receipt.write_text(json.dumps(result, indent=2) + "\n")
            print(f"VERIFIED {item['filename']} {total} bytes", flush=True)
            return result
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(ROOT).free < 2_000_000_000:
        raise ValueError("Insufficient pilot disk reserve")
    event = next(iter(snapshot(EVENT_URL, "event_v1.json")["events"].values()))
    zenodo = snapshot(ZENODO_URL, "zenodo_16877102.json")
    selected = [{**item, "kind": "strain", "filename": Path(urlsplit(item["url"]).path).name}
                for item in event["strain"] if item["format"] == "hdf5" and item["sampling_rate"] == 4096]
    if sorted(item["detector"] for item in selected) != ["H1", "L1"]:
        raise ValueError("Expected exactly two detectors")
    filename = "posterior_samples_NRSur7dq4.h5"
    posterior = next(item for item in zenodo["files"] if item["key"] == filename)
    selected.append({"kind": "published_GR_posterior", "filename": filename,
                     "url": posterior["links"]["self"], "publisher_size": posterior["size"],
                     "publisher_checksum": posterior["checksum"]})
    with ThreadPoolExecutor(max_workers=2) as executor:
        products = list(executor.map(download, selected))
    report = {"event": event["commonName"], "peak_gps_seconds": event["GPS"], "download_workers": 2,
              "sources": [EVENT_URL, ZENODO_URL], "products": products,
              "metadata_sha256": {name: sha256(RAW / name) for name in ("event_v1.json", "zenodo_16877102.json")},
              "script_sha256": sha256(Path(__file__)),
              "limitations": ["Data acquisition and structural checks only; no independent detection or GR test",
                  "Published posterior assumes GR and uses the full signal; it is not independent ringdown evidence",
                  "Retain and apply quality and injection masks before science inference",
                  "4 kHz data are for pilot work; evaluate downsampling and calibration before precision ringdown fitting",
                  "GWOSC strain has local SHA256 but no publisher digest in this event response"]}
    output = ROOT / "data/index/gw250114_pilot_manifest.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
