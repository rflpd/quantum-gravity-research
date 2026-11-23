#!/usr/bin/env python3
"""Create UHZ1 NIRCam cutouts and simple aperture photometry summaries."""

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


UHZ1_RA_DEG = 3.567070796
UHZ1_DEC_DEG = -30.3778606
FILTER_ORDER = ("F277W", "F356W", "F410M", "F444W")


@dataclass
class Layer:
    filter_name: str
    path: Path
    data: np.ndarray
    wcs: WCS
    bunit: str
    date_beg: str


def load_layers(image_dir: Path) -> list[Layer]:
    layers = []
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            sci = hdul["SCI"]
            primary = hdul[0].header
            layers.append(
                Layer(
                    filter_name=str(primary.get("FILTER", sci.header.get("FILTER", ""))).upper(),
                    path=path,
                    data=np.asarray(sci.data, dtype=np.float32),
                    wcs=WCS(sci.header),
                    bunit=str(sci.header.get("BUNIT", primary.get("BUNIT", ""))),
                    date_beg=str(primary.get("DATE-BEG", "")),
                )
            )
    return sorted(layers, key=lambda layer: FILTER_ORDER.index(layer.filter_name))


def normalize(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data)
    vmin, vmax = PercentileInterval(99.4).get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data)
    return np.asarray(ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)(data))


def aperture_stats(cutout: Cutout2D, aperture_radius_px: float, annulus_inner_px: float, annulus_outer_px: float) -> dict[str, float]:
    center = ((cutout.data.shape[1] - 1) / 2.0, (cutout.data.shape[0] - 1) / 2.0)
    aperture = CircularAperture(center, r=aperture_radius_px)
    annulus = CircularAnnulus(center, r_in=annulus_inner_px, r_out=annulus_outer_px)
    phot = aperture_photometry(cutout.data, aperture)
    ann = aperture_photometry(cutout.data, annulus)
    annulus_mask = annulus.to_mask(method="center").multiply(cutout.data)
    annulus_values = annulus_mask[np.isfinite(annulus_mask) & (annulus_mask != 0)]
    aperture_sum = float(phot["aperture_sum"][0])
    annulus_sum = float(ann["aperture_sum"][0])
    background_per_pixel = annulus_sum / annulus.area
    background_sum = background_per_pixel * aperture.area
    background_subtracted = aperture_sum - background_sum
    annulus_std = float(np.nanstd(annulus_values)) if annulus_values.size else float("nan")
    aperture_noise = annulus_std * np.sqrt(aperture.area) if np.isfinite(annulus_std) else float("nan")
    return {
        "aperture_sum": aperture_sum,
        "aperture_area_px": float(aperture.area),
        "background_per_pixel": float(background_per_pixel),
        "annulus_std_per_pixel": annulus_std,
        "background_sum": float(background_sum),
        "background_subtracted_sum": float(background_subtracted),
        "aperture_snr_from_annulus": float(background_subtracted / aperture_noise) if aperture_noise and np.isfinite(aperture_noise) else float("nan"),
        "peak": float(np.nanmax(cutout.data)),
        "median": float(np.nanmedian(cutout.data)),
    }


def save_filter_png(cutout: Cutout2D, layer: Layer, out: Path) -> None:
    image = normalize(cutout.data)
    fig, ax = plt.subplots(figsize=(4.6, 4.6), constrained_layout=True)
    ax.imshow(image, origin="lower", cmap="magma", interpolation="nearest")
    ax.scatter([image.shape[1] / 2], [image.shape[0] / 2], marker="+", color="#64d2ff", s=90, linewidths=1.3)
    ax.set_title(f"UHZ1 {layer.filter_name}", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def save_rgb(cutouts: dict[str, Cutout2D], out: Path) -> None:
    rgb = np.dstack(
        [
            normalize(cutouts["F444W"].data),
            normalize(cutouts["F356W"].data),
            normalize(cutouts["F277W"].data),
        ]
    )
    fig, ax = plt.subplots(figsize=(5.2, 5.2), constrained_layout=True)
    ax.imshow(rgb, origin="lower", interpolation="nearest")
    ax.scatter([rgb.shape[1] / 2], [rgb.shape[0] / 2], marker="+", color="#64d2ff", s=95, linewidths=1.4)
    ax.set_title("UHZ1 RGB F444W/F356W/F277W", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=170)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/uhz1-program2561-nircam"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/uhz1_cutouts"))
    parser.add_argument("--index", type=Path, default=Path("data/index/uhz1_nircam_photometry.csv"))
    parser.add_argument("--size-arcsec", type=float, default=5.0)
    parser.add_argument("--aperture-radius-arcsec", type=float, default=0.16)
    parser.add_argument("--annulus-inner-arcsec", type=float, default=0.30)
    parser.add_argument("--annulus-outer-arcsec", type=float, default=0.55)
    args = parser.parse_args()

    coord = SkyCoord(UHZ1_RA_DEG * u.deg, UHZ1_DEC_DEG * u.deg)
    layers = load_layers(args.image_dir)
    present = {layer.filter_name for layer in layers}
    missing = [name for name in FILTER_ORDER if name not in present]
    if missing:
        raise SystemExit(f"missing filters: {', '.join(missing)}")

    rows = []
    cutouts: dict[str, Cutout2D] = {}
    for layer in layers:
        pixel_scales = proj_plane_pixel_scales(layer.wcs) * 3600.0
        pixel_scale_arcsec = float(np.nanmean(pixel_scales))
        cutout = Cutout2D(layer.data, coord, size=args.size_arcsec * u.arcsec, wcs=layer.wcs, mode="strict", copy=True)
        cutouts[layer.filter_name] = cutout
        x, y = layer.wcs.world_to_pixel(coord)
        stats = aperture_stats(
            cutout,
            args.aperture_radius_arcsec / pixel_scale_arcsec,
            args.annulus_inner_arcsec / pixel_scale_arcsec,
            args.annulus_outer_arcsec / pixel_scale_arcsec,
        )
        png_path = args.outdir / f"uhz1_{layer.filter_name.lower()}_cutout.png"
        save_filter_png(cutout, layer, png_path)
        rows.append(
            {
                "target_name": "UHZ1",
                "ra": f"{UHZ1_RA_DEG:.8f}",
                "dec": f"{UHZ1_DEC_DEG:.8f}",
                "z_literature": "10.073",
                "filter": layer.filter_name,
                "source_image": str(layer.path),
                "date_beg": layer.date_beg,
                "bunit": layer.bunit,
                "pixel_scale_arcsec": f"{pixel_scale_arcsec:.6f}",
                "image_x": f"{float(x):.3f}",
                "image_y": f"{float(y):.3f}",
                "inside_image": "True",
                "cutout_png": str(png_path),
                **{key: f"{value:.8e}" for key, value in stats.items()},
            }
        )

    rgb_path = args.outdir / "uhz1_rgb_f444w_f356w_f277w.png"
    save_rgb(cutouts, rgb_path)

    args.index.parent.mkdir(parents=True, exist_ok=True)
    with args.index.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    by_filter = {row["filter"]: float(row["background_subtracted_sum"]) for row in rows}
    print(f"wrote {len(rows)} rows to {args.index}")
    print(f"wrote RGB cutout to {rgb_path}")
    for row in rows:
        print(
            f"{row['filter']} aperture_bgsub={row['background_subtracted_sum']} "
            f"peak={row['peak']} png={row['cutout_png']}"
        )
    if by_filter.get("F277W", 0) != 0:
        print(f"F444W/F277W aperture ratio {by_filter.get('F444W', float('nan')) / by_filter['F277W']:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
