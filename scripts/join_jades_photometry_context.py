#!/usr/bin/env python3
"""Attach JADES GOODS-N photometry/photo-z context to the spectra catalog join."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


FILTERS = ("F090W", "F115W", "F150W", "F200W", "F277W", "F356W", "F410M", "F444W")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value) -> float:
    try:
        out = float(value)
        return out if np.isfinite(out) else float("nan")
    except Exception:
        return float("nan")


def as_int(value) -> int | None:
    try:
        out = int(float(value))
        return out if out > 0 else None
    except Exception:
        return None


def flux_ratio(num: float, den: float) -> float:
    if np.isfinite(num) and np.isfinite(den) and den > 0:
        return num / den
    return float("nan")


def color_mag(blue: float, red: float) -> float:
    ratio = flux_ratio(red, blue)
    if np.isfinite(ratio) and ratio > 0:
        return -2.5 * np.log10(1 / ratio)
    return float("nan")


def fmt(value: float, digits: int = 6) -> str:
    return f"{value:.{digits}g}" if np.isfinite(value) else ""


def load_photometry(path: Path) -> dict[int, dict[str, float]]:
    with fits.open(path, memmap=True) as hdul:
        circ = hdul["CIRC"].data
        kron = hdul["KRON"].data
        size = hdul["SIZE"].data
        photoz = hdul["PHOTOZ"].data

        circ_by_id = {int(row["ID"]): row for row in circ}
        kron_by_id = {int(row["ID"]): row for row in kron}
        size_by_id = {int(row["ID"]): row for row in size}
        photoz_by_id = {int(row["ID"]): row for row in photoz}

        ids = set(circ_by_id) | set(kron_by_id) | set(size_by_id) | set(photoz_by_id)
        out: dict[int, dict[str, float]] = {}
        for source_id in ids:
            c = circ_by_id.get(source_id)
            k = kron_by_id.get(source_id)
            s = size_by_id.get(source_id)
            z = photoz_by_id.get(source_id)
            row: dict[str, float] = {}
            if c is not None:
                row["phot_ra"] = as_float(c["RA"])
                row["phot_dec"] = as_float(c["DEC"])
                for filt in FILTERS:
                    row[f"{filt.lower()}_circ3"] = as_float(c[f"{filt}_CIRC3"])
            if k is not None:
                for filt in FILTERS:
                    row[f"{filt.lower()}_kron"] = as_float(k[f"{filt}_KRON"])
                    row[f"{filt.lower()}_kron_err"] = as_float(k[f"{filt}_KRON_e"])
            if s is not None:
                row["fwhm_arcsec"] = as_float(s["FWHM"])
                row["gini"] = as_float(s["GINI"])
                row["r_kron_arcsec"] = as_float(s["R_KRON"])
                for filt in ("F277W", "F356W", "F410M", "F444W"):
                    row[f"{filt.lower()}_rhalf_arcsec"] = as_float(s[f"{filt}_RHALF"])
            if z is not None:
                row["photoz_eazy"] = as_float(z["EAZY_z_a"])
                row["photoz_chisq"] = as_float(z["EAZY_chisq_min"])
                row["photoz_l68"] = as_float(z["EAZY_l68"])
                row["photoz_u68"] = as_float(z["EAZY_u68"])
                row["photoz_nfilt"] = as_float(z["EAZY_nfilt"])
            out[source_id] = row
    return out


def add_features(row: dict[str, str], phot: dict[str, float] | None) -> dict[str, str]:
    out = dict(row)
    if phot is None:
        out["photometry_match"] = "no"
        return out

    z_best = as_float(row.get("z_best"))
    photoz = phot.get("photoz_eazy", float("nan"))
    z_delta_norm = abs(photoz - z_best) / (1 + z_best) if np.isfinite(z_best) and np.isfinite(photoz) else float("nan")

    f090 = phot.get("f090w_circ3", float("nan"))
    f115 = phot.get("f115w_circ3", float("nan"))
    f150 = phot.get("f150w_circ3", float("nan"))
    f200 = phot.get("f200w_circ3", float("nan"))
    f277 = phot.get("f277w_circ3", float("nan"))
    f356 = phot.get("f356w_circ3", float("nan"))
    f410 = phot.get("f410m_circ3", float("nan"))
    f444 = phot.get("f444w_circ3", float("nan"))

    blue_stack = np.nanmedian([f090, f115, f150])
    red_stack = np.nanmedian([f277, f356, f410, f444])
    dropout_ratio = flux_ratio(red_stack, blue_stack)
    red_slope_ratio = flux_ratio(f444, f277)
    compactness = 1 / phot.get("fwhm_arcsec", float("nan")) if phot.get("fwhm_arcsec", 0) > 0 else float("nan")
    morphology_score = compactness + phot.get("gini", float("nan"))

    if np.isfinite(z_best) and z_best >= 7 and np.isfinite(z_delta_norm) and z_delta_norm <= 0.2:
        label = "spec-photoz-supported-frontier"
    elif np.isfinite(z_best) and z_best >= 7:
        label = "spec-frontier-photoz-tension"
    elif np.isfinite(dropout_ratio) and dropout_ratio >= 3:
        label = "red-dropout-control"
    else:
        label = "photometric-control"

    additions = {
        "photometry_match": "yes",
        "photoz_eazy": fmt(photoz),
        "photoz_l68": fmt(phot.get("photoz_l68", float("nan"))),
        "photoz_u68": fmt(phot.get("photoz_u68", float("nan"))),
        "photoz_chisq": fmt(phot.get("photoz_chisq", float("nan"))),
        "photoz_nfilt": fmt(phot.get("photoz_nfilt", float("nan"))),
        "spec_photoz_delta_norm": fmt(z_delta_norm),
        "phot_ra": fmt(phot.get("phot_ra", float("nan")), 9),
        "phot_dec": fmt(phot.get("phot_dec", float("nan")), 9),
        "f090w_circ3": fmt(f090),
        "f115w_circ3": fmt(f115),
        "f150w_circ3": fmt(f150),
        "f200w_circ3": fmt(f200),
        "f277w_circ3": fmt(f277),
        "f356w_circ3": fmt(f356),
        "f410m_circ3": fmt(f410),
        "f444w_circ3": fmt(f444),
        "blue_stack_circ3": fmt(blue_stack),
        "red_stack_circ3": fmt(red_stack),
        "red_blue_stack_ratio": fmt(dropout_ratio),
        "f277_f115_ratio": fmt(flux_ratio(f277, f115)),
        "f444_f277_ratio": fmt(red_slope_ratio),
        "f115_f200_color_mag": fmt(color_mag(f115, f200)),
        "f277_f444_color_mag": fmt(color_mag(f277, f444)),
        "fwhm_arcsec": fmt(phot.get("fwhm_arcsec", float("nan"))),
        "gini": fmt(phot.get("gini", float("nan"))),
        "r_kron_arcsec": fmt(phot.get("r_kron_arcsec", float("nan"))),
        "morphology_score": fmt(morphology_score),
        "photometry_context_label": label,
    }
    out.update(additions)
    return out


def make_plots(rows: list[dict[str, str]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    matched = [row for row in rows if row.get("photometry_match") == "yes"]
    z_spec = np.array([as_float(row.get("z_best")) for row in matched])
    z_phot = np.array([as_float(row.get("photoz_eazy")) for row in matched])
    hiion = np.array([as_float(row.get("high_ionization_line_snr_max")) for row in matched])
    color = np.array([as_float(row.get("red_blue_stack_ratio")) for row in matched])
    maxsnr = np.array([as_float(row.get("best_max_positive_snr")) for row in matched])

    valid = np.isfinite(z_spec) & np.isfinite(z_phot)
    fig, ax = plt.subplots(figsize=(6, 5), constrained_layout=True)
    sc = ax.scatter(z_spec[valid], z_phot[valid], c=np.nan_to_num(hiion[valid], nan=0), s=28, cmap="viridis")
    lim = [0, max(np.nanmax(z_spec[valid]), np.nanmax(z_phot[valid])) + 0.5] if valid.any() else [0, 12]
    ax.plot(lim, lim, color="0.35", lw=1, ls="--")
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    ax.set_xlabel("catalog spectroscopic redshift")
    ax.set_ylabel("EAZY photometric redshift")
    ax.set_title("JADES spectra with photometric redshift context")
    fig.colorbar(sc, ax=ax, label="max high-ionization line SNR")
    fig.savefig(outdir / "jades_specz_vs_photoz.png", dpi=150)
    plt.close(fig)

    valid = np.isfinite(color) & np.isfinite(maxsnr) & np.isfinite(z_spec)
    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    sc = ax.scatter(color[valid], maxsnr[valid], c=z_spec[valid], s=30, cmap="plasma")
    ax.set_xscale("log")
    ax.set_xlabel("red/blue NIRCam flux ratio")
    ax.set_ylabel("blind spectral residual max SNR")
    ax.set_title("JADES color against spectral-line strength")
    fig.colorbar(sc, ax=ax, label="spectroscopic redshift")
    fig.savefig(outdir / "jades_color_vs_line_strength.png", dpi=150)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--context", type=Path, default=Path("data/index/jades_spectra_catalog_context.csv"))
    parser.add_argument(
        "--photometry",
        type=Path,
        default=Path("data/raw/jades-catalogs/hlsp_jades_jwst_nircam_goods-n_photometry_v1.0_catalog.fits"),
    )
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_spectra_photometry_context.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/jades_photometry_context"))
    args = parser.parse_args()

    rows = read_csv(args.context)
    photometry = load_photometry(args.photometry)
    out_rows = []
    for row in rows:
        source_id = as_int(row.get("jades_nircam_id"))
        out_rows.append(add_features(row, photometry.get(source_id) if source_id is not None else None))

    fieldnames = sorted({key for row in out_rows for key in row})
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    make_plots(out_rows, args.outdir)
    matched = [row for row in out_rows if row.get("photometry_match") == "yes"]
    frontier = [row for row in matched if as_float(row.get("z_best")) >= 7]
    frontier.sort(
        key=lambda row: (
            row.get("photometry_context_label") == "spec-photoz-supported-frontier",
            as_float(row.get("z_best")),
            as_float(row.get("high_ionization_line_snr_max")),
        ),
        reverse=True,
    )

    print(f"wrote {len(out_rows)} rows to {args.out}")
    print(f"photometry matches: {len(matched)}/{len(out_rows)}")
    print(f"frontier z>=7 rows with photometry: {len(frontier)}")
    for row in frontier[:20]:
        print(
            f"{row['target_name']:>28} z={as_float(row.get('z_best')):5.2f} "
            f"photoz={row.get('photoz_eazy',''):>6} dz/(1+z)={row.get('spec_photoz_delta_norm',''):>7} "
            f"red/blue={row.get('red_blue_stack_ratio',''):>7} "
            f"hiion={row.get('high_ionization_line_snr_max',''):>7} {row.get('photometry_context_label','')}"
        )
    print(f"wrote plots to {args.outdir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
