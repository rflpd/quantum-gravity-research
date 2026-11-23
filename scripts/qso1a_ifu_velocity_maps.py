#!/usr/bin/env python3
"""Create quick-look velocity centroid maps from QSO1A NIRSpec IFU cubes.

For each target line, this computes a continuum-subtracted first moment inside
a local wavelength window and converts it to an approximate velocity offset.
This is triage-grade, not a final kinematic model.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits


SPEED_OF_LIGHT_KMS = 299_792.458

DEFAULT_LINES = {
    "H_alpha": 0.6563,
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
    "H_gamma": 0.4340,
    "NeV_3426": 0.3426,
    "CIV_1549": 0.1549,
    "HeII_1640": 0.1640,
}


def wavelength_axis(header: fits.Header) -> np.ndarray:
    n = int(header["NAXIS3"])
    crval = float(header["CRVAL3"])
    cdelt = float(header["CDELT3"])
    crpix = float(header.get("CRPIX3", 1.0))
    return crval + (np.arange(n, dtype=float) + 1.0 - crpix) * cdelt


def choose_width(filename: str) -> float:
    return 0.025 if "g395h" in filename.lower() else 0.08


def write_map(path: Path, data: np.ndarray, source_header: fits.Header, comment: str) -> None:
    header = fits.Header()
    for key in (
        "CTYPE1",
        "CTYPE2",
        "CRVAL1",
        "CRVAL2",
        "CDELT1",
        "CDELT2",
        "CRPIX1",
        "CRPIX2",
        "CUNIT1",
        "CUNIT2",
    ):
        if key in source_header:
            header[key] = source_header[key]
    header["COMMENT"] = comment
    path.parent.mkdir(parents=True, exist_ok=True)
    fits.PrimaryHDU(data.astype("float32"), header=header).writeto(path, overwrite=True)


def robust_span(values: np.ndarray) -> float:
    vals = values[np.isfinite(values)]
    if vals.size < 3:
        return float("nan")
    return float(np.nanpercentile(vals, 90) - np.nanpercentile(vals, 10))


def process_line(
    cube: np.ndarray,
    err: np.ndarray,
    wave: np.ndarray,
    observed_um: float,
    width_um: float,
    min_snr: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, int, int]:
    distance = np.abs(wave - observed_um)
    line_mask = distance <= width_um
    side_mask = (distance > 1.5 * width_um) & (distance <= 4.0 * width_um)

    shape = cube.shape[1:]
    if line_mask.sum() < 2 or side_mask.sum() < 4:
        empty = np.full(shape, np.nan, dtype=float)
        return empty, empty, empty, empty, int(line_mask.sum()), int(side_mask.sum())

    continuum = np.nanmedian(cube[side_mask, :, :], axis=0)
    signal = cube[line_mask, :, :] - continuum
    signal_pos = np.where(np.isfinite(signal) & (signal > 0), signal, 0.0)
    weights = np.nansum(signal_pos, axis=0)
    line_err = np.sqrt(np.nansum(np.where(np.isfinite(err[line_mask, :, :]), err[line_mask, :, :] ** 2, 0.0), axis=0))
    snr = np.divide(weights, line_err, out=np.full(shape, np.nan, dtype=float), where=line_err > 0)

    wave_line = wave[line_mask][:, None, None]
    centroid = np.divide(
        np.nansum(signal_pos * wave_line, axis=0),
        weights,
        out=np.full(shape, np.nan, dtype=float),
        where=weights > 0,
    )
    velocity = SPEED_OF_LIGHT_KMS * (centroid - observed_um) / observed_um
    velocity = np.where(snr >= min_snr, velocity, np.nan)
    centroid = np.where(snr >= min_snr, centroid, np.nan)
    return velocity, centroid, snr, weights, int(line_mask.sum()), int(side_mask.sum())


def process_cube(path: Path, outdir: Path, z: float, min_snr: float) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with fits.open(path, memmap=True) as hdul:
        sci_hdu = hdul["SCI"]
        cube = np.asarray(sci_hdu.data, dtype=float)
        err = np.asarray(hdul["ERR"].data, dtype=float)
        wave = wavelength_axis(sci_hdu.header)
        width = choose_width(path.name)

        for line, rest_um in DEFAULT_LINES.items():
            observed_um = rest_um * (1.0 + z)
            if observed_um < wave.min() or observed_um > wave.max():
                continue
            velocity, centroid, snr, weights, line_n, side_n = process_line(
                cube, err, wave, observed_um, width, min_snr
            )
            stem = f"{path.stem}_{line}"
            write_map(
                outdir / "velocity_kms" / f"{stem}_velocity_kms.fits",
                velocity,
                sci_hdu.header,
                f"{line} approximate velocity centroid map",
            )
            write_map(
                outdir / "centroid_um" / f"{stem}_centroid_um.fits",
                centroid,
                sci_hdu.header,
                f"{line} approximate wavelength centroid map",
            )
            valid = np.isfinite(velocity)
            rows.append(
                {
                    "cube": path.name,
                    "line": line,
                    "rest_um": f"{rest_um:.6f}",
                    "observed_um": f"{observed_um:.6f}",
                    "half_width_um": f"{width:.6f}",
                    "min_snr": f"{min_snr:.3f}",
                    "line_planes": str(line_n),
                    "sideband_planes": str(side_n),
                    "valid_pixels": str(int(valid.sum())),
                    "max_snr": f"{np.nanmax(snr):.6g}",
                    "median_velocity_kms": f"{np.nanmedian(velocity):.6g}",
                    "velocity_p10_p90_span_kms": f"{robust_span(velocity):.6g}",
                    "peak_signal_y": str(int(np.nanargmax(weights) // weights.shape[1])),
                    "peak_signal_x": str(int(np.nanargmax(weights) % weights.shape[1])),
                }
            )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path("data/raw/qso1a-5015"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/qso1a_ifu_velocity_maps"))
    parser.add_argument("--z", type=float, default=7.04)
    parser.add_argument("--min-snr", type=float, default=5.0)
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    for cube in sorted(args.input_dir.glob("*_s3d.fits")):
        rows.extend(process_cube(cube, args.outdir, args.z, args.min_snr))

    if not rows:
        raise SystemExit("No velocity rows produced")

    summary = args.outdir / "qso1a_ifu_velocity_summary.csv"
    summary.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with summary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} velocity summaries to {summary}")
    for row in sorted(rows, key=lambda item: float(item["max_snr"]), reverse=True)[:12]:
        print(
            f"{row['cube']} {row['line']:10s} max_snr={row['max_snr']} "
            f"valid={row['valid_pixels']} span_p10_p90={row['velocity_p10_p90_span_kms']} km/s "
            f"peak=({row['peak_signal_y']},{row['peak_signal_x']})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
