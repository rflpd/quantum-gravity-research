#!/usr/bin/env python3
"""Query JWST products around ranked JADES frontier candidates."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.mast import Observations


IMAGE_FILTER_PRIORITY = {
    "f277w": 60,
    "f356w": 60,
    "f410m": 55,
    "f444w": 60,
    "f200w": 45,
    "f150w": 40,
    "f115w": 40,
    "f090w": 35,
}


def read_targets(path: Path, top: int) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    rows.sort(key=lambda row: float(row.get("rank_score") or -1), reverse=True)
    return rows[:top]


def write_rows(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def score_product(product) -> int:
    filename = str(product["productFilename"]).lower()
    description = str(product["description"]).lower() if "description" in product.colnames else ""
    text = f"{filename} {description}"
    score = 0
    if filename.endswith(".fits"):
        score += 20
    if "_i2d" in text:
        score += 45
    if "_x1d" in text or "_s2d" in text:
        score += 40
    if "nircam" in text:
        score += 25
    if "nirspec" in text:
        score += 25
    for filt, value in IMAGE_FILTER_PRIORITY.items():
        if filt in text:
            score += value
    if str(product["productType"]).upper() == "SCIENCE":
        score += 20
    try:
        size = int(product["size"])
    except Exception:
        size = -1
    if 0 < size <= 350_000_000:
        score += 20
    elif size > 1_500_000_000:
        score -= 25
    return score


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--targets", type=Path, default=Path("data/index/jades_photometric_frontier_candidates.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/manifests/jades_frontier_candidate_products.csv"))
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--target-id", action="append", default=[], help="Restrict to one or more JADES NIRCam IDs.")
    parser.add_argument("--radius-arcsec", type=float, default=1.5)
    parser.add_argument("--min-score", type=int, default=130)
    parser.add_argument("--proposal-id", action="append", default=[], help="Optional proposal_id filter.")
    parser.add_argument(
        "--filter",
        action="append",
        default=[],
        help="Optional substring filter for observation filters, for example F277W. Can be repeated.",
    )
    parser.add_argument("--max-observations", type=int, default=40)
    args = parser.parse_args()

    out_rows = []
    targets = read_targets(args.targets, args.top)
    if args.target_id:
        wanted = set(args.target_id)
        with args.targets.open(newline="", encoding="utf-8") as handle:
            all_targets = list(csv.DictReader(handle))
        targets = [row for row in all_targets if row.get("jades_nircam_id") in wanted]
    try:
        for rank, target in enumerate(targets, start=1):
            coord = SkyCoord(float(target["ra"]) * u.deg, float(target["dec"]) * u.deg)
            obs = Observations.query_region(coord, radius=args.radius_arcsec * u.arcsec)
            if len(obs):
                obs = obs[obs["obs_collection"] == "JWST"]
            if args.proposal_id and len(obs):
                wanted = set(args.proposal_id)
                obs = obs[[str(row["proposal_id"]) in wanted for row in obs]]
            if args.filter and len(obs):
                wanted_filters = [item.lower() for item in args.filter]
                obs = obs[
                    [
                        any(filt in str(row["filters"]).lower() for filt in wanted_filters)
                        for row in obs
                    ]
                ]
            if len(obs) > args.max_observations:
                obs = obs[: args.max_observations]
            print(f"target {target['jades_nircam_id']} obs={len(obs)}")
            if len(obs) == 0:
                continue
            for obs_row in obs:
                products = Observations.get_product_list(obs_row)
                for product in products:
                    score = score_product(product)
                    if score < args.min_score:
                        continue
                    try:
                        size = int(product["size"])
                    except Exception:
                        size = -1
                    out_rows.append(
                        {
                            "target_rank": str(rank),
                            "target_score": target["rank_score"],
                            "jades_nircam_id": target["jades_nircam_id"],
                            "candidate_label": target["candidate_label"],
                            "photoz_eazy": target["photoz_eazy"],
                            "target_ra": target["ra"],
                            "target_dec": target["dec"],
                            "product_score": str(score),
                            "obs_id": str(obs_row["obs_id"]) if "obs_id" in obs.colnames else "",
                            "proposal_id": str(obs_row["proposal_id"]) if "proposal_id" in obs.colnames else "",
                            "instrument_name": str(obs_row["instrument_name"]) if "instrument_name" in obs.colnames else "",
                            "filters": str(obs_row["filters"]) if "filters" in obs.colnames else "",
                            "target_name": str(obs_row["target_name"]) if "target_name" in obs.colnames else "",
                            "dataproduct_type": str(obs_row["dataproduct_type"]) if "dataproduct_type" in obs.colnames else "",
                            "productFilename": str(product["productFilename"]),
                            "productType": str(product["productType"]),
                            "description": str(product["description"]),
                            "size": str(size),
                            "size_mb": f"{size / 1024 / 1024:.3f}" if size >= 0 else "",
                            "dataURI": str(product["dataURI"]),
                        }
                    )
                write_rows(args.out, out_rows)
    except KeyboardInterrupt:
        write_rows(args.out, out_rows)
        print(f"\ninterrupted; wrote partial rows to {args.out}")
        raise

    if not out_rows:
        print(f"wrote 0 rows to {args.out}")
        return 0

    out_rows.sort(
        key=lambda row: (
            int(row["target_rank"]),
            -int(row["product_score"]),
            float(row["size_mb"] or "999999"),
            row["productFilename"],
        )
    )
    write_rows(args.out, out_rows)

    print(f"wrote {len(out_rows)} rows to {args.out}")
    for row in out_rows[:30]:
        print(
            f"rank={row['target_rank']} id={row['jades_nircam_id']} score={row['product_score']} "
            f"size={row['size_mb']}MB {row['productFilename']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
