#!/usr/bin/env python3
"""Rank JADES GOODS-N photometric high-redshift targets for future spectra pulls."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


FILTERS = ("F090W", "F115W", "F150W", "F200W", "F277W", "F356W", "F410M", "F444W")
np.seterr(divide="ignore", invalid="ignore")


def read_spectrum_context(path: Path) -> dict[int, dict[str, str]]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    out = {}
    for row in rows:
        try:
            source_id = int(float(row.get("jades_nircam_id", "")))
        except Exception:
            continue
        if source_id > 0:
            out[source_id] = row
    return out


def as_float_array(values) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    arr[~np.isfinite(arr)] = np.nan
    return arr


def safe_ratio(num: np.ndarray, den: np.ndarray) -> np.ndarray:
    out = np.full(num.shape, np.nan, dtype=float)
    ok = np.isfinite(num) & np.isfinite(den) & (den > 0)
    out[ok] = num[ok] / den[ok]
    return out


def scalar(value: float, digits: int = 6) -> str:
    return f"{value:.{digits}g}" if np.isfinite(value) else ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--photometry",
        type=Path,
        default=Path("data/raw/jades-catalogs/hlsp_jades_jwst_nircam_goods-n_photometry_v1.0_catalog.fits"),
    )
    parser.add_argument(
        "--spectra-context",
        type=Path,
        default=Path("data/index/jades_spectra_photometry_context.csv"),
    )
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_photometric_frontier_candidates.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/jades_photometric_frontier"))
    parser.add_argument("--top", type=int, default=500)
    parser.add_argument("--z-min", type=float, default=7.0)
    parser.add_argument("--z-max", type=float, default=15.0)
    parser.add_argument("--max-photoz-width-norm", type=float, default=2.5)
    args = parser.parse_args()

    spectra = read_spectrum_context(args.spectra_context)

    with fits.open(args.photometry, memmap=True) as hdul:
        circ = hdul["CIRC"].data
        kron = hdul["KRON"].data
        size = hdul["SIZE"].data
        photoz = hdul["PHOTOZ"].data
        flags = hdul["FLAG"].data

        ids = np.asarray(photoz["ID"], dtype=int)
        ra = as_float_array(circ["RA"])
        dec = as_float_array(circ["DEC"])
        z = as_float_array(photoz["EAZY_z_a"])
        z_l68 = as_float_array(photoz["EAZY_l68"])
        z_u68 = as_float_array(photoz["EAZY_u68"])
        chi = as_float_array(photoz["EAZY_chisq_min"])
        nfilt = as_float_array(photoz["EAZY_nfilt"])
        fwhm = as_float_array(size["FWHM"])
        gini = as_float_array(size["GINI"])

        flux = {filt: as_float_array(circ[f"{filt}_CIRC3"]) for filt in FILTERS}
        err = {filt: as_float_array(kron[f"{filt}_KRON_e"]) for filt in FILTERS if f"{filt}_KRON_e" in kron.names}
        flag_sum = np.zeros(len(ids), dtype=float)
        for filt in FILTERS:
            name = f"{filt}_FLAG"
            if name in flags.names:
                flag_sum += as_float_array(flags[name])

    blue = np.nanmedian([flux["F090W"], flux["F115W"], flux["F150W"]], axis=0)
    red = np.nanmedian([flux["F356W"], flux["F410M"], flux["F444W"]], axis=0)
    red_blue = safe_ratio(red, blue)
    f277_f115 = safe_ratio(flux["F277W"], flux["F115W"])
    f444_f277 = safe_ratio(flux["F444W"], flux["F277W"])
    f444_snr = safe_ratio(flux["F444W"], err.get("F444W", np.full(len(ids), np.nan)))
    compact = safe_ratio(np.ones(len(ids)), fwhm)
    z_width = (z_u68 - z_l68) / (1 + z)

    high_z = np.clip((z - 6.5) / 4.0, 0, 2.5)
    dropout = np.clip(np.log10(red_blue), -1, 2) + np.clip(np.log10(f277_f115), -1, 2)
    red_slope = np.clip(np.log10(f444_f277), -1, 1)
    morphology = np.clip(compact / 4, 0, 2) + np.clip(gini, 0, 1)
    confidence = np.clip(nfilt / 12, 0, 1.5) - np.clip(z_width, 0, 3) - np.clip(chi / 200, 0, 2)
    clean = np.where(flag_sum <= 0, 0.5, -0.5)
    spectral_bonus = np.array([1.2 if source_id in spectra else 0.0 for source_id in ids])
    score = 3 * high_z + dropout + red_slope + morphology + confidence + clean + spectral_bonus

    ok = (
        np.isfinite(z)
        & (z >= args.z_min)
        & (z <= args.z_max)
        & (~np.isfinite(z_width) | (z_width <= args.max_photoz_width_norm))
        & np.isfinite(score)
        & np.isfinite(red)
        & (red > 0)
        & np.isfinite(nfilt)
        & (nfilt >= 6)
    )
    order = np.argsort(score[ok])[::-1]
    idxs = np.where(ok)[0][order][: args.top]

    rows = []
    for idx in idxs:
        source_id = int(ids[idx])
        spec = spectra.get(source_id, {})
        if source_id in spectra:
            label = "spectroscopic-frontier-anchor"
        elif z[idx] >= 10 and red_blue[idx] >= 5:
            label = "photometric-z10-red-dropout-target"
        elif z[idx] >= 8:
            label = "photometric-z8-plus-target"
        else:
            label = "photometric-z7-plus-target"
        rows.append(
            {
                "rank_score": scalar(score[idx]),
                "jades_nircam_id": str(source_id),
                "ra": scalar(ra[idx], 9),
                "dec": scalar(dec[idx], 9),
                "photoz_eazy": scalar(z[idx]),
                "photoz_l68": scalar(z_l68[idx]),
                "photoz_u68": scalar(z_u68[idx]),
                "photoz_width_norm": scalar(z_width[idx]),
                "photoz_chisq": scalar(chi[idx]),
                "photoz_nfilt": scalar(nfilt[idx]),
                "red_blue_stack_ratio": scalar(red_blue[idx]),
                "f277_f115_ratio": scalar(f277_f115[idx]),
                "f444_f277_ratio": scalar(f444_f277[idx]),
                "f444_snr_proxy": scalar(f444_snr[idx]),
                "fwhm_arcsec": scalar(fwhm[idx]),
                "gini": scalar(gini[idx]),
                "flag_sum": scalar(flag_sum[idx]),
                "has_downloaded_spectrum": "yes" if source_id in spectra else "no",
                "spectral_target_name": spec.get("target_name", ""),
                "spectral_z_best": spec.get("z_best", ""),
                "spectral_hiion_snr": spec.get("high_ionization_line_snr_max", ""),
                "candidate_label": label,
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    args.outdir.mkdir(parents=True, exist_ok=True)
    top = rows[: min(200, len(rows))]
    x = np.array([float(row["photoz_eazy"]) for row in top])
    y = np.array([float(row["red_blue_stack_ratio"]) for row in top])
    c = np.array([float(row["rank_score"]) for row in top])
    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    sc = ax.scatter(x, y, c=c, s=28, cmap="magma")
    ax.set_yscale("log")
    ax.set_xlabel("EAZY photometric redshift")
    ax.set_ylabel("red/blue NIRCam flux ratio")
    ax.set_title("Top JADES photometric frontier targets")
    fig.colorbar(sc, ax=ax, label="ranking score")
    fig.savefig(args.outdir / "jades_photoz_redblue_rank.png", dpi=150)
    plt.close(fig)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(
        f"photometric {args.z_min:g}<=z<={args.z_max:g} candidates passing filters: "
        f"{int(ok.sum())}"
    )
    print("top rows:")
    for row in rows[:20]:
        print(
            f"{row['jades_nircam_id']:>8} zphot={row['photoz_eazy']:>6} "
            f"red/blue={row['red_blue_stack_ratio']:>8} score={row['rank_score']:>7} "
            f"spectrum={row['has_downloaded_spectrum']} {row['candidate_label']}"
        )
    print(f"wrote plots to {args.outdir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
