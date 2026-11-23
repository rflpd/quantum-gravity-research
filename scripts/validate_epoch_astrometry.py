#!/usr/bin/env python3
"""Validate that two JWST/NIRCam epochs are measuring the same sky source."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy import units as u
from astropy.visualization import AsinhStretch, ImageNormalize, PercentileInterval
from astropy.wcs import WCS
from photutils.centroids import centroid_com


FILTERS = ("F277W", "F356W", "F444W")
EARLY_OBS = "jw02756-o003"
LATE_OBS = "jw02756-o002"


@dataclass
class ImageLayer:
    obs_id: str
    filter_name: str
    path: Path
    date_beg: str
    data: np.ndarray
    wcs: WCS
    pixscale_arcsec: float


def load_images(image_dir: Path) -> dict[tuple[str, str], ImageLayer]:
    layers = {}
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            filt = (hdul[0].header.get("FILTER") or "").upper()
            if filt not in FILTERS:
                continue
            obs_id = path.name.split("_")[0]
            header = hdul["SCI"].header
            pixar = header.get("PIXAR_A2")
            pixscale = float(np.sqrt(pixar)) if pixar else float(abs(header.get("CDELT1", 1.75e-5)) * 3600.0)
            layers[(obs_id, filt)] = ImageLayer(
                obs_id=obs_id,
                filter_name=filt,
                path=path,
                date_beg=hdul[0].header.get("DATE-BEG", ""),
                data=np.asarray(hdul["SCI"].data, dtype=np.float32),
                wcs=WCS(header),
                pixscale_arcsec=pixscale,
            )
    return layers


def read_candidates(path: Path, msa_ids: str) -> list[dict[str, str]]:
    wanted = {str(int(part.strip())) for part in msa_ids.split(",")}
    with path.open(newline="", encoding="utf-8") as handle:
        return [row for row in csv.DictReader(handle) if str(int(row["msa_id"])) in wanted]


def normalize(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data, dtype=float)
    vmin, vmax = PercentileInterval(99.0).get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data, dtype=float)
    return np.asarray(ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)(data), dtype=float)


def centroid_measure(layer: ImageLayer, coord: SkyCoord, size_arcsec: float) -> dict[str, object]:
    x_full, y_full = layer.wcs.world_to_pixel(coord)
    try:
        cutout = Cutout2D(
            layer.data,
            coord,
            u.Quantity((size_arcsec, size_arcsec), u.arcsec),
            wcs=layer.wcs,
            mode="strict",
            copy=True,
        )
    except Exception as exc:
        return {
            "status": f"no_cutout:{exc.__class__.__name__}",
            "catalog_x": x_full,
            "catalog_y": y_full,
        }

    data = np.asarray(cutout.data, dtype=float)
    border = np.concatenate([data[0, :], data[-1, :], data[:, 0], data[:, -1]])
    bg = float(np.nanmedian(border[np.isfinite(border)]))
    work = data - bg
    work[~np.isfinite(work)] = 0.0
    work[work < 0] = 0.0
    if np.nansum(work) <= 0:
        return {
            "status": "no_positive_flux",
            "catalog_x": x_full,
            "catalog_y": y_full,
        }

    cx, cy = centroid_com(work)
    center_x = (data.shape[1] - 1) / 2.0
    center_y = (data.shape[0] - 1) / 2.0
    dx_pix = float(cx - center_x)
    dy_pix = float(cy - center_y)
    offset_arcsec = float(np.hypot(dx_pix, dy_pix) * layer.pixscale_arcsec)
    centroid_coord = cutout.wcs.pixel_to_world(cx, cy)
    sep_arcsec = float(coord.separation(centroid_coord).arcsec)
    return {
        "status": "ok",
        "catalog_x": float(x_full),
        "catalog_y": float(y_full),
        "cutout_centroid_x": float(cx),
        "cutout_centroid_y": float(cy),
        "dx_from_catalog_arcsec": float(dx_pix * layer.pixscale_arcsec),
        "dy_from_catalog_arcsec": float(dy_pix * layer.pixscale_arcsec),
        "centroid_offset_arcsec": offset_arcsec,
        "sky_separation_arcsec": sep_arcsec,
        "background": bg,
        "centroid_ra": float(centroid_coord.ra.deg),
        "centroid_dec": float(centroid_coord.dec.deg),
    }


def same_source_read(early: dict[str, object], late: dict[str, object]) -> str:
    if early.get("status") != "ok" or late.get("status") != "ok":
        return "not-measurable"
    early_off = float(early["centroid_offset_arcsec"])
    late_off = float(late["centroid_offset_arcsec"])
    early_coord = SkyCoord(float(early["centroid_ra"]) * u.deg, float(early["centroid_dec"]) * u.deg)
    late_coord = SkyCoord(float(late["centroid_ra"]) * u.deg, float(late["centroid_dec"]) * u.deg)
    centroid_sep = float(early_coord.separation(late_coord).arcsec)
    if early_off <= 0.18 and late_off <= 0.18 and centroid_sep <= 0.20:
        return "same-source-supported"
    if early_off <= 0.35 and late_off <= 0.35 and centroid_sep <= 0.35:
        return "same-source-plausible"
    return "centroid-mismatch-or-contamination"


def write_panel(cand: dict[str, str], filt: str, early_layer: ImageLayer, late_layer: ImageLayer, outdir: Path, size_arcsec: float) -> None:
    coord = SkyCoord(float(cand["ra"]) * u.deg, float(cand["dec"]) * u.deg)
    try:
        early = Cutout2D(early_layer.data, coord, u.Quantity((size_arcsec, size_arcsec), u.arcsec), wcs=early_layer.wcs, mode="strict", copy=True)
        late = Cutout2D(late_layer.data, coord, u.Quantity((size_arcsec, size_arcsec), u.arcsec), wcs=late_layer.wcs, mode="strict", copy=True)
    except Exception:
        return
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.6), constrained_layout=True)
    for ax, cutout, title in [
        (axes[0], early, f"{EARLY_OBS} {early_layer.date_beg[:10]}"),
        (axes[1], late, f"{LATE_OBS} {late_layer.date_beg[:10]}"),
    ]:
        ax.imshow(normalize(np.asarray(cutout.data, dtype=float)), origin="lower", cmap="magma")
        ax.scatter([(cutout.data.shape[1] - 1) / 2.0], [(cutout.data.shape[0] - 1) / 2.0], marker="+", s=90, color="#38bdf8", linewidths=1.4)
        ax.set_title(title)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle(f"MSA {int(cand['msa_id'])} {filt}: same-coordinate check", fontsize=11)
    outdir.mkdir(parents=True, exist_ok=True)
    fig.savefig(outdir / f"msa_{int(cand['msa_id']):06d}_{filt}_same_coordinate_check.png", dpi=150)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--msa-ids", default="110003,10025,100004")
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/proposal2756-images"))
    parser.add_argument("--out", type=Path, default=Path("data/index/epoch_astrometry_validation.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/epoch_astrometry_validation"))
    parser.add_argument("--size-arcsec", type=float, default=2.2)
    args = parser.parse_args()

    layers = load_images(args.image_dir)
    candidates = read_candidates(args.followup, args.msa_ids)
    rows = []
    for cand in candidates:
        coord = SkyCoord(float(cand["ra"]) * u.deg, float(cand["dec"]) * u.deg)
        for filt in FILTERS:
            early_layer = layers[(EARLY_OBS, filt)]
            late_layer = layers[(LATE_OBS, filt)]
            early = centroid_measure(early_layer, coord, args.size_arcsec)
            late = centroid_measure(late_layer, coord, args.size_arcsec)
            read = same_source_read(early, late)
            centroid_sep = ""
            if early.get("status") == "ok" and late.get("status") == "ok":
                early_coord = SkyCoord(float(early["centroid_ra"]) * u.deg, float(early["centroid_dec"]) * u.deg)
                late_coord = SkyCoord(float(late["centroid_ra"]) * u.deg, float(late["centroid_dec"]) * u.deg)
                centroid_sep = float(early_coord.separation(late_coord).arcsec)
            rows.append(
                {
                    "msa_id": cand["msa_id"],
                    "multiband_id": cand["multiband_id"],
                    "z_spec": cand["z_spec"],
                    "filter": filt,
                    "early_obs_id": EARLY_OBS,
                    "early_date": early_layer.date_beg,
                    "early_status": early.get("status", ""),
                    "early_centroid_offset_arcsec": early.get("centroid_offset_arcsec", ""),
                    "late_obs_id": LATE_OBS,
                    "late_date": late_layer.date_beg,
                    "late_status": late.get("status", ""),
                    "late_centroid_offset_arcsec": late.get("centroid_offset_arcsec", ""),
                    "epoch_centroid_separation_arcsec": centroid_sep,
                    "same_source_read": read,
                    "early_catalog_pixel_x": early.get("catalog_x", ""),
                    "early_catalog_pixel_y": early.get("catalog_y", ""),
                    "late_catalog_pixel_x": late.get("catalog_x", ""),
                    "late_catalog_pixel_y": late.get("catalog_y", ""),
                }
            )
            write_panel(cand, filt, early_layer, late_layer, args.plot_dir, args.size_arcsec)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {args.out}")
    print(f"Wrote plots in {args.plot_dir}")
    for row in rows:
        print(
            f"MSA {int(row['msa_id']):6d} {row['filter']} {row['same_source_read']} "
            f"sep={row['epoch_centroid_separation_arcsec']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
