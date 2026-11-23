#!/usr/bin/env python3
"""Attach JADES prism line-catalog context to image-sanity candidates."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits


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


def as_float(value) -> float:
    try:
        out = float(value)
        return out if np.isfinite(out) else float("nan")
    except Exception:
        return float("nan")


def line_snr(row: dict[str, object], line: str) -> float:
    flux = as_float(row.get(f"{line}_flux"))
    err = as_float(row.get(f"{line}_err"))
    if not np.isfinite(flux) or not np.isfinite(err) or err <= 0:
        return float("nan")
    return flux / err


def load_line_catalog(path: Path) -> dict[int, dict[str, object]]:
    with fits.open(path, memmap=True) as hdul:
        data = hdul[1].data
        return {int(row["NIRCam_ID"]): {name: row[name] for name in data.names} for row in data}


def best_line(row: dict[str, object]) -> tuple[str, float]:
    pairs = [(line, line_snr(row, line)) for line in LINE_NAMES]
    finite = [(line, snr) for line, snr in pairs if np.isfinite(snr)]
    if not finite:
        return "", float("nan")
    return max(finite, key=lambda item: item[1])


def label(row: dict[str, str]) -> str:
    has_spec = row.get("jades_spectroscopic_match") == "yes"
    z = as_float(row.get("jades_z_best"))
    hiion = as_float(row.get("jades_high_ionization_snr_max"))
    best = as_float(row.get("jades_best_line_snr"))
    image_status = row.get("image_sanity_status", "")
    if has_spec and z >= 7 and hiion >= 3 and image_status == "image-survives-basic-check":
        return "spectroscopic-image-high-ionization-followup"
    if has_spec and z >= 7 and best >= 5 and image_status == "image-survives-basic-check":
        return "spectroscopic-image-strong-line-followup"
    if has_spec and z >= 7 and image_status == "image-survives-basic-check":
        return "spectroscopic-image-frontier-followup"
    if has_spec and z >= 7:
        return "spectroscopic-frontier-image-caution"
    return "photometric-image-only"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", type=Path, default=Path("data/index/jades_image_sanity_checks.csv"))
    parser.add_argument(
        "--catalog",
        type=Path,
        default=Path("data/raw/jades-catalogs/hlsp_jades_jwst_nirspec_goods-n_prism-line-fluxes_v1.1_catalog.fits"),
    )
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_image_sanity_line_context.csv"))
    args = parser.parse_args()

    catalog = load_line_catalog(args.catalog)
    out_rows = []
    for row in read_csv(args.image):
        try:
            nircam_id = int(row["jades_nircam_id"])
        except Exception:
            out_rows.append({**row, "jades_spectroscopic_match": "no", "line_context_label": "photometric-image-only"})
            continue
        cat = catalog.get(nircam_id)
        if cat is None:
            out_rows.append({**row, "jades_spectroscopic_match": "no", "line_context_label": "photometric-image-only"})
            continue
        z_spec = as_float(cat.get("z_Spec"))
        z_prism = as_float(cat.get("z_PRISM"))
        z_best = z_spec if np.isfinite(z_spec) and z_spec > 0 else z_prism
        best_name, best_snr = best_line(cat)
        hiion = np.nanmax(
            [
                line_snr(cat, "C4_1549"),
                line_snr(cat, "Blnd_He2_O3_1650"),
                line_snr(cat, "C3_1907"),
                line_snr(cat, "Ne3_3869"),
            ]
        )
        updated = {
            **row,
            "jades_spectroscopic_match": "yes",
            "jades_tier": str(cat.get("TIER", "")).strip(),
            "jades_nirspec_id": str(int(cat["NIRSpec_ID"])),
            "jades_z_spec": f"{z_spec:.6g}" if np.isfinite(z_spec) else "",
            "jades_z_prism": f"{z_prism:.6g}" if np.isfinite(z_prism) else "",
            "jades_z_best": f"{z_best:.6g}" if np.isfinite(z_best) else "",
            "jades_z_spec_flag": str(cat.get("z_Spec_flag", "")).strip(),
            "jades_prism_flux_flag": str(cat.get("PRISM_flux_flag", "")).strip(),
            "jades_t_exp_prism_s": f"{as_float(cat.get('tExp_Prism')):.6g}",
            "jades_best_line": best_name,
            "jades_best_line_snr": f"{best_snr:.6g}" if np.isfinite(best_snr) else "",
            "jades_high_ionization_snr_max": f"{hiion:.6g}" if np.isfinite(hiion) else "",
        }
        updated["line_context_label"] = label(updated)
        out_rows.append(updated)

    fieldnames = sorted({key for row in out_rows for key in row})
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    hits = [row for row in out_rows if row.get("jades_spectroscopic_match") == "yes"]
    hits.sort(key=lambda row: as_float(row.get("jades_z_best")), reverse=True)
    print(f"wrote {len(out_rows)} rows to {args.out}")
    print(f"spectroscopic line-catalog matches: {len(hits)}")
    for row in hits[:20]:
        print(
            f"{row['jades_nircam_id']} z={row.get('jades_z_best','')} "
            f"flag={row.get('jades_z_spec_flag','')} best_line={row.get('jades_best_line','')} "
            f"snr={row.get('jades_best_line_snr','')} {row.get('line_context_label','')}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
