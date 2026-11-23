#!/usr/bin/env python3
"""Fetch bounded primary reference products for the approved bridge protocol."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/physics-bridge-references"
PROTOCOL = ROOT / "config/physics_bridge_protocol_v1.json"


def digest(path, algorithm="sha256"):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, algorithm).hexdigest()


def download(item):
    path = RAW / item["filename"]
    receipt = path.with_suffix(path.suffix + ".receipt.json")
    if path.exists() and receipt.exists():
        old = json.loads(receipt.read_text())
        if old["url"] == item["url"] and digest(path) == old["sha256"]:
            return old
        raise ValueError("Cached reference integrity mismatch")
    for attempt in range(4):
        try:
            temporary = path.with_suffix(path.suffix + ".partial")
            with urlopen(item["url"], timeout=90) as response, temporary.open("wb") as stream:
                expected = response.headers.get("Content-Length")
                size = 0
                last_report = time.monotonic()
                while block := response.read(1024 * 1024):
                    size += len(block)
                    if size > item["maximum_bytes"]:
                        raise ValueError("Reference exceeds approved per-product allowance")
                    stream.write(block)
                    if time.monotonic() - last_report > 15:
                        print(f"{item['filename']}: {size / 1e6:.1f} MB", flush=True)
                        last_report = time.monotonic()
            if expected and size != int(expected):
                raise ValueError("Incomplete transport")
            if "publisher_size" in item and size != item["publisher_size"]:
                raise ValueError("Publisher size mismatch")
            if "publisher_checksum" in item:
                algorithm, expected_hash = item["publisher_checksum"].split(":", 1)
                if digest(temporary, algorithm) != expected_hash:
                    raise ValueError("Publisher digest mismatch")
            if item["kind"] == "archive":
                with tarfile.open(temporary, "r:gz") as archive:
                    members = archive.getmembers()
                    if any(Path(member.name).is_absolute() or ".." in Path(member.name).parts for member in members):
                        raise ValueError("Unsafe member path in reference archive")
                item["archive_members"] = len(members)
            elif item["kind"] == "spice_ik" and not temporary.read_bytes().startswith(b"KPL/IK"):
                raise ValueError("Expected SPICE IK")
            temporary.replace(path)
            result = {**item, "path": str(path.relative_to(ROOT)), "bytes": size, "sha256": digest(path),
                      "retrieved_utc": datetime.now(timezone.utc).isoformat()}
            receipt.write_text(json.dumps(result, indent=2) + "\n")
            print(f"VERIFIED {item['filename']}: {size} bytes", flush=True)
            return result
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--companion", action="store_true", help="Also fetch the 1.7 GB spectroscopy reference bundle")
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    protocol = json.loads(PROTOCOL.read_text())
    items = []
    records = [(16877102, "GW250114_data_release.tar.gz")]
    if args.companion:
        records.append((17018009, "TGR_companion_S250114ax_results.tar.gz"))
    for record, name in records:
        path = RAW / f"zenodo_{record}.json"
        if not path.exists():
            with urlopen(f"https://zenodo.org/api/records/{record}", timeout=60) as response:
                payload = response.read(2_000_001)
            if len(payload) > 2_000_000:
                raise ValueError("Unexpected reference metadata size")
            json.loads(payload)
            path.write_bytes(payload)
        data = json.loads(path.read_text())
        entry = next(item for item in data["files"] if item["key"] == name)
        items.append({"filename": name, "kind": "archive", "url": entry["links"]["self"],
            "publisher_size": entry["size"], "publisher_checksum": entry["checksum"], "maximum_bytes": entry["size"]})
    items.append({"filename": "msgr_rs_v111.ti", "kind": "spice_ik", "maximum_bytes": 100000,
        "url": "https://naif.jpl.nasa.gov/pub/naif/pds/data/mess-e_v_h-spice-6-v1.0/messsp_1000/data/ik/msgr_rs_v111.ti"})
    existing = sum(path.stat().st_size for path in RAW.iterdir() if path.is_file())
    required = sum(item["maximum_bytes"] for item in items if not (RAW / item["filename"]).exists())
    if existing + required > protocol["resources"]["additional_data_bytes_max"]:
        raise ValueError("Reference acquisition exceeds cycle data budget")
    if shutil.disk_usage(ROOT).free - required < protocol["resources"]["free_disk_bytes_min"]:
        raise ValueError("Download would breach free disk reserve")
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(download, items))
    report = {"protocol_sha256": digest(PROTOCOL), "http_workers": 2, "products": results,
              "script_sha256": digest(Path(__file__)), "note": "Reference products; not new validation observations. No archive scripts executed."}
    out = ROOT / "data/index/physics_bridge_reference_manifest.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
