#!/usr/bin/env python3
"""Scan downloaded candidate x1d spectra for expected redshifted lines."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits


LINES = {
    "Ly_alpha": 0.121567,
    "CIV_1549": 0.1549,
    "HeII_1640": 0.1640,
    "CIII_1909": 0.1909,
    "MgII_2800": 0.2800,
    "NeV_3426": 0.3426,
    "OII_3727": 0.3727,
    "H_gamma": 0.4340,
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
    "H_alpha": 0.6563,
}


def scan_spectrum(path: Path, z: float) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with fits.open(path, memmap=True) as hdul:
        data = hdul["EXTRACT1D"].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err_name = "FLUX_ERROR" if "FLUX_ERROR" in data.names else "ERROR"
        err = np.asarray(data[err_name], dtype=float)
        good = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
        wave, flux, err = wave[good], flux[good], err[good]
        width = 0.08 if "prism" in path.name.lower() else 0.025
        for line, rest_um in LINES.items():
            observed_um = rest_um * (1.0 + z)
            if observed_um < wave.min() or observed_um > wave.max():
                continue
            distance = np.abs(wave - observed_um)
            line_mask = distance <= width
            side_mask = (distance > 1.5 * width) & (distance <= 4.0 * width)
            if line_mask.sum() < 2 or side_mask.sum() < 4:
                continue
            baseline = float(np.nanmedian(flux[side_mask]))
            local = (flux[line_mask] - baseline) / err[line_mask]
            peak_index = int(np.nanargmax(local))
            excess = float(np.trapezoid(flux[line_mask] - baseline, wave[line_mask]))
            rows.append(
                {
                    "spectrum": path.name,
                    "line": line,
                    "z": f"{z:.6f}",
                    "rest_um": f"{rest_um:.6f}",
                    "observed_um": f"{observed_um:.6f}",
                    "peak_wave_um": f"{wave[line_mask][peak_index]:.6f}",
                    "peak_snr_over_local_baseline": f"{float(local[peak_index]):.6g}",
                    "integrated_excess_flux_wave_units": f"{excess:.6g}",
                }
            )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/top_candidate_line_scan.csv"))
    args = parser.parse_args()

    all_rows: list[dict[str, str]] = []
    with args.manifest.open(newline="", encoding="utf-8") as handle:
        for item in csv.DictReader(handle):
            all_rows.extend(scan_spectrum(Path(item["local_path"]), float(item["z_spec"])))

    all_rows.sort(key=lambda row: float(row["peak_snr_over_local_baseline"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(all_rows[0].keys()) if all_rows else [
        "spectrum",
        "line",
        "z",
        "rest_um",
        "observed_um",
        "peak_wave_um",
        "peak_snr_over_local_baseline",
        "integrated_excess_flux_wave_units",
    ]
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Wrote {len(all_rows)} line-window rows to {args.out}")
    for row in all_rows[:30]:
        print(
            f"{row['spectrum']} {row['line']:10s} z={row['z']} "
            f"obs={row['observed_um']} peak={row['peak_wave_um']} "
            f"snr={row['peak_snr_over_local_baseline']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
