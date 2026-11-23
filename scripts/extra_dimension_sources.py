"""Fetch the bounded reading set, or verify and extract it offline."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess

from geometry_bridge_benchmark import ROOT, digest, source_records

CONFIG = ROOT / "config/extra_dimension_sources_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/extra-dimension-v1"
OUT = ROOT / "data/derived/extra-dimension-v1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    if digest((ROOT / "docs/extra_dimension_next_steps_20260922.md").read_bytes()) != config["plan_sha256"]:
        raise ValueError("Plan hash changed")
    if digest((ROOT / "scripts/geometry_bridge_benchmark.py").read_bytes()) != "4c60374be74729367dae6d22e95ea1d6ae59cfd45955c56bfa50e2eed8799c27":
        raise ValueError("Source helper changed")
    if shutil.disk_usage(ROOT).free < 100 * 1024**3 + 50 * 1024**2:
        raise ValueError("Insufficient disk reserve")
    # Match source identities across receipts, including aliases in other folders.
    identities = {item["arxiv_version"] for item in config["sources"]}
    for receipt_path in (ROOT / "data/raw").rglob("*.receipt.json"):
        if receipt_path.parent == RAW:
            continue
        receipt = json.loads(receipt_path.read_text())
        if receipt.get("arxiv_version") in identities:
            raise ValueError(f"Reuse cached source instead of fetching: {receipt_path}")
    records = source_records(config, fetch=args.fetch, raw=RAW)
    OUT.mkdir(parents=True, exist_ok=True)
    for record in records:
        path = ROOT / record["path"]
        target = OUT / (path.stem + ".txt")
        extracted = subprocess.run(["pdftotext", "-layout", str(path), "-"],
                                   capture_output=True, check=True)
        payload = extracted.stdout
        if target.exists() and target.read_bytes() != payload:
            raise ValueError("Existing extraction changed; preserve previous output")
        if not target.exists():
            with target.open("xb") as stream:
                stream.write(payload)
        record.update(text_path=str(target.relative_to(ROOT)),
                      text_sha256=digest(payload),
                      extraction_stderr=extracted.stderr.decode("utf-8", errors="replace"))
    acquired = sum(path.stat().st_size for path in RAW.iterdir() if path.is_file())
    retained = acquired + sum(path.stat().st_size for path in OUT.iterdir() if path.is_file())
    if retained + 1024**2 > 50 * 1024**2:
        raise ValueError("Retained-file allowance exceeded")
    report = {"sources": records, "new_source_acquisition_bytes": acquired,
              "cumulative_counted_acquisition_bytes": 2213979527 + acquired,
              "config_sha256": digest(CONFIG.read_bytes()),
              "script_sha256": digest(Path(__file__).read_bytes())}
    payload = json.dumps(report, indent=2) + "\n"
    target = OUT / "sources.json"
    if target.exists() and target.read_text() != payload:
        raise ValueError("Source manifest changed; preserve previous version")
    if not target.exists():
        with target.open("x") as stream:
            stream.write(payload)
    print(payload)


if __name__ == "__main__":
    main()
