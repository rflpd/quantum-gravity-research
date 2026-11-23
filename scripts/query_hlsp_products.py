#!/usr/bin/env python3
"""Query MAST HLSP products by provenance name."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from astroquery.mast import Observations


SCIENCE_TOKENS = (
    "spec1d",
    "spec2d",
    "cat",
    "catalog",
    "phot",
    "x1d",
    "s2d",
    "i2d",
    "prism",
    "g235h",
    "g395h",
    "nirspec",
    "nircam",
    "miri",
)


def as_text(row, key: str) -> str:
    try:
        value = row[key]
    except Exception:
        return ""
    return "" if value is None else str(value)


def product_score(product) -> int:
    filename = as_text(product, "productFilename").lower()
    description = as_text(product, "description").lower()
    product_type = as_text(product, "productType").upper()
    text = f"{filename} {description}"
    score = 0
    if product_type == "SCIENCE":
        score += 20
    if filename.endswith(".fits"):
        score += 20
    if "spec1d" in text or "_x1d" in text or "_c1d" in text:
        score += 50
    if "spec2d" in text or "_s2d" in text:
        score += 30
    if "catalog" in text or "_cat" in text or "phot" in text:
        score += 35
    if "prism" in text:
        score += 25
    if "g235h" in text or "g395h" in text:
        score += 15
    if "nirspec" in text:
        score += 20
    if any(token in text for token in SCIENCE_TOKENS):
        score += 10
    try:
        size = int(product["size"])
    except Exception:
        size = -1
    if 0 < size <= 25_000_000:
        score += 18
    elif 0 < size <= 150_000_000:
        score += 10
    elif size > 1_000_000_000:
        score -= 40
    return score


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provenance", required=True, help="MAST provenance_name, e.g. wide, jades, fresco.")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--min-score", type=int, default=70)
    parser.add_argument("--top", type=int, default=200)
    args = parser.parse_args()

    obs = Observations.query_criteria(provenance_name=args.provenance)
    products = Observations.get_product_list(obs)
    rows = []
    for product in products:
        score = product_score(product)
        if score < args.min_score:
            continue
        try:
            size = int(product["size"])
        except Exception:
            size = -1
        obs_match = obs[obs["obsid"] == product["obsID"]] if "obsID" in product.colnames else []
        obs_row = obs_match[0] if len(obs_match) else None
        rows.append(
            {
                "provenance": args.provenance,
                "product_score": str(score),
                "obs_id": as_text(obs_row, "obs_id") if obs_row is not None else "",
                "obsid": as_text(product, "obsID"),
                "proposal_id": as_text(obs_row, "proposal_id") if obs_row is not None else "",
                "target_name": as_text(obs_row, "target_name") if obs_row is not None else "",
                "instrument_name": as_text(obs_row, "instrument_name") if obs_row is not None else "",
                "filters": as_text(obs_row, "filters") if obs_row is not None else "",
                "dataproduct_type": as_text(obs_row, "dataproduct_type") if obs_row is not None else "",
                "calib_level": as_text(product, "calib_level"),
                "productFilename": as_text(product, "productFilename"),
                "productType": as_text(product, "productType"),
                "description": as_text(product, "description"),
                "size": str(size),
                "size_mb": f"{size / 1024 / 1024:.6g}" if size >= 0 else "",
                "dataURI": as_text(product, "dataURI"),
            }
        )
    rows.sort(key=lambda row: (-int(row["product_score"]), float(row["size_mb"] or "999999"), row["productFilename"]))
    rows = rows[: args.top]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = list(rows[0].keys()) if rows else [
            "provenance",
            "product_score",
            "obs_id",
            "obsid",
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
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    total_mb = sum(float(row["size_mb"] or 0) for row in rows)
    print(f"observations={len(obs)} products={len(products)}")
    print(f"wrote {len(rows)} rows to {args.out}; selected size={total_mb:.3f} MB")
    for row in rows[:20]:
        print(f"{row['product_score']:>3} {row['size_mb']:>9} MB {row['productFilename']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
