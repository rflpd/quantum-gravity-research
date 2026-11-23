#!/usr/bin/env python3
"""Verify existing native-rate strain against the official GWOSC MD5 listing."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
URL = "https://gwosc.org/archive/md5/O4b_16KHZ_R1/strain-hdf.txt"


def main():
    out = ROOT / "data/raw/physics-bridge-references/O4b_16KHZ_R1_strain_hdf_md5.txt"
    if out.exists():
        payload = out.read_bytes()
    else:
        if shutil.disk_usage(ROOT).free < 107374182400 + 2_000_000:
            raise ValueError("Free reserve would be exceeded")
        with urlopen(URL, timeout=30) as response:
            payload = response.read(2_000_001)
        if len(payload) > 2_000_000:
            raise ValueError("Publisher metadata exceeds download bound")
        out.write_bytes(payload)
    entries = {}
    for line in payload.decode("ascii").splitlines():
        checksum, path = line.split(maxsplit=1)
        if not re.fullmatch("[a-f0-9]{32}", checksum):
            raise ValueError("Invalid publisher MD5 entry")
        filename = PurePosixPath(path).name
        if filename in entries:
            raise ValueError("Duplicate publisher filename")
        entries[filename] = checksum
    manifest_path = ROOT / "data/index/gw250114_native_rate_manifest.json"
    products = json.loads(manifest_path.read_text())["products"]
    rows = []
    for product in products:
        path = ROOT / product["path"]
        with path.open("rb") as stream:
            actual = hashlib.file_digest(stream, "md5").hexdigest()
        expected = entries[path.name]
        if actual != expected:
            raise ValueError(f"Publisher checksum mismatch: {path.name}")
        rows.append({"path": product["path"], "detector": product["detector"],
            "publisher_md5": expected, "local_md5": actual, "verified": True})
    report = {"created_utc": datetime.now(timezone.utc).isoformat(), "publisher_url": URL,
        "publisher_listing_path": str(out.relative_to(ROOT)), "publisher_listing_bytes": len(payload),
        "publisher_listing_sha256": hashlib.sha256(payload).hexdigest(), "products": rows,
        "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "limitations": ["Publisher MD5 checks transport identity, not calibration correctness or cryptographic authenticity",
            "This verifies the public native strain, not the private input to the published companion run"]}
    path = ROOT / "data/index/gw250114_publisher_hash_verification.json"
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
