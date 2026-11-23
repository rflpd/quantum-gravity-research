#!/usr/bin/env python3
"""Compare UHZ1 Chandra aperture counts with nearby control positions."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import astropy.units as u
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
from scipy.stats import poisson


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


def load_events(root: Path, coord: SkyCoord) -> list[dict[str, np.ndarray | float]]:
    loaded = []
    for path in event_paths(root):
        with fits.open(path, memmap=True) as hdul:
            events = hdul["EVENTS"]
            header = events.header
            source_x, source_y = event_wcs(header).world_to_pixel(coord)
            data = events.data
            loaded.append(
                {
                    "exposure": float(header.get("EXPOSURE", 0.0)),
                    "source_x": float(source_x),
                    "source_y": float(source_y),
                    "x": np.asarray(data["x"], dtype=float),
                    "y": np.asarray(data["y"], dtype=float),
                    "energy": np.asarray(data["energy"], dtype=float),
                }
            )
    return loaded


def aperture_stats(
    loaded: list[dict[str, np.ndarray | float]],
    dx_arcsec: float,
    dy_arcsec: float,
    band: tuple[float, float],
    source_radius_px: float,
    annulus_inner_px: float,
    annulus_outer_px: float,
) -> dict[str, float]:
    dx_px = dx_arcsec / CHANDRA_PIXEL_ARCSEC
    dy_px = dy_arcsec / CHANDRA_PIXEL_ARCSEC
    source_counts = 0
    annulus_counts = 0
    exposure = 0.0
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
    scaled_background = annulus_counts * source_area / annulus_area
    net = source_counts - scaled_background
    noise = np.sqrt(source_counts + scaled_background) if source_counts + scaled_background > 0 else np.nan
    snr = net / noise if np.isfinite(noise) and noise > 0 else np.nan
    poisson_p = poisson.sf(source_counts - 1, scaled_background) if source_counts > 0 else 1.0
    return {
        "exposure_seconds": exposure,
        "source_counts": float(source_counts),
        "background_annulus_counts": float(annulus_counts),
        "scaled_background_counts": float(scaled_background),
        "net_counts": float(net),
        "simple_snr": float(snr),
        "poisson_p_bg_fixed": float(poisson_p),
    }


def make_control_offsets(inner: float, outer: float, step: float) -> list[tuple[float, float]]:
    values = np.arange(-outer, outer + step / 2, step)
    offsets = []
    for dy in values:
        for dx in values:
            radius = float(np.hypot(dx, dy))
            if inner <= radius <= outer:
                offsets.append((float(dx), float(dy)))
    return offsets


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("data/raw/chandra-uhz1-all"))
    parser.add_argument("--out", type=Path, default=Path("data/index/uhz1_chandra_local_control_positions.csv"))
    parser.add_argument("--summary", type=Path, default=Path("data/index/uhz1_chandra_local_control_summary.csv"))
    parser.add_argument("--source-radius-arcsec", type=float, default=2.0)
    parser.add_argument("--annulus-inner-arcsec", type=float, default=6.0)
    parser.add_argument("--annulus-outer-arcsec", type=float, default=20.0)
    parser.add_argument("--control-inner-arcsec", type=float, default=25.0)
    parser.add_argument("--control-outer-arcsec", type=float, default=90.0)
    parser.add_argument("--control-step-arcsec", type=float, default=5.0)
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    loaded = load_events(args.root, coord)
    if not loaded:
        raise SystemExit(f"no evt2 files found under {args.root}")

    source_radius_px = args.source_radius_arcsec / CHANDRA_PIXEL_ARCSEC
    annulus_inner_px = args.annulus_inner_arcsec / CHANDRA_PIXEL_ARCSEC
    annulus_outer_px = args.annulus_outer_arcsec / CHANDRA_PIXEL_ARCSEC
    offsets = [(0.0, 0.0)] + make_control_offsets(args.control_inner_arcsec, args.control_outer_arcsec, args.control_step_arcsec)
    rows = []
    summaries = []
    for band_name, band in BANDS.items():
        band_rows = []
        for dx, dy in offsets:
            stats = aperture_stats(loaded, dx, dy, band, source_radius_px, annulus_inner_px, annulus_outer_px)
            row = {
                "target_name": "UHZ1" if dx == 0.0 and dy == 0.0 else "local_control",
                "energy_band": band_name,
                "dx_arcsec": f"{dx:.3f}",
                "dy_arcsec": f"{dy:.3f}",
                "offset_radius_arcsec": f"{np.hypot(dx, dy):.3f}",
                "source_radius_arcsec": f"{args.source_radius_arcsec:.3f}",
                "annulus_inner_arcsec": f"{args.annulus_inner_arcsec:.3f}",
                "annulus_outer_arcsec": f"{args.annulus_outer_arcsec:.3f}",
                **{key: f"{value:.8g}" for key, value in stats.items()},
            }
            rows.append(row)
            band_rows.append(row)
        target = next(row for row in band_rows if row["target_name"] == "UHZ1")
        controls = [row for row in band_rows if row["target_name"] == "local_control"]
        target_snr = float(target["simple_snr"])
        target_net = float(target["net_counts"])
        snr_controls = np.array([float(row["simple_snr"]) for row in controls])
        net_controls = np.array([float(row["net_counts"]) for row in controls])
        summaries.append(
            {
                "energy_band": band_name,
                "control_positions": str(len(controls)),
                "target_net_counts": target["net_counts"],
                "target_simple_snr": target["simple_snr"],
                "target_poisson_p_bg_fixed": target["poisson_p_bg_fixed"],
                "control_net_median": f"{np.median(net_controls):.8g}",
                "control_net_p90": f"{np.percentile(net_controls, 90):.8g}",
                "control_net_p95": f"{np.percentile(net_controls, 95):.8g}",
                "control_net_max": f"{np.max(net_controls):.8g}",
                "control_snr_median": f"{np.median(snr_controls):.8g}",
                "control_snr_p90": f"{np.percentile(snr_controls, 90):.8g}",
                "control_snr_p95": f"{np.percentile(snr_controls, 95):.8g}",
                "control_snr_max": f"{np.max(snr_controls):.8g}",
                "empirical_p_snr_ge_target": f"{(np.sum(snr_controls >= target_snr) + 1) / (len(controls) + 1):.8g}",
                "empirical_p_net_ge_target": f"{(np.sum(net_controls >= target_net) + 1) / (len(controls) + 1):.8g}",
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    with args.summary.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summaries[0].keys()))
        writer.writeheader()
        writer.writerows(summaries)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote {len(summaries)} rows to {args.summary}")
    for row in summaries:
        print(
            f"{row['energy_band']} target_snr={row['target_simple_snr']} "
            f"control_p95={row['control_snr_p95']} "
            f"empirical_p={row['empirical_p_snr_ge_target']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
