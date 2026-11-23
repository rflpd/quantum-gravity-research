#!/usr/bin/env python3
"""Batch visual sanity checks for JADES photometric frontier candidates."""

from __future__ import annotations

import argparse
import csv
import warnings
from concurrent.futures import ThreadPoolExecutor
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


FILTER_ORDER = ("F277W", "F356W", "F444W")


@dataclass
class Layer:
    filter_name: str
    path: Path
    data: np.ndarray
    wcs: WCS
    pixel_scale_arcsec: float


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value) -> float:
    try:
        out = float(value)
        return out if np.isfinite(out) else float("nan")
    except Exception:
        return float("nan")


def normalize(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data)
    vmin, vmax = PercentileInterval(99.4).get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data)
    return np.asarray(ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)(data))


def load_layers(image_dir: Path) -> list[Layer]:
    layers = []
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            sci = hdul["SCI"]
            filt = str(hdul[0].header.get("FILTER", sci.header.get("FILTER", ""))).upper()
            if filt not in FILTER_ORDER:
                continue
            wcs = WCS(sci.header)
            scale = float(np.nanmean(proj_plane_pixel_scales(wcs) * 3600.0))
            layers.append(Layer(filt, path, np.asarray(sci.data, dtype=np.float32), wcs, scale))
    return sorted(layers, key=lambda layer: FILTER_ORDER.index(layer.filter_name))


def inside(layer: Layer, coord: SkyCoord) -> bool:
    x, y = layer.wcs.world_to_pixel(coord)
    return np.isfinite(x) and np.isfinite(y) and 0 <= x < layer.data.shape[1] and 0 <= y < layer.data.shape[0]


def aperture_stats(cutout: Cutout2D, scale_arcsec: float) -> dict[str, float]:
    center = ((cutout.data.shape[1] - 1) / 2.0, (cutout.data.shape[0] - 1) / 2.0)
    aperture = CircularAperture(center, r=0.16 / scale_arcsec)
    annulus = CircularAnnulus(center, r_in=0.30 / scale_arcsec, r_out=0.55 / scale_arcsec)
    phot = aperture_photometry(cutout.data, aperture)
    ann = aperture_photometry(cutout.data, annulus)
    annulus_mask = annulus.to_mask(method="center").multiply(cutout.data)
    annulus_values = annulus_mask[np.isfinite(annulus_mask) & (annulus_mask != 0)]
    aperture_sum = float(phot["aperture_sum"][0])
    background_per_pixel = float(ann["aperture_sum"][0]) / annulus.area
    bgsub = aperture_sum - background_per_pixel * aperture.area
    annulus_std = float(np.nanstd(annulus_values)) if annulus_values.size else float("nan")
    noise = annulus_std * np.sqrt(aperture.area) if np.isfinite(annulus_std) else float("nan")
    finite_cutout = cutout.data[np.isfinite(cutout.data)]
    return {
        "bgsub": bgsub,
        "snr": bgsub / noise if noise and np.isfinite(noise) else float("nan"),
        "peak": float(np.nanmax(finite_cutout)) if finite_cutout.size else float("nan"),
    }


def xray_matches_for(rows: list[dict[str, str]], target_id: str, center: SkyCoord) -> list[dict[str, object]]:
    out = []
    seen = set()
    for row in rows:
        if row.get("target_name") != target_id or row.get("match_status") != "match":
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


def neighbor_metrics(rgb: np.ndarray, scale_arcsec: float) -> dict[str, float]:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        combined = np.nanmean(rgb, axis=2)
    h, w = combined.shape
    yy, xx = np.indices(combined.shape)
    cx = (w - 1) / 2.0
    cy = (h - 1) / 2.0
    radius_arcsec = np.hypot(xx - cx, yy - cy) * scale_arcsec
    center = combined[radius_arcsec <= 0.25]
    outer = combined[(radius_arcsec >= 0.75) & (radius_arcsec <= 3.0)]
    center_values = center[np.isfinite(center)]
    outer_values = outer[np.isfinite(outer)]
    center_peak = float(np.nanmax(center_values)) if center_values.size else float("nan")
    outer_peak = float(np.nanmax(outer_values)) if outer_values.size else float("nan")
    if outer.size:
        masked = np.where((radius_arcsec >= 0.75) & (radius_arcsec <= 3.0), combined, -np.inf)
        y, x = np.unravel_index(int(np.nanargmax(masked)), masked.shape)
        brightest_offset = float(np.hypot(x - cx, y - cy) * scale_arcsec)
    else:
        brightest_offset = float("nan")
    return {
        "center_rgb_peak": center_peak,
        "neighbor_rgb_peak": outer_peak,
        "neighbor_peak_ratio": outer_peak / center_peak if np.isfinite(center_peak) and center_peak > 0 else float("nan"),
        "brightest_neighbor_offset_arcsec": brightest_offset,
    }


def candidate_status(row: dict[str, str], stats: dict[str, float], xray_matches: list[dict[str, object]]) -> str:
    max_snr = max(stats.get(f"{filt.lower()}_snr", float("nan")) for filt in FILTER_ORDER)
    ratio = stats.get("neighbor_peak_ratio", float("nan"))
    nearest_xray = min((m["separation_arcsec"] for m in xray_matches), default=float("nan"))
    if np.isfinite(ratio) and ratio > 3:
        return "reject-neighbor-contaminated"
    if np.isfinite(nearest_xray) and nearest_xray > 1.0:
        return "xray-offset-needs-caution"
    if np.isfinite(max_snr) and max_snr >= 3:
        return "image-survives-basic-check"
    return "weak-local-image-check"


def save_cutout(rgb: np.ndarray, cutout_wcs: WCS, coord: SkyCoord, xray_matches: list[dict[str, object]], out: Path, title: str) -> None:
    fig, ax = plt.subplots(figsize=(5.2, 5.2), constrained_layout=True)
    ax.imshow(rgb, origin="lower", interpolation="nearest")
    ax.scatter([rgb.shape[1] / 2], [rgb.shape[0] / 2], marker="+", color="#64d2ff", s=100, linewidths=1.4)
    for match in xray_matches:
        x, y = cutout_wcs.world_to_pixel(match["coord"])
        ax.scatter([x], [y], marker="x", color="#ffcf5a", s=58, linewidths=1.2)
    ax.set_title(title, fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=170)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/jades_photometric_frontier_candidates.csv"))
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/jades-1175619-nircam"))
    parser.add_argument("--xray", type=Path, default=Path("data/index/jades_photometric_frontier_xray_crossmatch_r3arcsec.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/jades_image_sanity_checks.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/jades_image_sanity_checks"))
    parser.add_argument("--top", type=int, default=500)
    parser.add_argument("--plot-top", type=int, default=40)
    parser.add_argument("--no-plots", action="store_true", help="Skip all cutout PNG generation for fast bulk sweeps.")
    parser.add_argument("--size-arcsec", type=float, default=6.0)
    parser.add_argument("--workers", type=int, default=1, help="Parallel workers for local image measurements.")
    args = parser.parse_args()

    layers = load_layers(args.image_dir)
    if {layer.filter_name for layer in layers} != set(FILTER_ORDER):
        raise SystemExit("need F277W, F356W, and F444W i2d FITS in image-dir")
    layer_by_filter = {layer.filter_name: layer for layer in layers}
    xray_rows = read_csv(args.xray)
    candidates = read_csv(args.candidates)[: args.top]

    def process_candidate(row: dict[str, str]):
        coord = SkyCoord(as_float(row["ra"]) * u.deg, as_float(row["dec"]) * u.deg)
        if not all(inside(layer, coord) for layer in layers):
            return None
        cutouts = {}
        stats: dict[str, float] = {}
        for filt in FILTER_ORDER:
            layer = layer_by_filter[filt]
            cutout = Cutout2D(layer.data, coord, size=args.size_arcsec * u.arcsec, wcs=layer.wcs, mode="partial", copy=True)
            cutouts[filt] = cutout
            filt_stats = aperture_stats(cutout, layer.pixel_scale_arcsec)
            for key, value in filt_stats.items():
                stats[f"{filt.lower()}_{key}"] = value

        rgb = np.dstack([normalize(cutouts["F444W"].data), normalize(cutouts["F356W"].data), normalize(cutouts["F277W"].data)])
        stats.update(neighbor_metrics(rgb, layer_by_filter["F444W"].pixel_scale_arcsec))
        target_id = row["jades_nircam_id"]
        xmatches = xray_matches_for(xray_rows, target_id, coord)
        nearest_xray = min((m["separation_arcsec"] for m in xmatches), default=float("nan"))
        status = candidate_status(row, stats, xmatches)
        png = args.outdir / f"jades_{target_id}_rgb_sanity.png"
        out_row = {
                **row,
                "image_sanity_status": status,
                "nearest_xray_arcsec": f"{nearest_xray:.6g}" if np.isfinite(nearest_xray) else "",
                "n_xray_matches": str(len(xmatches)),
                "cutout_png": str(png),
                **{key: f"{value:.6g}" if np.isfinite(value) else "" for key, value in stats.items()},
            }
        return out_row, rgb, cutouts["F444W"].wcs, coord, xmatches, png, f"JADES {target_id} photo-z {row.get('photoz_eazy')} {status}"

    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            processed = list(executor.map(process_candidate, candidates))
    else:
        processed = [process_candidate(row) for row in candidates]

    processed = [item for item in processed if item is not None]
    out_rows = []
    for idx, item in enumerate(processed):
        out_row, rgb, cutout_wcs, coord, xmatches, png, title = item
        if not args.no_plots and (idx < args.plot_top or xmatches):
            save_cutout(rgb, cutout_wcs, coord, xmatches, png, title)
        else:
            out_row["cutout_png"] = str(png) if png.exists() else ""
        out_rows.append(out_row)

    if not out_rows:
        print("no candidates fell inside all local images")
        return 0
    out_rows.sort(
        key=lambda r: (
            r["image_sanity_status"] == "image-survives-basic-check",
            -as_float(r.get("nearest_xray_arcsec") or "999"),
            as_float(r.get("rank_score")),
        ),
        reverse=True,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out_rows[0].keys()))
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"wrote {len(out_rows)} image-sanity rows to {args.out}")
    if args.no_plots:
        print("skipped cutout PNG generation")
    else:
        print(f"wrote cutouts to {args.outdir}")
    counts = {}
    for row in out_rows:
        counts[row["image_sanity_status"]] = counts.get(row["image_sanity_status"], 0) + 1
    for key, value in sorted(counts.items()):
        print(f"{key}: {value}")
    for row in out_rows[:20]:
        print(
            f"{row['jades_nircam_id']} zphot={row['photoz_eazy']} "
            f"score={row['rank_score']} status={row['image_sanity_status']} "
            f"xray={row['nearest_xray_arcsec'] or '-'} neighbor={row['neighbor_peak_ratio'] or '-'}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
