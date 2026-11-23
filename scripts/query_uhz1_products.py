#!/usr/bin/env python3
"""Query JWST/MAST products for the UHZ1 black-hole-candidate field.

This is deliberately metadata-first. It records the JWST Program 2561 products
near the published UHZ1 coordinates so the next download step can be small,
ranked, and reproducible.
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path

from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.mast import Observations


UHZ1_RA_DEG = 3.56708333
UHZ1_DEC_DEG = -30.37786111


def as_text(row, name: str) -> str:
    if name not in row.colnames:
        return ""
    value = row[name]
    return "" if value is None else str(value)


def as_size_mb(value: object) -> str:
    try:
        size = int(value)
    except Exception:
        return ""
    return f"{size / 1024 / 1024:.3f}"


def product_score(product) -> int:
    filename = as_text(product, "productFilename").lower()
    description = as_text(product, "description").lower()
    product_type = as_text(product, "productType").upper()
    text = f"{filename} {description}"

    score = 0
    if filename.endswith(".fits"):
        score += 20
    if product_type == "SCIENCE":
        score += 20
    if "_x1d" in text or "_c1d" in text:
        score += 55
    if "_s2d" in text:
        score += 35
    if "_i2d" in text:
        score += 45
    if "_cal" in text:
        score += 10
    if "nirspec" in text:
        score += 25
    if "nircam" in text:
        score += 20
    if "prism" in text:
        score += 25
    for filter_name in ("f444w", "f410m", "f356w", "f277w", "f200w", "f150w", "f115w"):
        if filter_name in text:
            score += 12
    if "rate" in text or "uncal" in text:
        score -= 25

    try:
        size = int(product["size"])
    except Exception:
        size = -1
    if 0 < size <= 80_000_000:
        score += 20
    elif 80_000_000 < size <= 600_000_000:
        score += 8
    elif size > 1_500_000_000:
        score -= 35
    return score


FIELDNAMES = [
    "target_name",
    "target_ra",
    "target_dec",
    "target_z",
    "source_anchor",
    "separation_arcsec",
    "product_score",
    "obsid",
    "obs_id",
    "proposal_id",
    "instrument_name",
    "filters",
    "dataproduct_type",
    "obs_calib_level",
    "product_calib_level",
    "productFilename",
    "productType",
    "description",
    "size",
    "size_mb",
    "dataURI",
]


def already_queried_obsids(path: Path) -> set[str]:
    if not path.exists():
        return set()
    with path.open(newline="", encoding="utf-8") as handle:
        return {row["obs_id"] for row in csv.DictReader(handle) if row.get("obs_id")}


def product_to_row(product, obs_row, score: int, proposal_id: str) -> dict[str, str]:
    return {
        "target_name": "UHZ1",
        "target_ra": f"{UHZ1_RA_DEG:.8f}",
        "target_dec": f"{UHZ1_DEC_DEG:.8f}",
        "target_z": "10.1",
        "source_anchor": "Chandra/JWST external black-hole candidate",
        "separation_arcsec": "0.0",
        "product_score": str(score),
        "obsid": as_text(product, "obsID"),
        "obs_id": as_text(obs_row, "obs_id"),
        "proposal_id": as_text(obs_row, "proposal_id") or proposal_id,
        "instrument_name": as_text(obs_row, "instrument_name"),
        "filters": as_text(obs_row, "filters"),
        "dataproduct_type": as_text(obs_row, "dataproduct_type"),
        "obs_calib_level": as_text(obs_row, "calib_level"),
        "product_calib_level": as_text(product, "calib_level"),
        "productFilename": as_text(product, "productFilename"),
        "productType": as_text(product, "productType"),
        "description": as_text(product, "description"),
        "size": as_text(product, "size"),
        "size_mb": as_size_mb(product["size"]) if "size" in product.colnames else "",
        "dataURI": as_text(product, "dataURI"),
    }


def append_rows(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    write_header = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        if write_header:
            writer.writeheader()
        writer.writerows(rows)


def sort_manifest(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    rows.sort(key=lambda row: (-int(row["product_score"]), float(row["size_mb"] or "999999"), row["productFilename"]))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
    return rows


def fetch_products_per_observation(
    obs,
    out: Path,
    proposal_id: str,
    delay_seconds: float,
    min_score: int,
    resume: bool,
):
    done = already_queried_obsids(out) if resume else set()
    if out.exists() and not resume:
        out.unlink()

    for index, obs_row in enumerate(obs, start=1):
        obs_id = as_text(obs_row, "obs_id")
        obsid = as_text(obs_row, "obsid")
        if obsid in done:
            print(f"obs {index:02d}/{len(obs)}: {obs_id or obsid} already recorded, skipping", flush=True)
            continue
        try:
            products = Observations.get_product_list(obs[index - 1 : index])
        except Exception as exc:
            print(f"warning: product query failed for {obs_id or obsid}: {exc.__class__.__name__}: {exc}", flush=True)
            continue

        rows = []
        for product in products:
            score = product_score(product)
            if score >= min_score:
                rows.append(product_to_row(product, obs_row, score, proposal_id))
        append_rows(out, rows)
        print(
            f"obs {index:02d}/{len(obs)}: {obs_id or obsid} -> "
            f"{len(products)} products, {len(rows)} scored rows",
            flush=True,
        )
        if delay_seconds:
            time.sleep(delay_seconds)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data/manifests/uhz1_program2561_products.csv"))
    parser.add_argument("--proposal-id", default="2561")
    parser.add_argument("--radius-arcsec", type=float, default=10.0)
    parser.add_argument("--delay-seconds", type=float, default=0.2)
    parser.add_argument("--min-score", type=int, default=50)
    parser.add_argument("--no-resume", action="store_true")
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    obs = Observations.query_criteria(
        obs_collection="JWST",
        proposal_id=args.proposal_id,
        coordinates=coord,
        radius=args.radius_arcsec * u.arcsec,
    )
    print(f"found {len(obs)} JWST observations near UHZ1 for proposal {args.proposal_id}", flush=True)
    if len(obs) == 0:
        return 1

    fetch_products_per_observation(
        obs,
        args.out,
        args.proposal_id,
        args.delay_seconds,
        args.min_score,
        resume=not args.no_resume,
    )
    if not args.out.exists():
        print("no products returned")
        return 1

    rows = sort_manifest(args.out)
    total_mb = sum(float(row["size_mb"] or "0") for row in rows)
    print(f"wrote {len(rows)} scored product rows to {args.out}; listed size {total_mb:.3f} MB")
    for row in rows[:30]:
        print(
            f"score={row['product_score']} size={row['size_mb']}MB "
            f"{row['instrument_name']} {row['filters']} {row['productFilename']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
