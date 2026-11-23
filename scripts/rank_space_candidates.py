#!/usr/bin/env python3
"""Rank first-pass Abell 2744 space-object candidates from local catalogs."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
import astropy.units as u


AGN_LINES = ["Ne5[3426]", "C4[1548]", "He2[1640]", "C3[1909]"]
STRONG_LINES = ["H1[6563]", "H1[4861]", "O3[5007]", "O3[4959]", "H1[4340]"]
QSO1A = SkyCoord(3.579833333333333 * u.deg, -30.40157222222222 * u.deg)


def line_score(record, names: list[str]) -> tuple[int, list[str]]:
    score = 0
    hits: list[str] = []
    for name in names:
        if name in record.array.names:
            try:
                val = int(record[name])
            except Exception:
                val = 0
            if val > 0:
                score += 1
                hits.append(name)
    return score, hits


def nearest_multiband_id(ra: float, dec: float, coords: SkyCoord, ids: np.ndarray) -> tuple[str, float]:
    source = SkyCoord(ra * u.deg, dec * u.deg)
    sep = source.separation(coords).arcsec
    index = int(np.nanargmin(sep))
    return str(ids[index]), float(sep[index])


def load_multiband(path: Path) -> tuple[SkyCoord, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        data = hdul["ISO"].data
        coords = SkyCoord(np.asarray(data["RA"], dtype=float) * u.deg, np.asarray(data["DEC"], dtype=float) * u.deg)
        ids = np.asarray(data["ID"])
        return coords, ids


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--nirspec",
        type=Path,
        default=Path("data/raw/glass-jwst/hlsp_glass-jwst_jwst_nirspec_abell2744_v1_cat.fits"),
    )
    parser.add_argument(
        "--multiband",
        type=Path,
        default=Path("data/raw/glass-jwst/hlsp_glass-jwst_jwst-hst_multi_abell2744_multiband_v1.0_cat.fits"),
    )
    parser.add_argument("--out", type=Path, default=Path("data/index/space_thing_candidates.csv"))
    args = parser.parse_args()

    mb_coords, mb_ids = load_multiband(args.multiband)
    candidates: list[dict[str, str]] = []

    with fits.open(args.nirspec, memmap=True) as hdul:
        for hdu_index in range(1, len(hdul)):
            table = hdul[hdu_index].data
            if table is None:
                continue
            for rec in table:
                try:
                    z = float(rec["z_spec"])
                except Exception:
                    continue
                if not np.isfinite(z):
                    continue
                ra = float(rec["RA"])
                dec = float(rec["DEC"])
                agn_score, agn_hits = line_score(rec, AGN_LINES)
                strong_score, strong_hits = line_score(rec, STRONG_LINES)
                qso_sep = SkyCoord(ra * u.deg, dec * u.deg).separation(QSO1A).arcsec
                mb_id, mb_sep = nearest_multiband_id(ra, dec, mb_coords, mb_ids)

                high_z_score = 0
                if z >= 7:
                    high_z_score = 40
                elif z >= 5:
                    high_z_score = 25
                elif z >= 3:
                    high_z_score = 10

                spectral_line_score = strong_score * 6 + agn_score * 12
                lensing_score = 12
                qso_neighborhood_score = 20 if qso_sep <= 30 else 0
                black_hole_evidence_score = agn_score * 20 + (10 if z >= 5 and strong_score >= 2 else 0)
                frontier_score = (
                    high_z_score
                    + spectral_line_score
                    + lensing_score
                    + qso_neighborhood_score
                    + black_hole_evidence_score
                )

                if frontier_score < 30:
                    continue

                candidates.append(
                    {
                        "frontier_score": str(frontier_score),
                        "msa_id": str(int(rec["MSA_ID"])),
                        "multiband_id": mb_id,
                        "multiband_sep_arcsec": f"{mb_sep:.3f}",
                        "ra": f"{ra:.8f}",
                        "dec": f"{dec:.8f}",
                        "z_spec": f"{z:.5f}",
                        "catalog_hdu": hdul[hdu_index].name,
                        "program": str(rec["Program"]).strip(),
                        "flag": str(rec["flag"]),
                        "high_redshift_score": str(high_z_score),
                        "spectral_line_score": str(spectral_line_score),
                        "black_hole_evidence_score": str(black_hole_evidence_score),
                        "lensing_score": str(lensing_score),
                        "qso1a_sep_arcsec": f"{qso_sep:.3f}",
                        "agn_line_hits": ";".join(agn_hits),
                        "strong_line_hits": ";".join(strong_hits),
                        "candidate_reason": candidate_reason(z, agn_hits, strong_hits, qso_sep),
                    }
                )

    candidates.sort(key=lambda row: int(row["frontier_score"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "frontier_score",
        "msa_id",
        "multiband_id",
        "multiband_sep_arcsec",
        "ra",
        "dec",
        "z_spec",
        "catalog_hdu",
        "program",
        "flag",
        "high_redshift_score",
        "spectral_line_score",
        "black_hole_evidence_score",
        "lensing_score",
        "qso1a_sep_arcsec",
        "agn_line_hits",
        "strong_line_hits",
        "candidate_reason",
    ]
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(candidates)

    print(f"Wrote {len(candidates)} candidates to {args.out}")
    for row in candidates[:20]:
        print(
            f"score={row['frontier_score']} z={row['z_spec']} msa={row['msa_id']} "
            f"mb={row['multiband_id']} agn={row['agn_line_hits']} lines={row['strong_line_hits']} "
            f"reason={row['candidate_reason']}"
        )
    return 0


def candidate_reason(z: float, agn_hits: list[str], strong_hits: list[str], qso_sep: float) -> str:
    reasons: list[str] = []
    if z >= 7:
        reasons.append("very-high-redshift")
    elif z >= 5:
        reasons.append("high-redshift")
    if agn_hits:
        reasons.append("agn-like-line-flags")
    if len(strong_hits) >= 3:
        reasons.append("multiple-strong-lines")
    if qso_sep <= 30:
        reasons.append("near-qso1a")
    reasons.append("abell2744-lensing-field")
    return ";".join(reasons)


if __name__ == "__main__":
    raise SystemExit(main())
