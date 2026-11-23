#!/usr/bin/env python3
"""Download a small, reproducible pilot subset of UHZ1 JWST products."""

from __future__ import annotations

import argparse
import csv
import subprocess
from pathlib import Path


SOURCE_TOKEN = "s000036792"
REQUIRED_SUFFIXES = (
    "_x1d.fits",
    "_s2d.fits",
    "_x1d.png",
    "_s2d.jpg",
)


def read_manifest(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def selected_rows(rows: list[dict[str, str]], max_total_mb: float) -> list[dict[str, str]]:
    chosen: list[dict[str, str]] = []
    seen: set[str] = set()
    total_mb = 0.0

    source_rows = [
        row
        for row in rows
        if SOURCE_TOKEN in row["productFilename"]
        and row["dataURI"].startswith("mast:")
        and any(row["productFilename"].endswith(suffix) for suffix in REQUIRED_SUFFIXES)
    ]
    source_rows.sort(key=lambda row: (-int(row["product_score"]), float(row["size_mb"] or "999999")))

    for row in source_rows:
        filename = row["productFilename"]
        if filename in seen:
            continue
        size_mb = float(row["size_mb"] or "0")
        if total_mb + size_mb > max_total_mb:
            continue
        chosen.append(row)
        seen.add(filename)
        total_mb += size_mb

    return chosen


def download(row: dict[str, str], outdir: Path) -> Path:
    local_path = outdir / row["productFilename"]
    url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri={row['dataURI']}"
    if not local_path.exists() or local_path.stat().st_size == 0:
        subprocess.run(["curl", "-L", "--fail", "-o", str(local_path), url], check=True)
    return local_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/manifests/uhz1_program2561_products.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/raw/uhz1-program2561"))
    parser.add_argument("--max-total-mb", type=float, default=25.0)
    args = parser.parse_args()

    rows = read_manifest(args.manifest)
    chosen = selected_rows(rows, args.max_total_mb)
    args.outdir.mkdir(parents=True, exist_ok=True)

    download_manifest = args.outdir / "downloaded_uhz1_pilot.csv"
    fieldnames = [
        "target_name",
        "target_ra",
        "target_dec",
        "target_z",
        "product_score",
        "obs_id",
        "instrument_name",
        "filters",
        "productFilename",
        "size_mb",
        "dataURI",
        "local_path",
    ]
    with download_manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in chosen:
            local_path = download(row, args.outdir)
            writer.writerow({name: row.get(name, "") for name in fieldnames if name != "local_path"} | {"local_path": str(local_path)})

    print(f"selected/downloaded {len(chosen)} UHZ1 pilot products")
    print(f"planned size {sum(float(row['size_mb'] or 0) for row in chosen):.3f} MB")
    print(f"wrote {download_manifest}")
    for row in chosen:
        print(f"{row['size_mb']} MB {row['productFilename']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
