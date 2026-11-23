#!/usr/bin/env python3
"""Build local X-ray context tables for UHZ1 from HEASARC catalogs.

This records the Chandra observation coverage and source-catalog matches around
UHZ1. It does not claim a detection by itself; the goal is to make the
multi-observatory evidence trail inspectable and reproducible.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from astropy.coordinates import SkyCoord
from astropy.time import Time
import astropy.units as u
from astroquery.heasarc import Heasarc


UHZ1_RA_DEG = 3.56707080
UHZ1_DEC_DEG = -30.37786060
SOURCE_CATALOGS = ("csc", "cxogsgsrc", "xmmssc", "xray")


def value(row, name: str) -> str:
    if name not in row.colnames:
        return ""
    item = row[name]
    if getattr(item, "mask", False):
        return ""
    return str(item)


def first_value(row, names: tuple[str, ...]) -> str:
    for name in names:
        item = value(row, name)
        if item:
            return item
    return ""


def angular_sep_arcsec(row, coord: SkyCoord) -> float | None:
    try:
        other = SkyCoord(float(first_value(row, ("ra", "RA"))) * u.deg, float(first_value(row, ("dec", "DEC"))) * u.deg)
    except Exception:
        return None
    return float(coord.separation(other).arcsec)


def mjd_to_iso(value_text: str) -> str:
    if not value_text:
        return ""
    try:
        return Time(float(value_text), format="mjd").isot
    except Exception:
        return ""


def query_chandra_observations(heasarc: Heasarc, coord: SkyCoord, radius_arcmin: float) -> list[dict[str, str]]:
    table = heasarc.query_region(coord, catalog="chanmaster", radius=radius_arcmin * u.arcmin)
    rows = []
    if table is None:
        return rows
    for row in table:
        sep = angular_sep_arcsec(row, coord)
        time_mjd = value(row, "time")
        rows.append(
            {
                "target_name": "UHZ1",
                "target_ra": f"{UHZ1_RA_DEG:.8f}",
                "target_dec": f"{UHZ1_DEC_DEG:.8f}",
                "catalog": "chanmaster",
                "obsid": value(row, "obsid"),
                "status": value(row, "status"),
                "name": value(row, "name"),
                "ra": value(row, "ra"),
                "dec": value(row, "dec"),
                "separation_arcsec": f"{sep:.3f}" if sep is not None else "",
                "time_mjd": time_mjd,
                "time_iso": mjd_to_iso(time_mjd),
                "detector": value(row, "detector"),
                "grating": value(row, "grating"),
                "exposure_seconds": value(row, "exposure"),
                "type": value(row, "type"),
                "pi": value(row, "pi"),
                "public_date_mjd": value(row, "public_date"),
                "public_date_iso": mjd_to_iso(value(row, "public_date")),
            }
        )
    rows.sort(key=lambda item: (float(item["separation_arcsec"] or "999999"), item["time_mjd"]))
    return rows


def query_source_catalogs(heasarc: Heasarc, coord: SkyCoord, radius_arcsec: float) -> list[dict[str, str]]:
    rows = []
    for catalog in SOURCE_CATALOGS:
        try:
            table = heasarc.query_region(coord, catalog=catalog, radius=radius_arcsec * u.arcsec)
        except Exception as exc:
            rows.append(
                {
                    "target_name": "UHZ1",
                    "catalog": catalog,
                    "match_status": "query_error",
                    "source_name": "",
                    "ra": "",
                    "dec": "",
                    "separation_arcsec": "",
                    "flux": "",
                    "significance": "",
                    "note": f"{exc.__class__.__name__}: {exc}",
                }
            )
            continue
        if table is None or len(table) == 0:
            rows.append(
                {
                    "target_name": "UHZ1",
                    "catalog": catalog,
                    "match_status": "no_match",
                    "source_name": "",
                    "ra": "",
                    "dec": "",
                    "separation_arcsec": "",
                    "flux": "",
                    "significance": "",
                    "note": "",
                }
            )
            continue
        for row in table:
            sep = angular_sep_arcsec(row, coord)
            rows.append(
                {
                    "target_name": "UHZ1",
                    "catalog": catalog,
                    "match_status": "match",
                    "source_name": first_value(row, ("name", "source_name", "src_name", "alt_name", "srcid")),
                    "ra": first_value(row, ("ra", "RA")),
                    "dec": first_value(row, ("dec", "DEC")),
                    "separation_arcsec": f"{sep:.3f}" if sep is not None else "",
                    "flux": first_value(row, ("flux", "b_flux_ap", "ep_flux", "lx")),
                    "significance": first_value(row, ("significance", "max_significance")),
                    "note": "",
                }
            )
    rows.sort(key=lambda item: (item["match_status"] != "match", float(item["separation_arcsec"] or "999999"), item["catalog"]))
    return rows


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["empty"]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--obs-out", type=Path, default=Path("data/index/uhz1_chandra_observations.csv"))
    parser.add_argument("--matches-out", type=Path, default=Path("data/index/uhz1_xray_catalog_matches.csv"))
    parser.add_argument("--obs-radius-arcmin", type=float, default=15.0)
    parser.add_argument("--match-radius-arcsec", type=float, default=60.0)
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    heasarc = Heasarc()
    obs_rows = query_chandra_observations(heasarc, coord, args.obs_radius_arcmin)
    match_rows = query_source_catalogs(heasarc, coord, args.match_radius_arcsec)
    write_csv(args.obs_out, obs_rows)
    write_csv(args.matches_out, match_rows)

    archived = [row for row in obs_rows if row["status"].lower() == "archived"]
    total_exp = sum(float(row["exposure_seconds"] or "0") for row in archived)
    print(f"wrote {len(obs_rows)} Chandra observation rows to {args.obs_out}")
    print(f"archived observations: {len(archived)}; total listed exposure {total_exp / 1000:.1f} ks")
    print(f"wrote {len(match_rows)} source-catalog rows to {args.matches_out}")
    for row in obs_rows[:12]:
        print(
            f"obsid={row['obsid']} sep={row['separation_arcsec']} arcsec "
            f"exp={row['exposure_seconds']}s pi={row['pi']} time={row['time_iso']}"
        )
    print("nearest source-catalog rows:")
    for row in [item for item in match_rows if item["match_status"] == "match"][:12]:
        print(
            f"{row['catalog']} sep={row['separation_arcsec']} arcsec "
            f"name={row['source_name']} flux={row['flux']} sig={row['significance']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
