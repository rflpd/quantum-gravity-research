#!/usr/bin/env python3
"""Download selected UHZ1 NIRCam mosaics for local cutout/photometry work."""

from __future__ import annotations

import argparse
import csv
import subprocess
from pathlib import Path


DEFAULT_FILTERS = ("F277W", "F356W", "F410M", "F444W")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/manifests/uhz1_program2561_products.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/raw/uhz1-program2561-nircam"))
    parser.add_argument("--filters", nargs="*", default=list(DEFAULT_FILTERS))
    parser.add_argument("--max-total-mb", type=float, default=3600.0)
    args = parser.parse_args()

    with args.manifest.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    wanted = {item.upper() for item in args.filters}
    chosen: list[dict[str, str]] = []
    total_mb = 0.0
    for filter_name in DEFAULT_FILTERS:
        if filter_name not in wanted:
            continue
        filename = f"jw02561-o001_t003_nircam_clear-{filter_name.lower()}_i2d.fits"
        matches = [
            row
            for row in rows
            if row["productFilename"] == filename
            and row["productType"].upper() == "SCIENCE"
            and row["dataURI"].startswith("mast:")
        ]
        if not matches:
            print(f"warning: no manifest row for {filename}")
            continue
        row = matches[0]
        size_mb = float(row["size_mb"] or "0")
        if total_mb + size_mb > args.max_total_mb:
            print(f"skipping {filename}: would exceed {args.max_total_mb:.1f} MB cap")
            continue
        chosen.append(row)
        total_mb += size_mb

    args.outdir.mkdir(parents=True, exist_ok=True)
    out_manifest = args.outdir / "downloaded_uhz1_nircam_images.csv"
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
    with out_manifest.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in chosen:
            local_path = args.outdir / row["productFilename"]
            url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri={row['dataURI']}"
            if not local_path.exists() or local_path.stat().st_size == 0:
                subprocess.run(["curl", "-L", "--fail", "-C", "-", "-o", str(local_path), url], check=True)
            writer.writerow({name: row.get(name, "") for name in fieldnames if name != "local_path"} | {"local_path": str(local_path)})

    print(f"selected/downloaded {len(chosen)} NIRCam mosaics; planned size {total_mb:.3f} MB")
    print(f"wrote {out_manifest}")
    for row in chosen:
        print(f"{row['filters']} {row['size_mb']} MB {row['productFilename']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
