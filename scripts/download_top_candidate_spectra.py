#!/usr/bin/env python3
"""Download small x1d spectra for the highest-ranked Abell 2744 candidates."""

from __future__ import annotations

import argparse
import csv
import subprocess
from pathlib import Path


def read_candidates(path: Path, limit: int) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    rows.sort(key=lambda row: int(row["frontier_score"]), reverse=True)
    return rows[:limit]


def read_products(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/space_thing_candidates.csv"))
    parser.add_argument("--products", type=Path, default=Path("data/manifests/proposal2756_spectral_products.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/raw/top-candidate-spectra"))
    parser.add_argument("--top", type=int, default=15)
    parser.add_argument("--max-total-mb", type=float, default=100.0)
    args = parser.parse_args()

    candidates = read_candidates(args.candidates, args.top)
    products = read_products(args.products)
    args.outdir.mkdir(parents=True, exist_ok=True)

    chosen: list[tuple[dict[str, str], dict[str, str]]] = []
    total_mb = 0.0
    for candidate in candidates:
        msa_id = int(candidate["msa_id"])
        token = f"s{msa_id:09d}"
        matches = [
            row
            for row in products
            if token in row["productFilename"]
            and row["productFilename"].endswith("_x1d.fits")
            and row["dataURI"].startswith("mast:")
        ]
        matches.sort(key=lambda row: float(row["size_mb"] or "999999"))
        if not matches:
            continue
        product = matches[0]
        size_mb = float(product["size_mb"] or "0")
        if total_mb + size_mb > args.max_total_mb:
            continue
        chosen.append((candidate, product))
        total_mb += size_mb

    manifest = args.outdir / "downloaded_top_candidate_spectra.csv"
    with manifest.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "frontier_score",
            "msa_id",
            "multiband_id",
            "z_spec",
            "candidate_reason",
            "productFilename",
            "size_mb",
            "dataURI",
            "local_path",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for candidate, product in chosen:
            local_path = args.outdir / product["productFilename"]
            url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri={product['dataURI']}"
            if not local_path.exists() or local_path.stat().st_size == 0:
                subprocess.run(["curl", "-L", "--fail", "-o", str(local_path), url], check=True)
            writer.writerow(
                {
                    "frontier_score": candidate["frontier_score"],
                    "msa_id": candidate["msa_id"],
                    "multiband_id": candidate["multiband_id"],
                    "z_spec": candidate["z_spec"],
                    "candidate_reason": candidate["candidate_reason"],
                    "productFilename": product["productFilename"],
                    "size_mb": product["size_mb"],
                    "dataURI": product["dataURI"],
                    "local_path": str(local_path),
                }
            )

    print(f"Selected/downloaded {len(chosen)} spectra, total planned size {total_mb:.3f} MB")
    print(f"Wrote {manifest}")
    for candidate, product in chosen:
        print(
            f"msa={candidate['msa_id']} z={candidate['z_spec']} "
            f"score={candidate['frontier_score']} file={product['productFilename']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
