#!/usr/bin/env python3
"""Scan small Chandra aperture offsets around UHZ1.

This is a diagnostic, not a formal Chandra detection pipeline. It checks whether
the simple aperture-count excess is centered at the JWST/NIRSpec coordinate or
nearby, which helps decide whether the next step needs astrometric registration,
PSF/exposure modeling, or both.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import astropy.units as u
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS


UHZ1_RA_DEG = 3.56707080
UHZ1_DEC_DEG = -30.37786060
CHANDRA_PIXEL_ARCSEC = 0.492
BANDS = {
    "soft_0p5_2kev": (500.0, 2000.0),
    "hard_2_7kev": (2000.0, 7000.0),
    "full_0p5_7kev": (500.0, 7000.0),
}


def event_paths(root: Path) -> list[Path]:
    return sorted(root.glob("*/primary/*_evt2.fits.gz"))


def event_wcs(header: fits.Header) -> WCS:
    wcs_header = fits.Header()
    wcs_header["NAXIS"] = 2
    wcs_header["NAXIS1"] = int(header.get("TLMAX11", 8192))
    wcs_header["NAXIS2"] = int(header.get("TLMAX12", 8192))
    wcs_header["CTYPE1"] = header["TCTYP11"]
    wcs_header["CTYPE2"] = header["TCTYP12"]
    wcs_header["CRVAL1"] = header["TCRVL11"]
    wcs_header["CRVAL2"] = header["TCRVL12"]
    wcs_header["CRPIX1"] = header["TCRPX11"]
    wcs_header["CRPIX2"] = header["TCRPX12"]
    wcs_header["CDELT1"] = header["TCDLT11"]
    wcs_header["CDELT2"] = header["TCDLT12"]
    return WCS(wcs_header)


def load_events(root: Path, coord: SkyCoord) -> list[dict[str, np.ndarray | float | str]]:
    loaded = []
    for path in event_paths(root):
        with fits.open(path, memmap=True) as hdul:
            events = hdul["EVENTS"]
            header = events.header
            source_x, source_y = event_wcs(header).world_to_pixel(coord)
            data = events.data
            loaded.append(
                {
                    "obsid": str(header.get("OBS_ID", path.parts[-3])),
                    "exposure": float(header.get("EXPOSURE", 0.0)),
                    "source_x": float(source_x),
                    "source_y": float(source_y),
                    "x": np.asarray(data["x"], dtype=float),
                    "y": np.asarray(data["y"], dtype=float),
                    "energy": np.asarray(data["energy"], dtype=float),
                }
            )
    return loaded


def count_at_offset(
    loaded: list[dict[str, np.ndarray | float | str]],
    dx_arcsec: float,
    dy_arcsec: float,
    band: tuple[float, float],
    source_radius_px: float,
    annulus_inner_px: float,
    annulus_outer_px: float,
) -> dict[str, float]:
    source_counts = 0
    annulus_counts = 0
    exposure = 0.0
    dx_px = dx_arcsec / CHANDRA_PIXEL_ARCSEC
    dy_px = dy_arcsec / CHANDRA_PIXEL_ARCSEC
    for event in loaded:
        x = event["x"]
        y = event["y"]
        energy = event["energy"]
        assert isinstance(x, np.ndarray)
        assert isinstance(y, np.ndarray)
        assert isinstance(energy, np.ndarray)
        cx = float(event["source_x"]) + dx_px
        cy = float(event["source_y"]) + dy_px
        radius = np.hypot(x - cx, y - cy)
        band_mask = (energy >= band[0]) & (energy <= band[1]) & np.isfinite(radius)
        source_counts += int((band_mask & (radius <= source_radius_px)).sum())
        annulus_counts += int((band_mask & (radius >= annulus_inner_px) & (radius <= annulus_outer_px)).sum())
        exposure += float(event["exposure"])
    source_area = np.pi * source_radius_px**2
    annulus_area = np.pi * (annulus_outer_px**2 - annulus_inner_px**2)
    background = annulus_counts * source_area / annulus_area
    net = source_counts - background
    noise = np.sqrt(source_counts + background) if source_counts + background > 0 else np.nan
    snr = net / noise if np.isfinite(noise) and noise > 0 else np.nan
    return {
        "exposure_seconds": exposure,
        "source_counts": float(source_counts),
        "background_annulus_counts": float(annulus_counts),
        "scaled_background_counts": float(background),
        "net_counts": float(net),
        "simple_snr": float(snr),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/raw/chandra-uhz1-all"))
    parser.add_argument("--out", type=Path, default=Path("data/index/uhz1_chandra_offset_scan.csv"))
    parser.add_argument("--max-offset-arcsec", type=float, default=3.0)
    parser.add_argument("--step-arcsec", type=float, default=0.5)
    parser.add_argument("--source-radius-arcsec", type=float, default=2.0)
    parser.add_argument("--annulus-inner-arcsec", type=float, default=6.0)
    parser.add_argument("--annulus-outer-arcsec", type=float, default=20.0)
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    loaded = load_events(args.root, coord)
    if not loaded:
        raise SystemExit(f"no evt2 files found under {args.root}")

    source_radius_px = args.source_radius_arcsec / CHANDRA_PIXEL_ARCSEC
    annulus_inner_px = args.annulus_inner_arcsec / CHANDRA_PIXEL_ARCSEC
    annulus_outer_px = args.annulus_outer_arcsec / CHANDRA_PIXEL_ARCSEC
    offsets = np.arange(-args.max_offset_arcsec, args.max_offset_arcsec + args.step_arcsec / 2, args.step_arcsec)
    rows = []
    for band_name, band in BANDS.items():
        for dy in offsets:
            for dx in offsets:
                stats = count_at_offset(loaded, float(dx), float(dy), band, source_radius_px, annulus_inner_px, annulus_outer_px)
                rows.append(
                    {
                        "target_name": "UHZ1",
                        "energy_band": band_name,
                        "dx_arcsec": f"{dx:.3f}",
                        "dy_arcsec": f"{dy:.3f}",
                        "source_radius_arcsec": f"{args.source_radius_arcsec:.3f}",
                        "annulus_inner_arcsec": f"{args.annulus_inner_arcsec:.3f}",
                        "annulus_outer_arcsec": f"{args.annulus_outer_arcsec:.3f}",
                        **{key: f"{value:.6f}" for key, value in stats.items()},
                    }
                )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for band_name in BANDS:
        top = max((row for row in rows if row["energy_band"] == band_name), key=lambda row: float(row["simple_snr"]))
        print(
            f"{band_name} best dx={top['dx_arcsec']} dy={top['dy_arcsec']} "
            f"src={top['source_counts']} bkg={top['scaled_background_counts']} "
            f"net={top['net_counts']} snr={top['simple_snr']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
