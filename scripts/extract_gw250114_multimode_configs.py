#!/usr/bin/env python3
"""Verify and extract only the six previously indexed development INI files."""

import configparser
import hashlib
import json
from pathlib import Path
import tarfile

from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_SHA = "18d740c816285451532892466d05de603568dc38169f18057bddf78d01eced36"


def main():
    index_path = ROOT / "data/index/gw250114_multimode_metadata_v1.json"
    index = json.loads(index_path.read_text())
    wanted = {}
    for family, entry in index["families"].items():
        for number, item in enumerate(entry["matching_config_members"]):
            wanted[item["name"]] = (f"{family}_{number}_10M.ini", item["bytes"])
    if len(wanted) != 6 or sum(size for _, size in wanted.values()) != 6304:
        raise ValueError("Unexpected configuration allowlist")
    archive_path = ROOT / "data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz"
    if sha256(archive_path) != ARCHIVE_SHA:
        raise ValueError("Archive integrity mismatch")
    output = ROOT / "data/raw/physics-bridge-references/multimode_configs_v1"
    output.mkdir(exist_ok=True)
    products = []
    seen = set()
    with tarfile.open(archive_path, "r|gz") as archive:
        for member in archive:
            if member.name not in wanted:
                continue
            name, size = wanted[member.name]
            if member.name in seen or not member.isfile() or member.size != size:
                raise ValueError("Duplicate or invalid allowlisted member")
            seen.add(member.name)
            payload = archive.extractfile(member).read(size + 1)
            if len(payload) != size:
                raise ValueError("Extracted size mismatch")
            config = configparser.ConfigParser(interpolation=None)
            config.read_string(payload.decode("utf-8"))
            path = output / name
            if path.exists() and path.read_bytes() != payload:
                raise ValueError("Refusing to overwrite changed configuration")
            path.write_bytes(payload)
            products.append({"archive_member": member.name,
                "path": str(path.relative_to(ROOT)), "bytes": size,
                "sha256": hashlib.sha256(payload).hexdigest(),
                "configuration": {section: dict(config[section]) for section in config.sections()}})
    if seen != set(wanted):
        raise ValueError("Missing allowlisted configuration")
    result = {"status": "CONFIGURATIONS_EXTRACTED_NO_POSTERIORS", "archive_sha256": ARCHIVE_SHA,
        "index_sha256": sha256(index_path), "script_sha256": sha256(Path(__file__)),
        "products": sorted(products, key=lambda row: row["path"]),
        "bytes_extracted": sum(row["bytes"] for row in products),
        "notes": ["No result posterior, archive code, symlink or private input path was opened",
                  "Development event already inspected; this is not held-out evidence"]}
    manifest = ROOT / "data/index/gw250114_multimode_configs_v1.json"
    serialized = json.dumps(result, indent=2) + "\n"
    if manifest.exists() and manifest.read_text() != serialized:
        raise ValueError("Existing manifest differs; preserve it and version a new extraction")
    manifest.write_text(serialized)
    print(serialized, flush=True)


if __name__ == "__main__":
    main()
