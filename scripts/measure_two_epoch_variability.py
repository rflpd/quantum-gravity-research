#!/usr/bin/env python3
"""Measure crude two-epoch JWST/NIRCam light changes for ranked candidates."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy import units as u
from astropy.wcs import WCS
from photutils.aperture import CircularAnnulus, CircularAperture, aperture_photometry


FILTERS = ("F277W", "F356W", "F444W")
OBS_LABELS = {
    "jw02756-o003": "2022-10-20",
    "jw02756-o002": "2022-12-06",
}


@dataclass
class ImageLayer:
    obs_id: str
    filter_name: str
    path: Path
    date_beg: str
    data: np.ndarray
    err: np.ndarray | None
    wcs: WCS
    pixscale_arcsec: float


def parse_date(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", ""))


def load_images(image_dir: Path) -> list[ImageLayer]:
    layers = []
    for path in sorted(image_dir.glob("*_i2d.fits")):
        with fits.open(path, memmap=True) as hdul:
            filter_name = (hdul[0].header.get("FILTER") or hdul["SCI"].header.get("FILTER") or "").upper()
            if filter_name not in FILTERS:
                continue
            obs_id = path.name.split("_")[0]
            data = np.asarray(hdul["SCI"].data, dtype=np.float32)
            err = np.asarray(hdul["ERR"].data, dtype=np.float32) if "ERR" in hdul else None
            header = hdul["SCI"].header
            pixar = header.get("PIXAR_A2")
            pixscale = float(np.sqrt(pixar)) if pixar else float(abs(header.get("CDELT1", 1.75e-5)) * 3600.0)
            layers.append(
                ImageLayer(
                    obs_id=obs_id,
                    filter_name=filter_name,
                    path=path,
                    date_beg=hdul[0].header.get("DATE-BEG", ""),
                    data=data,
                    err=err,
                    wcs=WCS(header),
                    pixscale_arcsec=pixscale,
                )
            )
    return layers


def measure_layer(layer: ImageLayer, coord: SkyCoord, aperture_arcsec: float, edge_margin_arcsec: float) -> dict[str, object]:
    x, y = layer.wcs.world_to_pixel(coord)
    ny, nx = layer.data.shape
    edge_margin_px = edge_margin_arcsec / layer.pixscale_arcsec
    if not (edge_margin_px <= x < nx - edge_margin_px and edge_margin_px <= y < ny - edge_margin_px):
        return {"status": "no_coverage", "x": x, "y": y}

    aperture_radius_px = aperture_arcsec / layer.pixscale_arcsec
    aperture = CircularAperture((x, y), r=aperture_radius_px)
    annulus = CircularAnnulus((x, y), r_in=aperture_radius_px * 1.8, r_out=aperture_radius_px * 3.8)
    annulus_mask = annulus.to_mask(method="center")
    annulus_data = annulus_mask.multiply(layer.data)
    annulus_values = annulus_data[annulus_mask.data > 0]
    annulus_values = annulus_values[np.isfinite(annulus_values)]
    if annulus_values.size < 10:
        return {"status": "insufficient_pixels", "x": x, "y": y}

    bg_median = float(np.nanmedian(annulus_values))
    bg_sigma = robust_sigma(annulus_values)
    error = layer.err if layer.err is not None else None
    phot = aperture_photometry(layer.data, aperture, error=error, method="exact")
    aperture_sum = float(phot["aperture_sum"][0])
    area = float(aperture.area)
    if not np.isfinite(aperture_sum):
        return {"status": "insufficient_pixels", "x": x, "y": y}
    net_flux = aperture_sum - bg_median * area
    bg_n = int(annulus_values.size)

    if layer.err is not None and "aperture_sum_err" in phot.colnames:
        err_ap = float(phot["aperture_sum_err"][0])
    else:
        err_ap = 0.0
    bg_term = float(np.sqrt(area) * bg_sigma)
    bg_median_term = float(area * bg_sigma / np.sqrt(max(bg_n, 1)))
    flux_err = float(np.sqrt(err_ap**2 + bg_term**2 + bg_median_term**2))
    snr = net_flux / flux_err if flux_err > 0 else float("nan")

    return {
        "status": "ok",
        "x": float(x),
        "y": float(y),
        "aperture_radius_px": float(aperture_radius_px),
        "aperture_area_px": area,
        "background_pixels": bg_n,
        "raw_aperture_sum": aperture_sum,
        "background_median": bg_median,
        "background_sigma": bg_sigma,
        "net_flux": net_flux,
        "net_flux_err": flux_err,
        "aperture_snr": snr,
    }


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 3:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    sigma = 1.4826 * mad
    return float(sigma if np.isfinite(sigma) and sigma > 0 else np.nanstd(finite))


def read_candidates(path: Path, limit: int | None) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    return rows if limit is None else rows[:limit]


def compare_epoch_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    by_key: dict[tuple[str, str], dict[str, dict[str, object]]] = {}
    for row in rows:
        if row["status"] != "ok":
            continue
        key = (str(row["msa_id"]), str(row["filter"]))
        by_key.setdefault(key, {})[str(row["obs_id"])] = row

    comparisons = []
    for (msa_id, filt), by_obs in sorted(by_key.items(), key=lambda item: (int(item[0][0]), item[0][1])):
        if "jw02756-o003" not in by_obs or "jw02756-o002" not in by_obs:
            continue
        early = by_obs["jw02756-o003"]
        late = by_obs["jw02756-o002"]
        f1 = float(early["net_flux"])
        f2 = float(late["net_flux"])
        e1 = float(early["net_flux_err"])
        e2 = float(late["net_flux_err"])
        diff = f2 - f1
        diff_err = float(np.sqrt(e1**2 + e2**2))
        diff_snr = diff / diff_err if diff_err > 0 else float("nan")
        ratio = f2 / f1 if f1 != 0 else float("nan")
        ratio_err = abs(ratio) * np.sqrt((e1 / f1) ** 2 + (e2 / f2) ** 2) if f1 != 0 and f2 != 0 else float("nan")
        observed_days = (parse_date(str(late["date_beg"])) - parse_date(str(early["date_beg"]))).total_seconds() / 86400.0
        z = float(early["z_spec"])
        rest_days = observed_days / (1.0 + z)
        comparisons.append(
            {
                "msa_id": msa_id,
                "multiband_id": early["multiband_id"],
                "ra": early["ra"],
                "dec": early["dec"],
                "z_spec": early["z_spec"],
                "filter": filt,
                "early_obs_id": early["obs_id"],
                "early_date": early["date_beg"],
                "early_net_flux": f1,
                "early_net_flux_err": e1,
                "late_obs_id": late["obs_id"],
                "late_date": late["date_beg"],
                "late_net_flux": f2,
                "late_net_flux_err": e2,
                "observed_epoch_delta_days": observed_days,
                "rest_frame_epoch_delta_days": rest_days,
                "flux_difference_late_minus_early": diff,
                "flux_difference_err": diff_err,
                "flux_difference_snr": diff_snr,
                "late_over_early_flux_ratio": ratio,
                "late_over_early_flux_ratio_err": ratio_err,
                "variability_flag": classify_variability(diff_snr, ratio, ratio_err),
            }
        )
    return comparisons


def classify_variability(diff_snr: float, ratio: float, ratio_err: float) -> str:
    if not np.isfinite(diff_snr):
        return "unusable"
    if abs(diff_snr) >= 5.0:
        return "strong-change-candidate"
    if abs(diff_snr) >= 3.0:
        return "moderate-change-candidate"
    if np.isfinite(ratio) and np.isfinite(ratio_err) and abs(ratio - 1.0) <= max(0.2, 2.0 * ratio_err):
        return "consistent-with-no-change"
    return "weak-change-or-systematic"


def write_target_plots(comparisons: list[dict[str, object]], outdir: Path) -> None:
    by_msa: dict[str, list[dict[str, object]]] = {}
    for row in comparisons:
        by_msa.setdefault(str(row["msa_id"]), []).append(row)

    for msa_id, rows in by_msa.items():
        rows = sorted(rows, key=lambda row: FILTERS.index(str(row["filter"])))
        fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), constrained_layout=True)
        x = np.arange(len(rows))
        labels = [str(row["filter"]) for row in rows]
        early = np.array([float(row["early_net_flux"]) for row in rows])
        late = np.array([float(row["late_net_flux"]) for row in rows])
        early_err = np.array([float(row["early_net_flux_err"]) for row in rows])
        late_err = np.array([float(row["late_net_flux_err"]) for row in rows])
        ratio = np.array([float(row["late_over_early_flux_ratio"]) for row in rows])
        ratio_err = np.array([float(row["late_over_early_flux_ratio_err"]) for row in rows])

        axes[0].errorbar(x - 0.05, early, yerr=early_err, fmt="o", color="#2563eb", label="2022-10-20")
        axes[0].errorbar(x + 0.05, late, yerr=late_err, fmt="o", color="#dc2626", label="2022-12-06")
        axes[0].set_xticks(x, labels)
        axes[0].set_ylabel("Background-subtracted aperture flux")
        axes[0].set_title(f"MSA {int(msa_id)} two-epoch flux")
        axes[0].grid(alpha=0.18)
        axes[0].legend(fontsize=8)

        axes[1].errorbar(x, ratio, yerr=ratio_err, fmt="o", color="#0f766e")
        axes[1].axhline(1.0, color="#64748b", linewidth=0.8, linestyle="--")
        axes[1].set_xticks(x, labels)
        axes[1].set_ylabel("late / early flux ratio")
        axes[1].set_title(f"z={float(rows[0]['z_spec']):.4f}, rest delta ~{float(rows[0]['rest_frame_epoch_delta_days']):.2f} d")
        axes[1].grid(alpha=0.18)

        outdir.mkdir(parents=True, exist_ok=True)
        fig.savefig(outdir / f"msa_{int(msa_id):06d}_two_epoch_flux.png", dpi=150)
        plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/proposal2756-images"))
    parser.add_argument("--measurements-out", type=Path, default=Path("data/index/two_epoch_aperture_measurements.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/two_epoch_light_changes.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/two_epoch_light_changes"))
    parser.add_argument("--limit", type=int, default=15)
    parser.add_argument("--aperture-arcsec", type=float, default=0.20)
    parser.add_argument("--edge-margin-arcsec", type=float, default=1.0)
    args = parser.parse_args()

    candidates = read_candidates(args.followup, args.limit)
    layers = load_images(args.image_dir)
    measurement_rows: list[dict[str, object]] = []
    for candidate in candidates:
        coord = SkyCoord(float(candidate["ra"]) * u.deg, float(candidate["dec"]) * u.deg)
        for layer in layers:
            row = {
                "msa_id": candidate["msa_id"],
                "multiband_id": candidate["multiband_id"],
                "ra": candidate["ra"],
                "dec": candidate["dec"],
                "z_spec": candidate["z_spec"],
                "filter": layer.filter_name,
                "obs_id": layer.obs_id,
                "date_beg": layer.date_beg,
                "source_image": str(layer.path),
            }
            row.update(measure_layer(layer, coord, args.aperture_arcsec, args.edge_margin_arcsec))
            measurement_rows.append(row)

    comparisons = compare_epoch_rows(measurement_rows)
    args.measurements_out.parent.mkdir(parents=True, exist_ok=True)
    with args.measurements_out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(measurement_rows[0].keys()))
        writer.writeheader()
        writer.writerows(measurement_rows)

    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(comparisons[0].keys()) if comparisons else [])
        writer.writeheader()
        writer.writerows(comparisons)

    write_target_plots(comparisons, args.plot_dir)

    print(f"Wrote {args.measurements_out}")
    print(f"Wrote {args.out}")
    print(f"Wrote plots in {args.plot_dir}")
    for row in sorted(comparisons, key=lambda r: abs(float(r["flux_difference_snr"])), reverse=True)[:12]:
        print(
            f"MSA {int(row['msa_id']):6d} {row['filter']} "
            f"ratio={float(row['late_over_early_flux_ratio']):7.3f} "
            f"diff_snr={float(row['flux_difference_snr']):7.2f} "
            f"rest_days={float(row['rest_frame_epoch_delta_days']):5.2f} "
            f"{row['variability_flag']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
