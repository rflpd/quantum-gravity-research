#!/usr/bin/env python3
"""Cross-match JADES catalog-context targets against HEASARC X-ray catalogs."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from astropy.coordinates import SkyCoord
import astropy.units as u
from astroquery.heasarc import Heasarc


CATALOGS = ("csc", "cxogsgsrc", "xmmssc", "xray")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def value(row, names: tuple[str, ...]) -> str:
    for name in names:
        if name in row.colnames:
            item = row[name]
            if getattr(item, "mask", False):
                continue
            text = str(item)
            if text:
                return text
    return ""


def sep_arcsec(row, coord: SkyCoord) -> str:
    try:
        other = SkyCoord(float(value(row, ("ra", "RA"))) * u.deg, float(value(row, ("dec", "DEC"))) * u.deg)
        return f"{coord.separation(other).arcsec:.3f}"
    except Exception:
        return ""


def interesting(row: dict[str, str]) -> bool:
    label = row.get("catalog_context_label", "") or row.get("candidate_label", "")
    z = as_float(
        row.get("z_best")
        or row.get("spectral_z_best")
        or row.get("jades_z_best")
        or row.get("photoz_eazy")
        or -1
    )
    high_ion = as_float(
        row.get("high_ionization_line_snr_max")
        or row.get("spectral_hiion_snr")
        or row.get("jades_high_ionization_snr_max")
        or -999
    )
    return (
        z >= 7
        or label in {"high-z-high-ionization-followup", "high-ionization-control"}
        or "frontier" in label
        or high_ion >= 8
    )


def base(target: dict[str, str], catalog: str, status: str, note: str = "") -> dict[str, str]:
    return {
        "target_name": target.get("target_name") or target.get("spectral_target_name") or target.get("jades_nircam_id", ""),
        "z_best": target.get("z_best") or target.get("spectral_z_best") or target.get("jades_z_best") or target.get("photoz_eazy", ""),
        "catalog_context_label": target.get("catalog_context_label") or target.get("candidate_label", ""),
        "ra": target.get("ra_targ") or target.get("ra", ""),
        "dec": target.get("dec_targ") or target.get("dec", ""),
        "catalog": catalog,
        "match_status": status,
        "match_name": "",
        "match_ra": "",
        "match_dec": "",
        "separation_arcsec": "",
        "flux": "",
        "significance": "",
        "note": note,
    }


def as_float(text: str | float | int | None, default: float = -999.0) -> float:
    try:
        return float(text)
    except Exception:
        return default


def target_coord(target: dict[str, str]) -> SkyCoord:
    return SkyCoord(float(target.get("ra_targ") or target["ra"]) * u.deg, float(target.get("dec_targ") or target["dec"]) * u.deg)


def target_sort_key(row: dict[str, str]) -> tuple[float, float, float]:
    z = as_float(row.get("z_best") or row.get("spectral_z_best") or row.get("jades_z_best") or row.get("photoz_eazy"), -1)
    high_ion = as_float(
        row.get("high_ionization_line_snr_max")
        or row.get("spectral_hiion_snr")
        or row.get("jades_high_ionization_snr_max"),
        -999,
    )
    best_line = as_float(row.get("catalog_best_line_snr") or row.get("jades_best_line_snr"), -999)
    return z, high_ion, best_line


def sort_output(rows: list[dict[str, str]]) -> None:
    rows.sort(
        key=lambda row: (
            row.get("target_name", ""),
            row.get("catalog", ""),
            row.get("match_status", ""),
            as_float(row.get("separation_arcsec"), 999999.0),
            row.get("match_name", ""),
        )
    )


def query_one(target: dict[str, str], catalog: str, radius_arcsec: float) -> list[dict[str, str]]:
    coord = target_coord(target)
    heasarc = Heasarc()
    try:
        table = heasarc.query_region(coord, catalog=catalog, radius=radius_arcsec * u.arcsec)
    except Exception as exc:
        return [base(target, catalog, "query_error", f"{exc.__class__.__name__}: {exc}")]
    if table is None or len(table) == 0:
        return [base(target, catalog, "no_match")]
    rows = []
    for match in table:
        row = base(target, catalog, "match")
        row.update(
            {
                "match_name": value(match, ("name", "source_name", "src_name", "alt_name", "srcid", "iauname")),
                "match_ra": value(match, ("ra", "RA")),
                "match_dec": value(match, ("dec", "DEC")),
                "separation_arcsec": sep_arcsec(match, coord),
                "flux": value(match, ("flux", "b_flux_ap", "ep_flux", "lx")),
                "significance": value(match, ("significance", "max_significance", "likelihood")),
            }
        )
        rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--targets", type=Path, default=Path("data/index/jades_spectra_catalog_context.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_frontier_xray_crossmatch.csv"))
    parser.add_argument("--top", type=int, default=30)
    parser.add_argument("--radius-arcsec", type=float, default=10.0)
    parser.add_argument("--workers", type=int, default=1, help="Parallel HEASARC query workers. Use modest values for remote services.")
    args = parser.parse_args()

    targets = [row for row in read_csv(args.targets) if interesting(row)]
    targets.sort(key=target_sort_key, reverse=True)
    targets = targets[: args.top]
    out_rows = []
    try:
        jobs = [(target, catalog) for target in targets for catalog in CATALOGS]
        if args.workers > 1:
            with ThreadPoolExecutor(max_workers=args.workers) as executor:
                futures = {
                    executor.submit(query_one, target, catalog, args.radius_arcsec): (target, catalog)
                    for target, catalog in jobs
                }
                for done_count, future in enumerate(as_completed(futures), start=1):
                    out_rows.extend(future.result())
                    if done_count % 20 == 0 or done_count == len(futures):
                        sort_output(out_rows)
                        write_csv(args.out, out_rows)
                        print(f"checked {done_count}/{len(futures)} target-catalog pairs")
        else:
            for done_count, (target, catalog) in enumerate(jobs, start=1):
                out_rows.extend(query_one(target, catalog, args.radius_arcsec))
                if done_count % len(CATALOGS) == 0:
                    sort_output(out_rows)
                    write_csv(args.out, out_rows)
                    label = target.get("target_name") or target.get("spectral_target_name") or target.get("jades_nircam_id", "")
                    z = target.get("z_best") or target.get("spectral_z_best") or target.get("jades_z_best") or target.get("photoz_eazy", "")
                    context = target.get("catalog_context_label") or target.get("candidate_label", "")
                    print(f"checked {label} z={z} {context}")
    except KeyboardInterrupt:
        sort_output(out_rows)
        write_csv(args.out, out_rows)
        print(f"\ninterrupted; wrote partial rows to {args.out}")
        raise

    sort_output(out_rows)
    write_csv(args.out, out_rows)

    matches = [row for row in out_rows if row["match_status"] == "match"]
    print(f"wrote {len(out_rows)} rows to {args.out}; matches={len(matches)}")
    for row in matches[:30]:
        print(
            f"{row['target_name']} z={row['z_best']} {row['catalog']} "
            f"sep={row['separation_arcsec']} name={row['match_name']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
