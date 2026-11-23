#!/usr/bin/env python3
"""Join JADES spectral scan rows to the GOODS-N prism line-flux catalog."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

import numpy as np
from astropy.io import fits


ID_RE = re.compile(r"^(?P<tier>.+)-(?P<source>\d+)$")
LINE_NAMES = (
    "C4_1549",
    "Blnd_He2_O3_1650",
    "C3_1907",
    "Mg2_2796",
    "O2_3727",
    "Ne3_3869",
    "HB_4861",
    "O3_4959",
    "O3_5007",
    "HA_6563",
    "S3_9069",
    "S3_9532",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def source_key(target_name: str) -> tuple[str, int] | None:
    match = ID_RE.match(target_name)
    if not match:
        return None
    return match.group("tier"), int(match.group("source"))


def as_float(value) -> float:
    try:
        out = float(value)
        return out if np.isfinite(out) else float("nan")
    except Exception:
        return float("nan")


def load_catalog(path: Path) -> dict[tuple[str, int], dict[str, object]]:
    with fits.open(path, memmap=True) as hdul:
        data = hdul[1].data
        out = {}
        for row in data:
            tier = str(row["TIER"]).strip()
            source_id = int(row["NIRSpec_ID"])
            out[(tier, source_id)] = {name: row[name] for name in data.names}
    return out


def line_snr(cat_row: dict[str, object], name: str) -> float:
    flux = as_float(cat_row.get(f"{name}_flux"))
    err = as_float(cat_row.get(f"{name}_err"))
    if not np.isfinite(flux) or not np.isfinite(err) or err <= 0:
        return float("nan")
    return flux / err


def best_line(cat_row: dict[str, object]) -> tuple[str, float]:
    pairs = [(name, line_snr(cat_row, name)) for name in LINE_NAMES]
    finite = [(name, snr) for name, snr in pairs if np.isfinite(snr)]
    if not finite:
        return "", float("nan")
    return max(finite, key=lambda pair: pair[1])


def candidate_label(z: float, best_line_name: str, best_line_snr: float, high_ion_snr: float) -> str:
    if np.isfinite(z) and z >= 7 and high_ion_snr >= 3:
        return "high-z-high-ionization-followup"
    if np.isfinite(z) and z >= 7 and best_line_snr >= 5:
        return "high-z-strong-line-followup"
    if high_ion_snr >= 5:
        return "high-ionization-control"
    if best_line_snr >= 8:
        return "strong-line-control-with-redshift"
    if np.isfinite(z) and z >= 5:
        return "high-z-baseline"
    return "catalog-matched-control"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", type=Path, default=Path("data/index/jades_spectra_pilot_unique_targets.csv"))
    parser.add_argument(
        "--catalog",
        type=Path,
        default=Path("data/raw/jades-catalogs/hlsp_jades_jwst_nirspec_goods-n_prism-line-fluxes_v1.1_catalog.fits"),
    )
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_spectra_catalog_context.csv"))
    args = parser.parse_args()

    scan_rows = read_csv(args.scan)
    catalog = load_catalog(args.catalog)
    out_rows = []
    for row in scan_rows:
        key = source_key(row["target_name"])
        cat = catalog.get(key) if key is not None else None
        if cat is None:
            out_rows.append({**row, "catalog_match": "no"})
            continue

        z_spec = as_float(cat.get("z_Spec"))
        z_prism = as_float(cat.get("z_PRISM"))
        z_best = z_spec if np.isfinite(z_spec) and z_spec > 0 else z_prism
        best_name, best_snr = best_line(cat)
        high_ion_snr = np.nanmax(
            [
                line_snr(cat, "C4_1549"),
                line_snr(cat, "Blnd_He2_O3_1650"),
                line_snr(cat, "C3_1907"),
                line_snr(cat, "Ne3_3869"),
            ]
        )
        o3_snr = line_snr(cat, "O3_5007")
        hb_snr = line_snr(cat, "HB_4861")
        ha_snr = line_snr(cat, "HA_6563")
        out_rows.append(
            {
                **row,
                "catalog_match": "yes",
                "jades_tier": str(cat.get("TIER", "")).strip(),
                "jades_nirspec_id": str(int(cat["NIRSpec_ID"])),
                "jades_nircam_id": str(int(cat["NIRCam_ID"])),
                "z_spec": f"{z_spec:.6g}" if np.isfinite(z_spec) else "",
                "z_prism": f"{z_prism:.6g}" if np.isfinite(z_prism) else "",
                "z_best": f"{z_best:.6g}" if np.isfinite(z_best) else "",
                "z_spec_flag": str(cat.get("z_Spec_flag", "")).strip(),
                "prism_flux_flag": str(cat.get("PRISM_flux_flag", "")).strip(),
                "ra_targ": f"{as_float(cat.get('RA_TARG')):.8f}",
                "dec_targ": f"{as_float(cat.get('Dec_TARG')):.8f}",
                "t_exp_prism_s": f"{as_float(cat.get('tExp_Prism')):.4g}",
                "catalog_best_line": best_name,
                "catalog_best_line_snr": f"{best_snr:.6g}" if np.isfinite(best_snr) else "",
                "high_ionization_line_snr_max": f"{high_ion_snr:.6g}" if np.isfinite(high_ion_snr) else "",
                "o3_5007_snr": f"{o3_snr:.6g}" if np.isfinite(o3_snr) else "",
                "hb_4861_snr": f"{hb_snr:.6g}" if np.isfinite(hb_snr) else "",
                "ha_6563_snr": f"{ha_snr:.6g}" if np.isfinite(ha_snr) else "",
                "catalog_context_label": candidate_label(z_best, best_name, best_snr, high_ion_snr),
            }
        )

    fieldnames = sorted({key for row in out_rows for key in row.keys()})
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    matched = [row for row in out_rows if row.get("catalog_match") == "yes"]
    matched.sort(
        key=lambda row: (
            float(row.get("z_best") or -1),
            float(row.get("high_ionization_line_snr_max") or -999),
            float(row.get("catalog_best_line_snr") or -999),
        ),
        reverse=True,
    )
    print(f"wrote {len(out_rows)} rows to {args.out}")
    print(f"catalog matches: {len(matched)}/{len(out_rows)}")
    print("top matched rows:")
    for row in matched[:20]:
        print(
            f"{row['target_name']:>28} z={row.get('z_best',''):>7} "
            f"line={row.get('catalog_best_line',''):>18} snr={row.get('catalog_best_line_snr',''):>7} "
            f"hiion={row.get('high_ionization_line_snr_max',''):>7} {row.get('catalog_context_label','')}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
