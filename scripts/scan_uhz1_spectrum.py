#!/usr/bin/env python3
"""Scan the local UHZ1 NIRSpec/PRISM spectrum for redshifted line features."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits


REST_LINES_UM = {
    "Ly_alpha": 0.121567,
    "N_V_1240": 0.1240,
    "C_IV_1549": 0.1549,
    "He_II_1640": 0.1640,
    "O_III_1666": 0.1666,
    "C_III_1909": 0.1909,
    "O_II_3727": 0.3727,
    "Ne_III_3869": 0.3869,
    "H_delta": 0.4102,
    "H_gamma": 0.4341,
    "O_III_4363": 0.4363,
    "H_beta": 0.4861,
    "O_III_4959": 0.4959,
    "O_III_5007": 0.5007,
}


def robust_continuum(flux: np.ndarray) -> tuple[float, float]:
    finite = np.isfinite(flux)
    if finite.sum() < 10:
        return float("nan"), float("nan")
    median = float(np.nanmedian(flux[finite]))
    mad = float(np.nanmedian(np.abs(flux[finite] - median)))
    sigma = 1.4826 * mad if mad > 0 else float(np.nanstd(flux[finite]))
    return median, sigma


def load_x1d(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        table = hdul["EXTRACT1D"].data
        wavelength = np.asarray(table["WAVELENGTH"], dtype=float)
        flux = np.asarray(table["FLUX"], dtype=float)
        error = np.asarray(table["FLUX_ERROR"], dtype=float)
    valid = np.isfinite(wavelength) & np.isfinite(flux) & np.isfinite(error) & (error > 0)
    return wavelength[valid], flux[valid], error[valid]


def scan_lines(wavelength: np.ndarray, flux: np.ndarray, error: np.ndarray, z: float, window_um: float):
    rows = []
    continuum, continuum_sigma = robust_continuum(flux)
    snr = (flux - continuum) / error
    for name, rest_um in REST_LINES_UM.items():
        observed_um = rest_um * (1.0 + z)
        in_range = wavelength.min() <= observed_um <= wavelength.max()
        if in_range:
            mask = np.abs(wavelength - observed_um) <= window_um
            if mask.any():
                local_index = int(np.nanargmax(snr[mask]))
                indexes = np.where(mask)[0]
                peak_index = int(indexes[local_index])
                peak_wave = float(wavelength[peak_index])
                peak_flux = float(flux[peak_index])
                peak_error = float(error[peak_index])
                peak_snr = float(snr[peak_index])
                n_bins = int(mask.sum())
            else:
                peak_wave = peak_flux = peak_error = peak_snr = float("nan")
                n_bins = 0
        else:
            peak_wave = peak_flux = peak_error = peak_snr = float("nan")
            n_bins = 0
        rows.append(
            {
                "target_name": "UHZ1",
                "z_used": f"{z:.6f}",
                "line_name": name,
                "rest_um": f"{rest_um:.6f}",
                "expected_observed_um": f"{observed_um:.6f}",
                "within_spectrum": str(in_range),
                "search_window_um": f"{window_um:.4f}",
                "n_bins": str(n_bins),
                "peak_observed_um": f"{peak_wave:.6f}" if np.isfinite(peak_wave) else "",
                "peak_flux": f"{peak_flux:.8e}" if np.isfinite(peak_flux) else "",
                "peak_flux_error": f"{peak_error:.8e}" if np.isfinite(peak_error) else "",
                "peak_snr_vs_global_median": f"{peak_snr:.3f}" if np.isfinite(peak_snr) else "",
                "global_median_flux": f"{continuum:.8e}" if np.isfinite(continuum) else "",
                "global_robust_flux_sigma": f"{continuum_sigma:.8e}" if np.isfinite(continuum_sigma) else "",
            }
        )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spectrum", type=Path, default=Path("data/raw/uhz1-program2561/jw02561-o006_s000036792_nirspec_clear-prism_x1d.fits"))
    parser.add_argument("--out", type=Path, default=Path("data/index/uhz1_line_scan.csv"))
    parser.add_argument("--z", type=float, default=10.073)
    parser.add_argument("--window-um", type=float, default=0.08)
    args = parser.parse_args()

    wavelength, flux, error = load_x1d(args.spectrum)
    rows = scan_lines(wavelength, flux, error, args.z, args.window_um)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} line rows to {args.out}")
    print(f"spectrum wavelength range {wavelength.min():.3f}-{wavelength.max():.3f} um with {len(wavelength)} valid bins")
    for row in rows:
        if row["within_spectrum"] == "True":
            print(
                f"{row['line_name']:12s} expected={row['expected_observed_um']}um "
                f"peak={row['peak_observed_um']}um snr={row['peak_snr_vs_global_median']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
