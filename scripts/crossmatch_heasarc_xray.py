#!/usr/bin/env python3
"""Cross-match ranked candidates against HEASARC X-ray catalogs."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.heasarc import Heasarc


CATALOGS = ["csc", "xmmssc", "xray"]


def table_value(row, names: tuple[str, ...]) -> str:
    for name in names:
        if name in row.colnames:
            return str(row[name])
    return ""


def separation_arcsec(coord: SkyCoord, row) -> str:
    try:
        other = SkyCoord(float(table_value(row, ("ra", "RA"))) * u.deg, float(table_value(row, ("dec", "DEC"))) * u.deg)
        return f"{coord.separation(other).arcsec:.3f}"
    except Exception:
        return ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/space_thing_candidates.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/top_candidate_xray_crossmatch.csv"))
    parser.add_argument("--top", type=int, default=25)
    parser.add_argument("--radius-arcsec", type=float, default=5.0)
    parser.add_argument("--workers", type=int, default=1, help="Parallel HEASARC query workers. Use modest values for remote services.")
    args = parser.parse_args()

    with args.candidates.open(newline="", encoding="utf-8") as handle:
        candidates = list(csv.DictReader(handle))
    candidates.sort(key=lambda row: int(row["frontier_score"]), reverse=True)
    candidates = candidates[: args.top]

    rows: list[dict[str, str]] = []
    jobs = [(candidate, catalog) for candidate in candidates for catalog in CATALOGS]
    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            futures = {
                executor.submit(query_one, candidate, catalog, args.radius_arcsec): (candidate, catalog)
                for candidate, catalog in jobs
            }
            for done_count, future in enumerate(as_completed(futures), start=1):
                rows.extend(future.result())
                if done_count % 15 == 0 or done_count == len(futures):
                    print(f"checked {done_count}/{len(futures)} candidate-catalog pairs")
    else:
        for candidate, catalog in jobs:
            rows.extend(query_one(candidate, catalog, args.radius_arcsec))
            if catalog == CATALOGS[-1]:
                print(f"checked MSA {candidate['msa_id']} z={candidate['z_spec']}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "candidate_frontier_score",
        "candidate_msa_id",
        "candidate_multiband_id",
        "candidate_z_spec",
        "candidate_ra",
        "candidate_dec",
        "candidate_reason",
        "catalog",
        "match_status",
        "match_name",
        "match_ra",
        "match_dec",
        "separation_arcsec",
        "note",
    ]
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    matches = [row for row in rows if row["match_status"] == "match"]
    print(f"Wrote {len(rows)} cross-match rows to {args.out}; matches={len(matches)}")
    for row in matches[:30]:
        print(
            f"msa={row['candidate_msa_id']} z={row['candidate_z_spec']} "
            f"catalog={row['catalog']} match={row['match_name']}"
        )
    return 0


def query_one(candidate: dict[str, str], catalog: str, radius_arcsec: float) -> list[dict[str, str]]:
    heasarc = Heasarc()
    coord = SkyCoord(float(candidate["ra"]) * u.deg, float(candidate["dec"]) * u.deg)
    try:
        table = heasarc.query_region(coord, catalog=catalog, radius=radius_arcsec * u.arcsec)
    except Exception as exc:
        return [base_row(candidate, catalog, "query_error", str(exc), "", "", "", "")]
    if table is None or len(table) == 0:
        return [base_row(candidate, catalog, "no_match", "", "", "", "", "")]
    rows = []
    for match in table:
        rows.append(
            base_row(
                candidate,
                catalog,
                "match",
                "",
                table_value(match, ("name", "source_name", "src_name", "iauname", "unique_id")),
                table_value(match, ("ra", "RA")),
                table_value(match, ("dec", "DEC")),
                separation_arcsec(coord, match),
            )
        )
    return rows


def base_row(
    candidate: dict[str, str],
    catalog: str,
    status: str,
    note: str,
    match_name: str,
    match_ra: str,
    match_dec: str,
    separation: str,
) -> dict[str, str]:
    return {
        "candidate_frontier_score": candidate["frontier_score"],
        "candidate_msa_id": candidate["msa_id"],
        "candidate_multiband_id": candidate["multiband_id"],
        "candidate_z_spec": candidate["z_spec"],
        "candidate_ra": candidate["ra"],
        "candidate_dec": candidate["dec"],
        "candidate_reason": candidate["candidate_reason"],
        "catalog": catalog,
        "match_status": status,
        "match_name": match_name,
        "match_ra": match_ra,
        "match_dec": match_dec,
        "separation_arcsec": separation,
        "note": note,
    }


if __name__ == "__main__":
    raise SystemExit(main())
