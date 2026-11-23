#!/usr/bin/env python3
"""Query MAST products around ranked space-object candidates.

This turns candidate coordinates into a small product manifest. It is still
metadata-first: no science files are downloaded by this script.
"""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.mast import Observations


PREFERRED_TOKENS = (
    "x1d",
    "s3d",
    "c1d",
    "i2d",
    "cal",
    "crf",
    "prism",
    "g395h",
    "g235h",
    "nirspec",
)


def product_score(row) -> int:
    filename = str(row["productFilename"]).lower() if "productFilename" in row.colnames else ""
    description = str(row["description"]).lower() if "description" in row.colnames else ""
    text = f"{filename} {description}"
    score = 0
    if filename.endswith(".fits"):
        score += 20
    if "_x1d" in text or "_c1d" in text:
        score += 45
    if "_s3d" in text:
        score += 40
    if "_i2d" in text:
        score += 20
    if "nirspec" in text:
        score += 25
    if "prism" in text:
        score += 15
    if "g395h" in text or "g235h" in text:
        score += 15
    if str(row["productType"]).upper() == "SCIENCE":
        score += 20
    try:
        size = int(row["size"])
    except Exception:
        size = -1
    if 0 < size <= 250_000_000:
        score += 15
    elif size > 1_000_000_000:
        score -= 30
    return score


def load_candidates(path: Path, limit: int) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    rows.sort(key=lambda row: int(row["frontier_score"]), reverse=True)
    return rows[:limit]


def query_candidate(rank: int, candidate: dict[str, str], radius_arcsec: float) -> list[dict[str, str]]:
    out_rows = []
    coord = SkyCoord(float(candidate["ra"]) * u.deg, float(candidate["dec"]) * u.deg)
    obs = Observations.query_region(coord, radius=radius_arcsec * u.arcsec)
    if len(obs) == 0:
        print(f"candidate {rank}: MSA {candidate['msa_id']} -> observations 0")
        return out_rows
    obs = obs[obs["obs_collection"] == "JWST"]
    if len(obs) == 0:
        print(f"candidate {rank}: MSA {candidate['msa_id']} -> JWST observations 0")
        return out_rows
    products = Observations.get_product_list(obs)
    for product in products:
        try:
            size = int(product["size"])
        except Exception:
            size = -1
        score = product_score(product)
        if score < 50:
            continue
        obs_match = obs[obs["obsid"] == product["obsID"]]
        obs_row = obs_match[0] if len(obs_match) else None
        out_rows.append(
            {
                "candidate_rank": str(rank),
                "candidate_frontier_score": candidate["frontier_score"],
                "candidate_msa_id": candidate["msa_id"],
                "candidate_multiband_id": candidate["multiband_id"],
                "candidate_z_spec": candidate["z_spec"],
                "candidate_ra": candidate["ra"],
                "candidate_dec": candidate["dec"],
                "candidate_reason": candidate["candidate_reason"],
                "product_score": str(score),
                "obs_id": str(obs_row["obs_id"]) if obs_row is not None and "obs_id" in obs.colnames else "",
                "proposal_id": str(obs_row["proposal_id"]) if obs_row is not None and "proposal_id" in obs.colnames else "",
                "target_name": str(obs_row["target_name"]) if obs_row is not None and "target_name" in obs.colnames else "",
                "instrument_name": str(obs_row["instrument_name"]) if obs_row is not None and "instrument_name" in obs.colnames else "",
                "filters": str(obs_row["filters"]) if obs_row is not None and "filters" in obs.colnames else "",
                "dataproduct_type": str(obs_row["dataproduct_type"]) if obs_row is not None and "dataproduct_type" in obs.colnames else "",
                "calib_level": str(product["calib_level"]) if "calib_level" in products.colnames else "",
                "productFilename": str(product["productFilename"]),
                "productType": str(product["productType"]),
                "description": str(product["description"]),
                "size": str(size),
                "size_mb": f"{size / 1024 / 1024:.3f}" if size >= 0 else "",
                "dataURI": str(product["dataURI"]),
            }
        )
    print(f"candidate {rank}: MSA {candidate['msa_id']} -> observations {len(obs)}, products {len(products)}")
    return out_rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/space_thing_candidates.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/manifests/top_candidate_mast_products.csv"))
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--radius-arcsec", type=float, default=1.5)
    parser.add_argument("--workers", type=int, default=1, help="Parallel MAST query workers. Use modest values for remote services.")
    args = parser.parse_args()

    fieldnames = [
        "candidate_rank",
        "candidate_frontier_score",
        "candidate_msa_id",
        "candidate_multiband_id",
        "candidate_z_spec",
        "candidate_ra",
        "candidate_dec",
        "candidate_reason",
        "product_score",
        "obs_id",
        "proposal_id",
        "target_name",
        "instrument_name",
        "filters",
        "dataproduct_type",
        "calib_level",
        "productFilename",
        "productType",
        "description",
        "size",
        "size_mb",
        "dataURI",
    ]

    out_rows: list[dict[str, str]] = []
    candidates = load_candidates(args.candidates, args.top)
    ranked_candidates = list(enumerate(candidates, start=1))
    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            futures = {
                executor.submit(query_candidate, rank, candidate, args.radius_arcsec): rank
                for rank, candidate in ranked_candidates
            }
            for future in as_completed(futures):
                out_rows.extend(future.result())
    else:
        for rank, candidate in ranked_candidates:
            out_rows.extend(query_candidate(rank, candidate, args.radius_arcsec))

    out_rows.sort(key=lambda row: (int(row["candidate_rank"]), -int(row["product_score"]), float(row["size_mb"] or "999999")))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Wrote {len(out_rows)} product rows to {args.out}")
    for row in out_rows[:30]:
        print(
            f"rank={row['candidate_rank']} msa={row['candidate_msa_id']} "
            f"score={row['product_score']} size={row['size_mb']}MB "
            f"{row['productFilename']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
