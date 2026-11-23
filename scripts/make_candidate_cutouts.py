#!/usr/bin/env python3
"""Make JWST/NIRCam cutouts for the ranked follow-up candidates."""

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
from astropy.nddata.utils import NoOverlapError, PartialOverlapError
from astropy import units as u
from astropy.visualization import ImageNormalize, PercentileInterval, AsinhStretch
from astropy.wcs import WCS


FILTER_ORDER = ("F277W", "F356W", "F444W")


@dataclass
class ImageLayer:
    filter_name: str
    path: Path
    obs_id: str
    data: np.ndarray
    wcs: WCS


def load_images(image_dir: Path) -> dict[str, list[ImageLayer]]:
    layers: dict[str, list[ImageLayer]] = {}
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            filter_name = hdul[0].header.get("FILTER") or hdul[1].header.get("FILTER")
            if not filter_name:
                stem_bits = path.stem.split("_")
                filter_name = stem_bits[-2].split("-")[-1].upper()
            data = np.asarray(hdul["SCI"].data, dtype=np.float32)
            wcs = WCS(hdul["SCI"].header)
        obs_id = path.name.split("_")[0]
        layers.setdefault(filter_name.upper(), []).append(ImageLayer(filter_name.upper(), path, obs_id, data, wcs))
    return layers


def normalize_panel(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data, dtype=float)
    interval = PercentileInterval(99.2)
    vmin, vmax = interval.get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data, dtype=float)
    norm = ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)
    return np.asarray(norm(data), dtype=float)


def write_single_filter_png(
    cutout: Cutout2D,
    candidate: dict[str, str],
    filter_name: str,
    out_path: Path,
    size_arcsec: float,
) -> None:
    image = normalize_panel(cutout.data)
    fig, ax = plt.subplots(figsize=(4.5, 4.5), constrained_layout=True)
    ax.imshow(image, origin="lower", cmap="magma", interpolation="nearest")
    ax.scatter([image.shape[1] / 2.0], [image.shape[0] / 2.0], marker="+", s=80, color="#38bdf8", linewidths=1.3)
    ax.set_title(
        f"MSA {candidate['msa_id']}  z={float(candidate['z_spec']):.4f}  {filter_name}",
        fontsize=10,
    )
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(
        0.03,
        0.04,
        f"{size_arcsec:.1f} arcsec",
        color="white",
        fontsize=8,
        transform=ax.transAxes,
        bbox={"facecolor": "black", "alpha": 0.35, "pad": 2, "edgecolor": "none"},
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def make_rgb_png(
    channels: dict[str, np.ndarray],
    candidate: dict[str, str],
    out_path: Path,
    size_arcsec: float,
) -> None:
    red = normalize_panel(channels["F444W"])
    green = normalize_panel(channels["F356W"])
    blue = normalize_panel(channels["F277W"])
    rgb = np.dstack([red, green, blue])

    fig, ax = plt.subplots(figsize=(5.2, 5.2), constrained_layout=True)
    ax.imshow(rgb, origin="lower", interpolation="nearest")
    ax.scatter([rgb.shape[1] / 2.0], [rgb.shape[0] / 2.0], marker="+", s=92, color="#7dd3fc", linewidths=1.5)
    ax.set_title(
        f"MSA {candidate['msa_id']} / multiband {candidate['multiband_id']}  z={float(candidate['z_spec']):.4f}",
        fontsize=10,
    )
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(
        0.03,
        0.04,
        f"RGB: F444W/F356W/F277W  |  {size_arcsec:.1f} arcsec",
        color="white",
        fontsize=8,
        transform=ax.transAxes,
        bbox={"facecolor": "black", "alpha": 0.42, "pad": 2, "edgecolor": "none"},
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def flux_summary(data: np.ndarray) -> dict[str, float]:
    finite = np.isfinite(data)
    if finite.sum() == 0:
        return {"median": np.nan, "p95": np.nan, "peak": np.nan, "center_3px_sum": np.nan}
    cy, cx = np.array(data.shape) // 2
    y0, y1 = max(cy - 1, 0), min(cy + 2, data.shape[0])
    x0, x1 = max(cx - 1, 0), min(cx + 2, data.shape[1])
    center = data[y0:y1, x0:x1]
    return {
        "median": float(np.nanmedian(data)),
        "p95": float(np.nanpercentile(data, 95)),
        "peak": float(np.nanmax(data)),
        "center_3px_sum": float(np.nansum(center)),
    }


def read_candidates(path: Path, limit: int | None) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    return rows if limit is None else rows[:limit]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/proposal2756-images"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/top_candidate_image_cutouts"))
    parser.add_argument("--index", type=Path, default=Path("data/index/top_candidate_image_cutouts.csv"))
    parser.add_argument("--size-arcsec", type=float, default=8.0)
    parser.add_argument("--limit", type=int, default=15)
    args = parser.parse_args()

    layers = load_images(args.image_dir)
    missing = [name for name in FILTER_ORDER if name not in layers]
    if missing:
        raise SystemExit(f"Missing required filters: {', '.join(missing)}")

    candidates = read_candidates(args.followup, args.limit)
    rows: list[dict[str, object]] = []
    size = u.Quantity((args.size_arcsec, args.size_arcsec), u.arcsec)

    for candidate in candidates:
        coord = SkyCoord(float(candidate["ra"]) * u.deg, float(candidate["dec"]) * u.deg)
        msa = int(candidate["msa_id"])
        channel_data: dict[str, np.ndarray] = {}
        statuses: list[str] = []

        for filter_name in FILTER_ORDER:
            stats = {"median": np.nan, "p95": np.nan, "peak": np.nan, "center_3px_sum": np.nan}
            out_png = Path("")
            source_image = ""
            status = "no_cutout:NoCoveringImage"
            for layer in layers[filter_name]:
                try:
                    cutout = Cutout2D(
                        layer.data,
                        position=coord,
                        size=size,
                        wcs=layer.wcs,
                        mode="strict",
                        copy=True,
                    )
                except (NoOverlapError, PartialOverlapError, ValueError) as exc:
                    status = f"no_cutout:{exc.__class__.__name__}"
                    continue

                out_png = args.outdir / f"msa_{msa:06d}_{layer.obs_id}_{filter_name}.png"
                stats = flux_summary(cutout.data)
                write_single_filter_png(cutout, candidate, f"{filter_name} {layer.obs_id}", out_png, args.size_arcsec)
                channel_data[filter_name] = cutout.data
                source_image = str(layer.path)
                status = "ok"
                break

            statuses.append(status)
            rows.append(
                {
                    "msa_id": candidate["msa_id"],
                    "multiband_id": candidate["multiband_id"],
                    "ra": candidate["ra"],
                    "dec": candidate["dec"],
                    "z_spec": candidate["z_spec"],
                    "followup_score": candidate.get("followup_score", ""),
                    "max_line_snr": candidate.get("max_line_snr", ""),
                    "top_line": candidate.get("top_line", ""),
                    "filter": filter_name,
                    "status": status,
                    "median_flux": stats["median"],
                    "p95_flux": stats["p95"],
                    "peak_flux": stats["peak"],
                    "center_3px_sum": stats["center_3px_sum"],
                    "source_image": source_image,
                    "png_path": str(out_png),
                }
            )

        if all(status == "ok" for status in statuses):
            rgb_path = args.outdir / f"msa_{msa:06d}_rgb_f444w_f356w_f277w.png"
            make_rgb_png(channel_data, candidate, rgb_path, args.size_arcsec)
            rows.append(
                {
                    "msa_id": candidate["msa_id"],
                    "multiband_id": candidate["multiband_id"],
                    "ra": candidate["ra"],
                    "dec": candidate["dec"],
                    "z_spec": candidate["z_spec"],
                    "followup_score": candidate.get("followup_score", ""),
                    "max_line_snr": candidate.get("max_line_snr", ""),
                    "top_line": candidate.get("top_line", ""),
                    "filter": "RGB_F444W_F356W_F277W",
                    "status": "ok",
                    "median_flux": "",
                    "p95_flux": "",
                    "peak_flux": "",
                    "center_3px_sum": "",
                    "source_image": "selected-per-filter",
                    "png_path": str(rgb_path),
                }
            )

    args.index.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "msa_id",
        "multiband_id",
        "ra",
        "dec",
        "z_spec",
        "followup_score",
        "max_line_snr",
        "top_line",
        "filter",
        "status",
        "median_flux",
        "p95_flux",
        "peak_flux",
        "center_3px_sum",
        "source_image",
        "png_path",
    ]
    with args.index.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    ok_rgb = sum(1 for row in rows if row["filter"] == "RGB_F444W_F356W_F277W" and row["status"] == "ok")
    print(f"Wrote {args.index}")
    print(f"Wrote {ok_rgb} RGB cutouts and {sum(1 for row in rows if row['status'] == 'ok')} total successful cutout rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
