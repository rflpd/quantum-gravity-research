#!/usr/bin/env python3
"""Count Chandra evt2 photons near UHZ1 in a small pilot set."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import astropy.units as u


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


def aperture_counts(
    x: np.ndarray,
    y: np.ndarray,
    energy: np.ndarray,
    source_x: float,
    source_y: float,
    band: tuple[float, float],
    source_radius_px: float,
    annulus_inner_px: float,
    annulus_outer_px: float,
) -> dict[str, float]:
    dx = x - source_x
    dy = y - source_y
    r = np.hypot(dx, dy)
    band_mask = (energy >= band[0]) & (energy <= band[1]) & np.isfinite(r)
    source_mask = band_mask & (r <= source_radius_px)
    annulus_mask = band_mask & (r >= annulus_inner_px) & (r <= annulus_outer_px)
    source_counts = int(source_mask.sum())
    annulus_counts = int(annulus_mask.sum())
    source_area = np.pi * source_radius_px**2
    annulus_area = np.pi * (annulus_outer_px**2 - annulus_inner_px**2)
    background_counts = annulus_counts * source_area / annulus_area if annulus_area > 0 else np.nan
    net_counts = source_counts - background_counts
    # Simple Gaussian-equivalent diagnostic; use as ranking, not formal Poisson inference.
    noise = np.sqrt(source_counts + background_counts) if source_counts + background_counts > 0 else np.nan
    snr = net_counts / noise if np.isfinite(noise) and noise > 0 else np.nan
    return {
        "source_counts": float(source_counts),
        "background_annulus_counts": float(annulus_counts),
        "scaled_background_counts": float(background_counts),
        "net_counts": float(net_counts),
        "simple_snr": float(snr),
    }


def read_evt2(path: Path, coord: SkyCoord, source_radius_arcsec: float, annulus_inner_arcsec: float, annulus_outer_arcsec: float):
    rows = []
    with fits.open(path, memmap=True) as hdul:
        events = hdul["EVENTS"]
        header = events.header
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
        wcs = WCS(wcs_header)
        source_x, source_y = wcs.world_to_pixel(coord)
        data = events.data
        x = np.asarray(data["x"], dtype=float)
        y = np.asarray(data["y"], dtype=float)
        energy = np.asarray(data["energy"], dtype=float)
        exposure = float(header.get("EXPOSURE", 0.0))
        obsid = str(header.get("OBS_ID", path.parts[-3]))
        source_radius_px = source_radius_arcsec / CHANDRA_PIXEL_ARCSEC
        annulus_inner_px = annulus_inner_arcsec / CHANDRA_PIXEL_ARCSEC
        annulus_outer_px = annulus_outer_arcsec / CHANDRA_PIXEL_ARCSEC
        for band_name, band in BANDS.items():
            stats = aperture_counts(
                x,
                y,
                energy,
                float(source_x),
                float(source_y),
                band,
                source_radius_px,
                annulus_inner_px,
                annulus_outer_px,
            )
            rows.append(
                {
                    "target_name": "UHZ1",
                    "obsid": obsid,
                    "evt2_path": str(path),
                    "exposure_seconds": f"{exposure:.3f}",
                    "source_ra": f"{UHZ1_RA_DEG:.8f}",
                    "source_dec": f"{UHZ1_DEC_DEG:.8f}",
                    "source_x": f"{float(source_x):.3f}",
                    "source_y": f"{float(source_y):.3f}",
                    "source_radius_arcsec": f"{source_radius_arcsec:.3f}",
                    "annulus_inner_arcsec": f"{annulus_inner_arcsec:.3f}",
                    "annulus_outer_arcsec": f"{annulus_outer_arcsec:.3f}",
                    "energy_band": band_name,
                    **{key: f"{value:.6f}" for key, value in stats.items()},
                }
            )
    return rows


def combined_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    out = []
    for band in BANDS:
        band_rows = [row for row in rows if row["energy_band"] == band]
        if not band_rows:
            continue
        source_counts = sum(float(row["source_counts"]) for row in band_rows)
        bkg_counts = sum(float(row["scaled_background_counts"]) for row in band_rows)
        ann_counts = sum(float(row["background_annulus_counts"]) for row in band_rows)
        exposure = sum(float(row["exposure_seconds"]) for row in band_rows)
        net = source_counts - bkg_counts
        noise = np.sqrt(source_counts + bkg_counts) if source_counts + bkg_counts > 0 else np.nan
        out.append(
            {
                **band_rows[0],
                "obsid": "combined_pilot",
                "evt2_path": "selected-pilot-evt2-files",
                "exposure_seconds": f"{exposure:.3f}",
                "source_counts": f"{source_counts:.6f}",
                "background_annulus_counts": f"{ann_counts:.6f}",
                "scaled_background_counts": f"{bkg_counts:.6f}",
                "net_counts": f"{net:.6f}",
                "simple_snr": f"{net / noise:.6f}" if np.isfinite(noise) and noise > 0 else "",
            }
        )
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/raw/chandra-uhz1-pilot"))
    parser.add_argument("--out", type=Path, default=Path("data/index/uhz1_chandra_pilot_photon_counts.csv"))
    parser.add_argument("--source-radius-arcsec", type=float, default=1.0)
    parser.add_argument("--annulus-inner-arcsec", type=float, default=5.0)
    parser.add_argument("--annulus-outer-arcsec", type=float, default=15.0)
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    rows: list[dict[str, str]] = []
    for path in event_paths(args.root):
        rows.extend(read_evt2(path, coord, args.source_radius_arcsec, args.annulus_inner_arcsec, args.annulus_outer_arcsec))
    rows.extend(combined_rows(rows))
    if not rows:
        raise SystemExit("no evt2 rows found")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for row in rows:
        if row["obsid"] == "combined_pilot":
            print(
                f"{row['energy_band']} exposure={float(row['exposure_seconds'])/1000:.1f}ks "
                f"src={row['source_counts']} bkg={row['scaled_background_counts']} "
                f"net={row['net_counts']} snr={row['simple_snr']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
