#!/usr/bin/env python3
"""Blind-scan the downloaded WIDE NIRSpec spectra for useful controls/leads."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits
from scipy.signal import find_peaks, medfilt


def target_name_from(path: Path, header) -> str:
    target = str(header.get("TARGNAME", "") or "").strip()
    if target and target.lower() not in {"none", "null", "nan"}:
        return target
    stem = path.stem
    if stem.startswith("hlsp_jades_"):
        parts = stem.split("_")
        if len(parts) >= 5:
            return parts[4]
    if stem.startswith("hlsp_wide_"):
        parts = stem.split("_")
        if len(parts) >= 5:
            return parts[4]
    return stem


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    return float(1.4826 * mad) if mad > 0 else float(np.nanstd(finite))


def spectral_summary(path: Path, extraction: str) -> dict[str, str]:
    with fits.open(path, memmap=True) as hdul:
        h0 = hdul[0].header
        target_name = target_name_from(path, h0)
        if extraction not in hdul:
            return {
                "filename": path.name,
                "target_name": target_name,
                "ra": str(h0.get("RA", "")),
                "dec": str(h0.get("DEC", "")),
                "instrument": str(h0.get("INSTRUME", "")),
                "grating": str(h0.get("GRATING", "")),
                "filter": str(h0.get("FILTER", "")),
                "extraction": extraction,
                "valid_bins": "0",
                "wave_min_um": "",
                "wave_max_um": "",
                "median_flux": "",
                "red_blue_flux_ratio": "",
                "residual_robust_sigma": "",
                "max_positive_snr": "",
                "max_positive_snr_wave_um": "",
                "max_abs_snr": "",
                "max_abs_snr_wave_um": "",
                "n_peaks_snr_gt_4": "0",
                "top_peak_wave_um_snr": "",
                "read": "missing-extraction",
            }
        data = hdul[extraction].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err = np.asarray(data["FLUX_ERR"], dtype=float)

    valid = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
    if valid.sum() < 20:
        return {
            "filename": path.name,
            "target_name": target_name,
            "ra": str(h0.get("RA", "")),
            "dec": str(h0.get("DEC", "")),
            "instrument": str(h0.get("INSTRUME", "")),
            "grating": str(h0.get("GRATING", "")),
            "filter": str(h0.get("FILTER", "")),
            "extraction": extraction,
            "valid_bins": str(int(valid.sum())),
            "wave_min_um": "",
            "wave_max_um": "",
            "median_flux": "",
            "red_blue_flux_ratio": "",
            "residual_robust_sigma": "",
            "max_positive_snr": "",
            "max_positive_snr_wave_um": "",
            "max_abs_snr": "",
            "max_abs_snr_wave_um": "",
            "n_peaks_snr_gt_4": "0",
            "top_peak_wave_um_snr": "",
            "read": "too-few-valid-bins",
        }

    wave = wave[valid]
    flux = flux[valid]
    err = err[valid]
    order = np.argsort(wave)
    wave = wave[order]
    flux = flux[order]
    err = err[order]

    kernel = 41 if len(flux) >= 41 else max(5, len(flux) // 2 * 2 + 1)
    continuum = medfilt(flux, kernel_size=kernel)
    residual = flux - continuum
    sigma = robust_sigma(residual)
    snr = residual / err
    peak_indices, properties = find_peaks(snr, height=4.0, distance=4)
    heights = properties.get("peak_heights", np.array([]))
    order = np.argsort(heights)[::-1]
    peak_indices = peak_indices[order]
    heights = heights[order]
    top = []
    for idx, height in zip(peak_indices[:8], heights[:8]):
        top.append(f"{wave[idx]:.5f}:{height:.2f}")

    blue = np.nanmedian(flux[(wave >= 1.2) & (wave <= 2.0)])
    red = np.nanmedian(flux[(wave >= 3.8) & (wave <= 5.0)])
    red_blue_ratio = red / blue if np.isfinite(red) and np.isfinite(blue) and blue != 0 else np.nan
    max_abs_snr_idx = int(np.nanargmax(np.abs(snr)))
    max_pos_idx = int(np.nanargmax(snr))

    if len(peak_indices) >= 3 and np.nanmax(snr) >= 8:
        read = "multi-peak-strong-line-candidate"
    elif np.nanmax(snr) >= 8:
        read = "single-strong-line-candidate"
    elif np.isfinite(red_blue_ratio) and red_blue_ratio > 2.5:
        read = "red-continuum-control-or-dust-candidate"
    else:
        read = "comparison-spectrum"

    return {
        "filename": path.name,
        "target_name": target_name,
        "ra": f"{float(h0.get('RA', np.nan)):.8f}",
        "dec": f"{float(h0.get('DEC', np.nan)):.8f}",
        "instrument": str(h0.get("INSTRUME", "")),
        "grating": str(h0.get("GRATING", "")),
        "filter": str(h0.get("FILTER", "")),
        "extraction": extraction,
        "valid_bins": str(int(valid.sum())),
        "wave_min_um": f"{np.nanmin(wave):.6g}",
        "wave_max_um": f"{np.nanmax(wave):.6g}",
        "median_flux": f"{np.nanmedian(flux):.8g}",
        "red_blue_flux_ratio": f"{red_blue_ratio:.8g}" if np.isfinite(red_blue_ratio) else "",
        "residual_robust_sigma": f"{sigma:.8g}",
        "max_positive_snr": f"{np.nanmax(snr):.8g}",
        "max_positive_snr_wave_um": f"{wave[max_pos_idx]:.8g}",
        "max_abs_snr": f"{np.nanmax(np.abs(snr)):.8g}",
        "max_abs_snr_wave_um": f"{wave[max_abs_snr_idx]:.8g}",
        "n_peaks_snr_gt_4": str(int(len(peak_indices))),
        "top_peak_wave_um_snr": ";".join(top),
        "read": read,
    }


def plot_rows(rows: list[dict[str, str]], root: Path, outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    for row in rows:
        if row.get("read") in {"missing-extraction", "too-few-valid-bins"}:
            continue
        path = root / row["filename"]
        extraction = row["extraction"]
        with fits.open(path, memmap=True) as hdul:
            data = hdul[extraction].data
            wave = np.asarray(data["WAVELENGTH"], dtype=float)
            flux = np.asarray(data["FLUX"], dtype=float)
            err = np.asarray(data["FLUX_ERR"], dtype=float)
        valid = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
        if valid.sum() < 20:
            continue
        wave = wave[valid]
        flux = flux[valid]
        order = np.argsort(wave)
        wave = wave[order]
        flux = flux[order]
        kernel = 41 if len(flux) >= 41 else max(5, len(flux) // 2 * 2 + 1)
        continuum = medfilt(flux, kernel_size=kernel)
        fig, ax = plt.subplots(figsize=(8, 4), constrained_layout=True)
        ax.plot(wave, flux, lw=0.8, label="flux")
        ax.plot(wave, continuum, lw=1.1, label="median continuum")
        ax.set_xlabel("wavelength (um)")
        ax.set_ylabel("flux")
        ax.set_title(f"{row['target_name']} {row['read']}")
        ax.legend(fontsize=8)
        outfile = outdir / f"{Path(row['filename']).stem}_{extraction}.png"
        fig.savefig(outfile, dpi=140)
        plt.close(fig)


def plot_top(rows: list[dict[str, str]], root: Path, outdir: Path, top: int) -> None:
    plot_rows(rows[:top], root, outdir)


def plot_selected_targets(rows: list[dict[str, str]], root: Path, outdir: Path, targets: set[str]) -> None:
    if not targets:
        return
    selected = [
        row
        for row in rows
        if row["target_name"].lower() in targets
        or Path(row["filename"]).stem.lower() in targets
        or any(target in row["filename"].lower() for target in targets)
    ]
    plot_rows(selected, root, outdir)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv"))
    parser.add_argument("--root", type=Path, default=Path("data/raw/wide-spectra-pilot"))
    parser.add_argument("--out", type=Path, default=Path("data/index/wide_spectra_pilot_scan.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/wide_spectra_pilot_scan"))
    parser.add_argument("--extraction", default="EXTRACT5PIX1D")
    parser.add_argument("--plot-top", type=int, default=16)
    parser.add_argument("--workers", type=int, default=1, help="Parallel workers for FITS spectrum measurement.")
    parser.add_argument(
        "--plot-target",
        action="append",
        default=[],
        help="Target name, filename stem, or filename substring to always plot. Can be repeated.",
    )
    args = parser.parse_args()

    with args.manifest.open(newline="", encoding="utf-8") as handle:
        manifest_rows = list(csv.DictReader(handle))
    paths = [Path(row["local_path"]) for row in manifest_rows if row.get("downloaded") == "yes" and row.get("local_path")]
    paths = [path for path in paths if path.exists()]
    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            rows = list(executor.map(lambda path: spectral_summary(path, args.extraction), paths))
    else:
        rows = [spectral_summary(path, args.extraction) for path in paths]
    rows.sort(
        key=lambda row: (
            float(row.get("max_positive_snr") or 0),
            float(row.get("red_blue_flux_ratio") or 0),
        ),
        reverse=True,
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_top(rows, args.root, args.outdir, args.plot_top)
    plot_selected_targets(
        rows,
        args.root,
        args.outdir,
        {target.lower() for target in args.plot_target},
    )

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plots to {args.outdir}")
    for row in rows[:20]:
        print(
            f"{row['target_name']:>24} max_snr={float(row['max_positive_snr']):6.2f} "
            f"peaks={row['n_peaks_snr_gt_4']:>2} red/blue={row['red_blue_flux_ratio'] or '':>8} {row['read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
