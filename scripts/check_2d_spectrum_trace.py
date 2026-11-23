#!/usr/bin/env python3
"""Check whether expected line positions appear on the 2D spectral trace."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


DEFAULT_LINES = {
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
}

DIAGNOSTIC_LINES = {
    "Ly_alpha": 0.121567,
    "CIV_1549": 0.1549,
    "HeII_1640": 0.1640,
    "CIII_1909": 0.1909,
    "MgII_2800": 0.2800,
    "NeV_3426": 0.3426,
    "OII_3727": 0.3727,
    "H_gamma": 0.4340,
    **DEFAULT_LINES,
    "H_alpha": 0.6563,
}


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 5:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    return float(1.4826 * mad) if mad > 0 else float(np.nanstd(finite))


def read_2d(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        sci = np.asarray(hdul["SCI"].data, dtype=float)
        err = np.asarray(hdul["ERR"].data, dtype=float)
        wave = np.asarray(hdul["WAVELENGTH"].data, dtype=float)
    return sci, err, wave


def collapse_trace(sci: np.ndarray, err: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    valid = np.isfinite(sci) & np.isfinite(err) & (err > 0)
    weights = np.where(valid, 1.0 / np.maximum(err, 1e-30) ** 2, 0.0)
    weighted = np.where(valid, sci * weights, 0.0)
    profile = weighted.sum(axis=1) / np.maximum(weights.sum(axis=1), 1e-30)
    profile_err = np.sqrt(1.0 / np.maximum(weights.sum(axis=1), 1e-30))
    row = int(np.nanargmax(np.abs(profile / np.maximum(profile_err, 1e-30))))
    return profile, profile_err, row


def line_window_stats(
    sci: np.ndarray,
    err: np.ndarray,
    wave: np.ndarray,
    lines: dict[str, float],
    z: float,
    source_row: int,
    half_window_um: float,
    spatial_half_width: int,
) -> list[dict[str, str]]:
    rows = []
    n_spatial = sci.shape[0]
    source_lo = max(0, source_row - spatial_half_width)
    source_hi = min(n_spatial, source_row + spatial_half_width + 1)
    background_mask = np.ones(n_spatial, dtype=bool)
    background_mask[source_lo:source_hi] = False
    for line, rest_um in lines.items():
        obs_um = rest_um * (1.0 + z)
        if obs_um < np.nanmin(wave) or obs_um > np.nanmax(wave):
            rows.append(
                {
                    "line": line,
                    "rest_um": f"{rest_um:.6f}",
                    "expected_observed_um": f"{obs_um:.6f}",
                    "source_row": str(source_row),
                    "source_pixel_count": "0",
                    "source_flux_sum": "",
                    "background_median_per_pixel": "",
                    "background_subtracted_flux": "",
                    "noise_estimate": "",
                    "line_snr_2d": "",
                    "read": "outside-2d-wavelength-coverage",
                }
            )
            continue
        mask = np.isfinite(wave) & (np.abs(wave - obs_um) <= half_window_um)
        src_values = sci[source_lo:source_hi][mask[source_lo:source_hi]]
        src_err = err[source_lo:source_hi][mask[source_lo:source_hi]]
        bkg_values = sci[background_mask][mask[background_mask]]
        src_flux = float(np.nansum(src_values))
        src_noise = float(np.sqrt(np.nansum(src_err[np.isfinite(src_err)] ** 2))) if src_err.size else float("nan")
        bkg_med = float(np.nanmedian(bkg_values)) if bkg_values.size else 0.0
        bkg_sigma = robust_sigma(bkg_values)
        source_pixels = int(np.isfinite(src_values).sum())
        bkg_scaled = bkg_med * source_pixels
        bgsub = src_flux - bkg_scaled
        noise = max(src_noise, bkg_sigma * np.sqrt(max(source_pixels, 1)) if np.isfinite(bkg_sigma) else 0.0)
        rows.append(
            {
                "line": line,
                "rest_um": f"{rest_um:.6f}",
                "expected_observed_um": f"{obs_um:.6f}",
                "source_row": str(source_row),
                "source_pixel_count": str(source_pixels),
                "source_flux_sum": f"{src_flux:.8g}",
                "background_median_per_pixel": f"{bkg_med:.8g}",
                "background_subtracted_flux": f"{bgsub:.8g}",
                "noise_estimate": f"{noise:.8g}",
                "line_snr_2d": f"{bgsub / noise:.6g}" if noise and np.isfinite(noise) else "",
                "read": "2d-line-trace-supported" if noise and np.isfinite(noise) and bgsub / noise >= 3 else "weak-2d-line-trace",
            }
        )
    return rows


def plot_2d(sci: np.ndarray, wave: np.ndarray, lines: dict[str, float], z: float, source_row: int, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    finite = sci[np.isfinite(sci)]
    vmin, vmax = np.nanpercentile(finite, [2, 99]) if finite.size else (0, 1)
    fig, ax = plt.subplots(figsize=(10, 4.8), constrained_layout=True)
    ax.imshow(sci, origin="lower", aspect="auto", vmin=vmin, vmax=vmax, cmap="magma")
    ax.axhline(source_row, color="#67e8f9", linewidth=1.0)
    for line, rest_um in lines.items():
        obs_um = rest_um * (1.0 + z)
        if obs_um < np.nanmin(wave) or obs_um > np.nanmax(wave):
            continue
        diff = np.nanmedian(np.abs(wave - obs_um), axis=0)
        if np.isfinite(diff).any():
            col = int(np.nanargmin(diff))
            ax.axvline(col, color="#fef08a", linewidth=0.8)
            ax.text(col, sci.shape[0] - 1, line, color="#fef08a", rotation=90, va="top", ha="right", fontsize=8)
    ax.set_xlabel("dispersion pixel")
    ax.set_ylabel("spatial pixel")
    ax.set_title("2D spectrum trace sanity check")
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--s2d", type=Path, required=True)
    parser.add_argument("--z", type=float, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--plot", type=Path, required=True)
    parser.add_argument("--half-window-um", type=float, default=0.055)
    parser.add_argument("--spatial-half-width", type=int, default=1)
    parser.add_argument("--line-set", choices=["hbeta-oiii", "diagnostic"], default="hbeta-oiii")
    parser.add_argument("--line", action="append", default=[], help="Custom NAME:REST_UM line. Can be repeated.")
    args = parser.parse_args()

    lines = DEFAULT_LINES if args.line_set == "hbeta-oiii" else DIAGNOSTIC_LINES
    if args.line:
        lines = {}
        for item in args.line:
            name, rest_um = item.split(":", 1)
            lines[name] = float(rest_um)

    sci, err, wave = read_2d(args.s2d)
    profile, profile_err, source_row = collapse_trace(sci, err)
    rows = line_window_stats(sci, err, wave, lines, args.z, source_row, args.half_window_um, args.spatial_half_width)
    for row in rows:
        row.update(
            {
                "s2d_path": str(args.s2d),
                "trace_peak_snr": f"{float(np.nanmax(np.abs(profile / np.maximum(profile_err, 1e-30)))):.6g}",
                "spatial_rows": str(sci.shape[0]),
                "dispersion_columns": str(sci.shape[1]),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_2d(sci, wave, lines, args.z, source_row, args.plot)

    print(f"wrote {args.out}")
    print(f"wrote {args.plot}")
    for row in rows:
        print(f"{row['line']:>9} obs={row['expected_observed_um']} snr2d={row['line_snr_2d'] or '-'} {row['read']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
