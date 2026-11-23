#!/usr/bin/env python3
"""Make NIRCam cutouts for JADES photometric/X-ray lead 1175619."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy.visualization import AsinhStretch, ImageNormalize, PercentileInterval
from astropy.wcs import WCS
from astropy.wcs.utils import proj_plane_pixel_scales
from photutils.aperture import CircularAnnulus, CircularAperture, aperture_photometry


TARGET_ID = "1175619"
TARGET_RA = 189.213159
TARGET_DEC = 62.1817925
FILTER_ORDER = ("F277W", "F356W", "F444W")


@dataclass
class Layer:
    filter_name: str
    path: Path
    data: np.ndarray
    wcs: WCS


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def load_layers(image_dir: Path) -> list[Layer]:
    layers = []
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            sci = hdul["SCI"]
            filt = str(hdul[0].header.get("FILTER", sci.header.get("FILTER", ""))).upper()
            if filt in FILTER_ORDER:
                layers.append(Layer(filt, path, np.asarray(sci.data, dtype=np.float32), WCS(sci.header)))
    return sorted(layers, key=lambda layer: FILTER_ORDER.index(layer.filter_name))


def normalize(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data)
    vmin, vmax = PercentileInterval(99.4).get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data)
    return np.asarray(ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)(data))


def aperture_stats(cutout: Cutout2D, radius_px: float, annulus_inner_px: float, annulus_outer_px: float) -> dict[str, float]:
    center = ((cutout.data.shape[1] - 1) / 2.0, (cutout.data.shape[0] - 1) / 2.0)
    aperture = CircularAperture(center, r=radius_px)
    annulus = CircularAnnulus(center, r_in=annulus_inner_px, r_out=annulus_outer_px)
    phot = aperture_photometry(cutout.data, aperture)
    ann = aperture_photometry(cutout.data, annulus)
    annulus_mask = annulus.to_mask(method="center").multiply(cutout.data)
    annulus_values = annulus_mask[np.isfinite(annulus_mask) & (annulus_mask != 0)]
    aperture_sum = float(phot["aperture_sum"][0])
    background_per_pixel = float(ann["aperture_sum"][0]) / annulus.area
    background_sum = background_per_pixel * aperture.area
    bgsub = aperture_sum - background_sum
    annulus_std = float(np.nanstd(annulus_values)) if annulus_values.size else float("nan")
    noise = annulus_std * np.sqrt(aperture.area) if np.isfinite(annulus_std) else float("nan")
    return {
        "aperture_sum": aperture_sum,
        "background_subtracted_sum": bgsub,
        "aperture_snr_from_annulus": bgsub / noise if noise and np.isfinite(noise) else float("nan"),
        "peak": float(np.nanmax(cutout.data)),
        "median": float(np.nanmedian(cutout.data)),
    }


def xray_offsets(matches: list[dict[str, str]], center: SkyCoord) -> list[dict[str, float | str]]:
    out = []
    seen = set()
    for row in matches:
        if row.get("target_name") != TARGET_ID or row.get("match_status") != "match":
            continue
        key = (row.get("match_name", ""), row.get("match_ra", ""), row.get("match_dec", ""))
        if key in seen:
            continue
        seen.add(key)
        try:
            coord = SkyCoord(float(row["match_ra"]) * u.deg, float(row["match_dec"]) * u.deg)
        except Exception:
            continue
        out.append(
            {
                "name": row.get("match_name", ""),
                "catalog": row.get("catalog", ""),
                "separation_arcsec": center.separation(coord).arcsec,
                "coord": coord,
            }
        )
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/jades-1175619-nircam"))
    parser.add_argument("--xray", type=Path, default=Path("data/index/jades_photometric_frontier_xray_crossmatch_r3arcsec.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/jades_1175619_cutouts"))
    parser.add_argument("--index", type=Path, default=Path("data/index/jades_1175619_nircam_photometry.csv"))
    parser.add_argument("--size-arcsec", type=float, default=6.0)
    args = parser.parse_args()

    target = SkyCoord(TARGET_RA * u.deg, TARGET_DEC * u.deg)
    layers = load_layers(args.image_dir)
    if {layer.filter_name for layer in layers} != set(FILTER_ORDER):
        raise SystemExit("missing one or more F277W/F356W/F444W images")
    xray = xray_offsets(read_csv(args.xray), target)

    args.outdir.mkdir(parents=True, exist_ok=True)
    rows = []
    cutouts = {}
    for layer in layers:
        scales = proj_plane_pixel_scales(layer.wcs) * 3600.0
        scale = float(np.nanmean(scales))
        cutout = Cutout2D(layer.data, target, size=args.size_arcsec * u.arcsec, wcs=layer.wcs, mode="partial", copy=True)
        cutouts[layer.filter_name] = cutout
        stats = aperture_stats(cutout, 0.16 / scale, 0.30 / scale, 0.55 / scale)
        image = normalize(cutout.data)
        fig, ax = plt.subplots(figsize=(4.8, 4.8), constrained_layout=True)
        ax.imshow(image, origin="lower", cmap="magma", interpolation="nearest")
        ax.scatter([image.shape[1] / 2], [image.shape[0] / 2], marker="+", color="#64d2ff", s=100, linewidths=1.4, label="JADES 1175619")
        for match in xray:
            x, y = cutout.wcs.world_to_pixel(match["coord"])
            ax.scatter([x], [y], marker="x", color="#ffcf5a", s=55, linewidths=1.1)
        ax.set_title(f"JADES {TARGET_ID} {layer.filter_name}", fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])
        out = args.outdir / f"jades_{TARGET_ID}_{layer.filter_name.lower()}_cutout.png"
        fig.savefig(out, dpi=170)
        plt.close(fig)
        rows.append(
            {
                "target_name": TARGET_ID,
                "ra": f"{TARGET_RA:.9f}",
                "dec": f"{TARGET_DEC:.9f}",
                "filter": layer.filter_name,
                "source_image": str(layer.path),
                "pixel_scale_arcsec": f"{scale:.6f}",
                "cutout_png": str(out),
                **{key: f"{value:.8e}" for key, value in stats.items()},
            }
        )

    rgb = np.dstack([normalize(cutouts["F444W"].data), normalize(cutouts["F356W"].data), normalize(cutouts["F277W"].data)])
    fig, ax = plt.subplots(figsize=(5.4, 5.4), constrained_layout=True)
    ax.imshow(rgb, origin="lower", interpolation="nearest")
    ax.scatter([rgb.shape[1] / 2], [rgb.shape[0] / 2], marker="+", color="#64d2ff", s=105, linewidths=1.4, label="JADES 1175619")
    for match in xray:
        x, y = cutouts["F444W"].wcs.world_to_pixel(match["coord"])
        ax.scatter([x], [y], marker="x", color="#ffcf5a", s=60, linewidths=1.2)
    ax.set_title("JADES 1175619 RGB F444W/F356W/F277W", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
    rgb_path = args.outdir / f"jades_{TARGET_ID}_rgb_f444w_f356w_f277w_xray_overlay.png"
    fig.savefig(rgb_path, dpi=180)
    plt.close(fig)

    args.index.parent.mkdir(parents=True, exist_ok=True)
    with args.index.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.index}")
    print(f"wrote RGB cutout to {rgb_path}")
    for row in rows:
        print(
            f"{row['filter']} bgsub={row['background_subtracted_sum']} "
            f"snr={row['aperture_snr_from_annulus']} png={row['cutout_png']}"
        )
    for match in xray:
        print(f"xray {match['catalog']} {match['name']} sep={match['separation_arcsec']:.3f} arcsec")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
