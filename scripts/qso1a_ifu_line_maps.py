#!/usr/bin/env python3
"""Create quick-look line maps from Abell2744-QSO1a JWST/NIRSpec IFU cubes.

This is a first-pass scientific triage tool. It estimates local continuum from
sidebands, integrates flux in a line window, and writes FITS image maps plus a
CSV summary. It is not a substitute for full spectral modeling.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits


DEFAULT_LINES = {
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


def wavelength_axis(header: fits.Header) -> np.ndarray:
    n = int(header["NAXIS3"])
    crval = float(header["CRVAL3"])
    cdelt = float(header["CDELT3"])
    crpix = float(header.get("CRPIX3", 1.0))
    return crval + (np.arange(n, dtype=float) + 1.0 - crpix) * cdelt


def finite_sum(values: np.ndarray, axis: int = 0) -> np.ndarray:
    return np.nansum(np.where(np.isfinite(values), values, 0.0), axis=axis)


def make_line_map(
    cube: np.ndarray,
    err: np.ndarray,
    wave: np.ndarray,
    observed_um: float,
    line_half_width_um: float,
    side_inner_factor: float = 1.5,
    side_outer_factor: float = 4.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, int, int]:
    distance = np.abs(wave - observed_um)
    line_mask = distance <= line_half_width_um
    side_mask = (distance > side_inner_factor * line_half_width_um) & (
        distance <= side_outer_factor * line_half_width_um
    )

    if line_mask.sum() < 2 or side_mask.sum() < 4:
        shape = cube.shape[1:]
        empty = np.full(shape, np.nan, dtype=float)
        return empty, empty, empty, int(line_mask.sum()), int(side_mask.sum())

    continuum = np.nanmedian(cube[side_mask, :, :], axis=0)
    line_flux = finite_sum(cube[line_mask, :, :] - continuum, axis=0)
    line_err = np.sqrt(finite_sum(err[line_mask, :, :] ** 2, axis=0))
    snr = np.divide(line_flux, line_err, out=np.full_like(line_flux, np.nan), where=line_err > 0)
    peak_map = np.nanmax(cube[line_mask, :, :] - continuum, axis=0)
    return line_flux, snr, peak_map, int(line_mask.sum()), int(side_mask.sum())


def choose_width(filename: str) -> float:
    return 0.025 if "g395h" in filename.lower() else 0.08


def write_map(path: Path, data: np.ndarray, source_header: fits.Header, comment: str) -> None:
    header = fits.Header()
    for key in ("CTYPE1", "CTYPE2", "CRVAL1", "CRVAL2", "CDELT1", "CDELT2", "CRPIX1", "CRPIX2", "CUNIT1", "CUNIT2"):
        if key in source_header:
            header[key] = source_header[key]
    header["COMMENT"] = comment
    path.parent.mkdir(parents=True, exist_ok=True)
    fits.PrimaryHDU(data.astype("float32"), header=header).writeto(path, overwrite=True)


def process_cube(path: Path, outdir: Path, z: float) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with fits.open(path, memmap=True) as hdul:
        sci_hdu = hdul["SCI"]
        cube = np.asarray(sci_hdu.data, dtype=float)
        err = np.asarray(hdul["ERR"].data, dtype=float)
        wave = wavelength_axis(sci_hdu.header)
        width = choose_width(path.name)

        for line_name, rest_um in DEFAULT_LINES.items():
            observed_um = rest_um * (1.0 + z)
            if observed_um < wave.min() or observed_um > wave.max():
                continue

            line_flux, snr, peak_map, line_n, side_n = make_line_map(
                cube, err, wave, observed_um, width
            )
            stem = f"{path.stem}_{line_name}"
            write_map(
                outdir / "line_flux" / f"{stem}_line_flux.fits",
                line_flux,
                sci_hdu.header,
                f"{line_name} continuum-subtracted line flux map",
            )
            write_map(
                outdir / "snr" / f"{stem}_snr.fits",
                snr,
                sci_hdu.header,
                f"{line_name} approximate SNR map",
            )
            write_map(
                outdir / "peak" / f"{stem}_peak.fits",
                peak_map,
                sci_hdu.header,
                f"{line_name} local peak above continuum map",
            )

            rows.append(
                {
                    "cube": path.name,
                    "line": line_name,
                    "rest_um": f"{rest_um:.6f}",
                    "observed_um": f"{observed_um:.6f}",
                    "half_width_um": f"{width:.6f}",
                    "line_planes": str(line_n),
                    "sideband_planes": str(side_n),
                    "max_snr": f"{np.nanmax(snr):.6g}",
                    "sum_line_flux": f"{np.nansum(line_flux):.6g}",
                    "peak_pixel_y": str(int(np.nanargmax(snr) // snr.shape[1])),
                    "peak_pixel_x": str(int(np.nanargmax(snr) % snr.shape[1])),
                }
            )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path("data/raw/qso1a-5015"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/qso1a_ifu_line_maps"))
    parser.add_argument("--z", type=float, default=7.04)
    args = parser.parse_args()

    cubes = sorted(args.input_dir.glob("*_s3d.fits"))
    if not cubes:
        raise SystemExit(f"No *_s3d.fits cubes found in {args.input_dir}")

    all_rows: list[dict[str, str]] = []
    for cube in cubes:
        all_rows.extend(process_cube(cube, args.outdir, args.z))

    summary = args.outdir / "qso1a_ifu_line_summary.csv"
    summary.parent.mkdir(parents=True, exist_ok=True)
    with summary.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = [
            "cube",
            "line",
            "rest_um",
            "observed_um",
            "half_width_um",
            "line_planes",
            "sideband_planes",
            "max_snr",
            "sum_line_flux",
            "peak_pixel_y",
            "peak_pixel_x",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"Processed {len(cubes)} cubes")
    print(f"Wrote {len(all_rows)} line summaries to {summary}")
    for row in sorted(all_rows, key=lambda item: float(item["max_snr"]), reverse=True)[:12]:
        print(
            f"{row['cube']} {row['line']:10s} "
            f"obs={row['observed_um']}um max_snr={row['max_snr']} "
            f"peak=({row['peak_pixel_y']},{row['peak_pixel_x']})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
