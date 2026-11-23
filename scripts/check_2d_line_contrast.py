#!/usr/bin/env python3
"""Test expected 2D spectral lines against local sidebands on the source trace."""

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
    if mad > 0:
        return float(1.4826 * mad)
    return float(np.nanstd(finite))


def finite_median(values: np.ndarray, default: float = 0.0) -> float:
    finite = values[np.isfinite(values)]
    if finite.size == 0:
        return default
    return float(np.median(finite))


def read_2d(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        sci_name = "SCI" if "SCI" in hdul else "FLUX" if "FLUX" in hdul else ""
        err_name = "ERR" if "ERR" in hdul else "FLUX_ERR" if "FLUX_ERR" in hdul else ""
        if not sci_name or not err_name or "WAVELENGTH" not in hdul:
            raise KeyError("2D FITS needs SCI/ERR/WAVELENGTH or FLUX/FLUX_ERR/WAVELENGTH extensions")
        sci = np.asarray(hdul[sci_name].data, dtype=float)
        err = np.asarray(hdul[err_name].data, dtype=float)
        wave = np.asarray(hdul["WAVELENGTH"].data, dtype=float)
    if wave.ndim == 1 and sci.ndim == 2 and wave.shape[0] == sci.shape[1]:
        wave = np.broadcast_to(wave[None, :], sci.shape)
    if sci.shape != err.shape or sci.shape != wave.shape:
        raise ValueError(f"SCI/ERR/WAVELENGTH shape mismatch in {path}")
    return sci, err, wave


def collapse_trace(sci: np.ndarray, err: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    valid = np.isfinite(sci) & np.isfinite(err) & (err > 0)
    weights = np.where(valid, 1.0 / np.maximum(err, 1e-30) ** 2, 0.0)
    weighted = np.where(valid, sci * weights, 0.0)
    profile = weighted.sum(axis=1) / np.maximum(weights.sum(axis=1), 1e-30)
    profile_err = np.sqrt(1.0 / np.maximum(weights.sum(axis=1), 1e-30))
    trace_snr = np.abs(profile / np.maximum(profile_err, 1e-30))
    row = int(np.nanargmax(trace_snr))
    return profile, profile_err, row


def aperture_extract_1d(
    sci: np.ndarray,
    err: np.ndarray,
    wave: np.ndarray,
    source_row: int,
    spatial_half_width: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    n_spatial = sci.shape[0]
    source_lo = max(0, source_row - spatial_half_width)
    source_hi = min(n_spatial, source_row + spatial_half_width + 1)
    source = slice(source_lo, source_hi)
    source_rows = source_hi - source_lo

    background_mask = np.ones(n_spatial, dtype=bool)
    background_mask[source_lo:source_hi] = False

    src_sci = sci[source]
    src_err = err[source]
    bkg_sci = sci[background_mask]

    src_flux = np.nansum(src_sci, axis=0)
    src_var = np.nansum(np.where(np.isfinite(src_err), src_err**2, 0.0), axis=0)
    bkg_per_pixel = np.array([finite_median(bkg_sci[:, col]) for col in range(bkg_sci.shape[1])])
    bkg_sigma = np.array([robust_sigma(bkg_sci[:, col]) for col in range(bkg_sci.shape[1])])
    bkg_var = np.where(np.isfinite(bkg_sigma), (bkg_sigma * source_rows) ** 2, 0.0)

    flux = src_flux - bkg_per_pixel * source_rows
    var = src_var + bkg_var
    wave_1d = np.nanmedian(wave[source], axis=0)
    return wave_1d, flux, var, source_rows


def line_contrast_rows(
    wave_1d: np.ndarray,
    flux_1d: np.ndarray,
    var_1d: np.ndarray,
    lines: dict[str, float],
    z: float,
    source_row: int,
    source_rows: int,
    half_window_um: float,
    sideband_inner: float,
    sideband_outer: float,
) -> list[dict[str, str]]:
    rows = []
    wave_min = float(np.nanmin(wave_1d))
    wave_max = float(np.nanmax(wave_1d))
    for line, rest_um in lines.items():
        obs_um = rest_um * (1.0 + z)
        base = {
            "line": line,
            "rest_um": f"{rest_um:.6f}",
            "expected_observed_um": f"{obs_um:.6f}",
            "source_row": str(source_row),
            "source_spatial_rows": str(source_rows),
        }
        if obs_um < wave_min or obs_um > wave_max:
            rows.append(
                {
                    **base,
                    "line_column_count": "0",
                    "sideband_column_count": "0",
                    "line_flux_sum": "",
                    "sideband_median_per_column": "",
                    "line_contrast_flux": "",
                    "noise_estimate": "",
                    "contrast_snr_2d": "",
                    "read": "outside-2d-wavelength-coverage",
                }
            )
            continue

        distance = np.abs(wave_1d - obs_um)
        line_mask = np.isfinite(flux_1d) & (distance <= half_window_um)
        side_mask = (
            np.isfinite(flux_1d)
            & (distance >= sideband_inner * half_window_um)
            & (distance <= sideband_outer * half_window_um)
        )
        n_line = int(line_mask.sum())
        n_side = int(side_mask.sum())
        if n_line == 0 or n_side < 4:
            rows.append(
                {
                    **base,
                    "line_column_count": str(n_line),
                    "sideband_column_count": str(n_side),
                    "line_flux_sum": "",
                    "sideband_median_per_column": "",
                    "line_contrast_flux": "",
                    "noise_estimate": "",
                    "contrast_snr_2d": "",
                    "read": "insufficient-local-sideband",
                }
            )
            continue

        line_flux = float(np.nansum(flux_1d[line_mask]))
        side_median = float(np.nanmedian(flux_1d[side_mask]))
        side_sigma = robust_sigma(flux_1d[side_mask] - side_median)
        contrast = line_flux - side_median * n_line
        var_noise = float(np.nansum(var_1d[line_mask])) if np.isfinite(var_1d[line_mask]).any() else 0.0
        side_noise = (side_sigma * np.sqrt(n_line)) ** 2 if np.isfinite(side_sigma) else 0.0
        noise = float(np.sqrt(max(var_noise + side_noise, 0.0)))
        snr = contrast / noise if noise > 0 and np.isfinite(noise) else float("nan")

        if np.isfinite(snr) and snr >= 5:
            read = "strong-2d-line-contrast"
        elif np.isfinite(snr) and snr >= 3:
            read = "supported-2d-line-contrast"
        elif np.isfinite(snr) and snr <= -3:
            read = "negative-2d-line-contrast"
        else:
            read = "weak-2d-line-contrast"

        rows.append(
            {
                **base,
                "line_column_count": str(n_line),
                "sideband_column_count": str(n_side),
                "line_flux_sum": f"{line_flux:.8g}",
                "sideband_median_per_column": f"{side_median:.8g}",
                "line_contrast_flux": f"{contrast:.8g}",
                "noise_estimate": f"{noise:.8g}",
                "contrast_snr_2d": f"{snr:.6g}" if np.isfinite(snr) else "",
                "read": read,
            }
        )
    return rows


def plot_contrast(
    wave_1d: np.ndarray,
    flux_1d: np.ndarray,
    lines: dict[str, float],
    z: float,
    out: Path,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(11, 4.8), constrained_layout=True)
    ax.plot(wave_1d, flux_1d, color="#0f172a", linewidth=0.9)
    finite = flux_1d[np.isfinite(flux_1d)]
    if finite.size:
        lo, hi = np.nanpercentile(finite, [1, 99])
        if np.isfinite(lo) and np.isfinite(hi) and hi > lo:
            pad = 0.2 * (hi - lo)
            ax.set_ylim(lo - pad, hi + pad)
    for line, rest_um in lines.items():
        obs_um = rest_um * (1.0 + z)
        if np.nanmin(wave_1d) <= obs_um <= np.nanmax(wave_1d):
            ax.axvline(obs_um, color="#b91c1c", linewidth=0.8, alpha=0.8)
            ax.text(obs_um, ax.get_ylim()[1], line, color="#b91c1c", rotation=90, va="top", ha="right", fontsize=8)
    ax.axhline(0, color="#64748b", linewidth=0.8, alpha=0.7)
    ax.set_xlabel("observed wavelength (um)")
    ax.set_ylabel("2D aperture flux minus spatial background")
    ax.set_title("2D line contrast against local sidebands")
    fig.savefig(out, dpi=160)
    plt.close(fig)


def parse_lines(line_set: str, custom_lines: list[str]) -> dict[str, float]:
    lines = DEFAULT_LINES if line_set == "hbeta-oiii" else DIAGNOSTIC_LINES
    if not custom_lines:
        return dict(lines)
    parsed = {}
    for item in custom_lines:
        name, rest_um = item.split(":", 1)
        parsed[name] = float(rest_um)
    return parsed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--s2d", type=Path, required=True)
    parser.add_argument("--z", type=float, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--plot", type=Path, required=True)
    parser.add_argument("--half-window-um", type=float, default=0.055)
    parser.add_argument("--spatial-half-width", type=int, default=1)
    parser.add_argument("--sideband-inner", type=float, default=1.5)
    parser.add_argument("--sideband-outer", type=float, default=4.0)
    parser.add_argument("--line-set", choices=["hbeta-oiii", "diagnostic"], default="hbeta-oiii")
    parser.add_argument("--line", action="append", default=[], help="Custom NAME:REST_UM line. Can be repeated.")
    args = parser.parse_args()

    lines = parse_lines(args.line_set, args.line)
    sci, err, wave = read_2d(args.s2d)
    profile, profile_err, source_row = collapse_trace(sci, err)
    wave_1d, flux_1d, var_1d, source_rows = aperture_extract_1d(
        sci, err, wave, source_row, args.spatial_half_width
    )
    rows = line_contrast_rows(
        wave_1d,
        flux_1d,
        var_1d,
        lines,
        args.z,
        source_row,
        source_rows,
        args.half_window_um,
        args.sideband_inner,
        args.sideband_outer,
    )
    trace_peak_snr = float(np.nanmax(np.abs(profile / np.maximum(profile_err, 1e-30))))
    for row in rows:
        row.update(
            {
                "s2d_path": str(args.s2d),
                "trace_peak_snr": f"{trace_peak_snr:.6g}",
                "spatial_rows": str(sci.shape[0]),
                "dispersion_columns": str(sci.shape[1]),
                "half_window_um": f"{args.half_window_um:.6g}",
                "sideband_inner_half_windows": f"{args.sideband_inner:.6g}",
                "sideband_outer_half_windows": f"{args.sideband_outer:.6g}",
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_contrast(wave_1d, flux_1d, lines, args.z, args.plot)

    print(f"wrote {args.out}")
    print(f"wrote {args.plot}")
    for row in rows:
        print(f"{row['line']:>9} obs={row['expected_observed_um']} contrast_snr={row['contrast_snr_2d'] or '-'} {row['read']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
