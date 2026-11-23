#!/usr/bin/env python3
"""Stress-test two-epoch variability candidates across apertures/backgrounds."""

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
from astropy.nddata import Cutout2D
from astropy import units as u
from astropy.visualization import AsinhStretch, ImageNormalize, PercentileInterval
from astropy.wcs import WCS
from photutils.aperture import CircularAnnulus, CircularAperture, aperture_photometry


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
    err: np.ndarray | None
    wcs: WCS
    pixscale_arcsec: float


def parse_date(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", ""))


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 3:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    sigma = 1.4826 * mad
    return float(sigma if np.isfinite(sigma) and sigma > 0 else np.nanstd(finite))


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
                err=np.asarray(hdul["ERR"].data, dtype=np.float32) if "ERR" in hdul else None,
                wcs=WCS(header),
                pixscale_arcsec=pixscale,
            )
    return layers


def read_candidates(path: Path, msa_ids: str) -> list[dict[str, str]]:
    wanted = {str(int(part.strip())) for part in msa_ids.split(",")}
    with path.open(newline="", encoding="utf-8") as handle:
        return [row for row in csv.DictReader(handle) if str(int(row["msa_id"])) in wanted]


def measure(
    layer: ImageLayer,
    coord: SkyCoord,
    aperture_arcsec: float,
    annulus_inner_factor: float,
    annulus_outer_factor: float,
) -> dict[str, float | str]:
    x, y = layer.wcs.world_to_pixel(coord)
    ny, nx = layer.data.shape
    radius_px = aperture_arcsec / layer.pixscale_arcsec
    if not (radius_px * annulus_outer_factor + 2 <= x < nx - radius_px * annulus_outer_factor - 2):
        return {"status": "no_coverage"}
    if not (radius_px * annulus_outer_factor + 2 <= y < ny - radius_px * annulus_outer_factor - 2):
        return {"status": "no_coverage"}

    aperture = CircularAperture((x, y), r=radius_px)
    annulus = CircularAnnulus((x, y), r_in=radius_px * annulus_inner_factor, r_out=radius_px * annulus_outer_factor)
    annulus_mask = annulus.to_mask(method="center")
    annulus_data = annulus_mask.multiply(layer.data)
    annulus_values = annulus_data[annulus_mask.data > 0]
    annulus_values = annulus_values[np.isfinite(annulus_values)]
    if annulus_values.size < 10:
        return {"status": "insufficient_background"}

    bg_median = float(np.nanmedian(annulus_values))
    bg_sigma = robust_sigma(annulus_values)
    phot = aperture_photometry(layer.data, aperture, error=layer.err, method="exact")
    raw_sum = float(phot["aperture_sum"][0])
    if not np.isfinite(raw_sum):
        return {"status": "bad_sum"}
    area = float(aperture.area)
    net = raw_sum - bg_median * area
    err_ap = float(phot["aperture_sum_err"][0]) if layer.err is not None and "aperture_sum_err" in phot.colnames else 0.0
    bg_term = float(np.sqrt(area) * bg_sigma)
    bg_median_term = float(area * bg_sigma / np.sqrt(max(int(annulus_values.size), 1)))
    net_err = float(np.sqrt(err_ap**2 + bg_term**2 + bg_median_term**2))
    return {
        "status": "ok",
        "x": float(x),
        "y": float(y),
        "net_flux": net,
        "net_flux_err": net_err,
        "snr": net / net_err if net_err > 0 else float("nan"),
        "background_median": bg_median,
        "background_sigma": bg_sigma,
        "aperture_area_px": area,
        "background_pixels": int(annulus_values.size),
    }


def build_sensitivity_rows(
    candidates: list[dict[str, str]],
    layers: dict[tuple[str, str], ImageLayer],
    apertures: list[float],
    annuli: list[tuple[float, float]],
) -> list[dict[str, object]]:
    rows = []
    for cand in candidates:
        coord = SkyCoord(float(cand["ra"]) * u.deg, float(cand["dec"]) * u.deg)
        for filt in FILTERS:
            early = layers[(EARLY_OBS, filt)]
            late = layers[(LATE_OBS, filt)]
            for ap in apertures:
                for inner, outer in annuli:
                    early_m = measure(early, coord, ap, inner, outer)
                    late_m = measure(late, coord, ap, inner, outer)
                    status = "ok" if early_m["status"] == "ok" and late_m["status"] == "ok" else f"{early_m['status']}|{late_m['status']}"
                    row = {
                        "msa_id": cand["msa_id"],
                        "multiband_id": cand["multiband_id"],
                        "z_spec": cand["z_spec"],
                        "filter": filt,
                        "aperture_arcsec": ap,
                        "annulus_inner_factor": inner,
                        "annulus_outer_factor": outer,
                        "status": status,
                        "early_date": early.date_beg,
                        "late_date": late.date_beg,
                    }
                    if status == "ok":
                        f1 = float(early_m["net_flux"])
                        f2 = float(late_m["net_flux"])
                        e1 = float(early_m["net_flux_err"])
                        e2 = float(late_m["net_flux_err"])
                        diff = f2 - f1
                        diff_err = float(np.sqrt(e1**2 + e2**2))
                        ratio = f2 / f1 if f1 else float("nan")
                        observed_days = (parse_date(late.date_beg) - parse_date(early.date_beg)).total_seconds() / 86400.0
                        rest_days = observed_days / (1.0 + float(cand["z_spec"]))
                        row.update(
                            {
                                "early_net_flux": f1,
                                "early_net_flux_err": e1,
                                "late_net_flux": f2,
                                "late_net_flux_err": e2,
                                "flux_difference": diff,
                                "flux_difference_err": diff_err,
                                "flux_difference_snr": diff / diff_err if diff_err else float("nan"),
                                "late_over_early_flux_ratio": ratio,
                                "observed_epoch_delta_days": observed_days,
                                "rest_frame_epoch_delta_days": rest_days,
                            }
                        )
                    rows.append(row)
    return rows


def summarize(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    by_key: dict[tuple[str, str], list[dict[str, object]]] = {}
    for row in rows:
        if row["status"] == "ok":
            by_key.setdefault((str(row["msa_id"]), str(row["filter"])), []).append(row)

    out = []
    for (msa_id, filt), group in sorted(by_key.items(), key=lambda item: (int(item[0][0]), item[0][1])):
        snrs = np.array([float(row["flux_difference_snr"]) for row in group], dtype=float)
        ratios = np.array([float(row["late_over_early_flux_ratio"]) for row in group], dtype=float)
        z = str(group[0]["z_spec"])
        persistent_moderate = int(np.sum(np.abs(snrs) >= 3.0))
        persistent_strong = int(np.sum(np.abs(snrs) >= 5.0))
        same_sign_fraction = float(max(np.mean(snrs > 0), np.mean(snrs < 0)))
        out.append(
            {
                "msa_id": msa_id,
                "multiband_id": group[0]["multiband_id"],
                "z_spec": z,
                "filter": filt,
                "n_trials": len(group),
                "median_diff_snr": float(np.nanmedian(snrs)),
                "min_diff_snr": float(np.nanmin(snrs)),
                "max_diff_snr": float(np.nanmax(snrs)),
                "median_late_over_early_ratio": float(np.nanmedian(ratios)),
                "n_abs_snr_ge_3": persistent_moderate,
                "n_abs_snr_ge_5": persistent_strong,
                "same_sign_fraction": same_sign_fraction,
                "validation_read": validation_read(snrs, same_sign_fraction),
            }
        )
    out.sort(key=lambda row: abs(float(row["median_diff_snr"])), reverse=True)
    return out


def validation_read(snrs: np.ndarray, same_sign_fraction: float) -> str:
    median = float(np.nanmedian(snrs))
    n_ge3 = int(np.sum(np.abs(snrs) >= 3.0))
    if abs(median) >= 3.0 and same_sign_fraction >= 0.8 and n_ge3 >= max(3, snrs.size // 2):
        return "robust-moderate-change"
    if n_ge3 > 0 and same_sign_fraction >= 0.7:
        return "aperture-sensitive-change-flag"
    return "not-robust"


def normalize(data: np.ndarray) -> np.ndarray:
    finite = np.isfinite(data)
    if finite.sum() < 10:
        return np.zeros_like(data)
    vmin, vmax = PercentileInterval(99.0).get_limits(data[finite])
    if not np.isfinite(vmin) or not np.isfinite(vmax) or vmax <= vmin:
        return np.zeros_like(data)
    return np.asarray(ImageNormalize(vmin=vmin, vmax=vmax, stretch=AsinhStretch(0.08), clip=True)(data), dtype=float)


def background_subtracted_cutout(layer: ImageLayer, coord: SkyCoord, size_arcsec: float) -> np.ndarray:
    cutout = Cutout2D(layer.data, coord, u.Quantity((size_arcsec, size_arcsec), u.arcsec), wcs=layer.wcs, mode="strict", copy=True)
    data = np.asarray(cutout.data, dtype=float)
    border = np.concatenate([data[0, :], data[-1, :], data[:, 0], data[:, -1]])
    return data - float(np.nanmedian(border[np.isfinite(border)]))


def write_difference_panels(
    candidates: list[dict[str, str]],
    layers: dict[tuple[str, str], ImageLayer],
    outdir: Path,
    size_arcsec: float,
) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    for cand in candidates:
        coord = SkyCoord(float(cand["ra"]) * u.deg, float(cand["dec"]) * u.deg)
        for filt in FILTERS:
            try:
                early = background_subtracted_cutout(layers[(EARLY_OBS, filt)], coord, size_arcsec)
                late = background_subtracted_cutout(layers[(LATE_OBS, filt)], coord, size_arcsec)
            except Exception:
                continue
            shape = np.minimum(early.shape, late.shape)
            early = early[: shape[0], : shape[1]]
            late = late[: shape[0], : shape[1]]
            diff = late - early
            vmax = np.nanpercentile(np.abs(diff[np.isfinite(diff)]), 98.0)

            fig, axes = plt.subplots(1, 3, figsize=(11, 3.7), constrained_layout=True)
            axes[0].imshow(normalize(early), origin="lower", cmap="magma")
            axes[0].set_title(f"{EARLY_OBS} {filt}")
            axes[1].imshow(normalize(late), origin="lower", cmap="magma")
            axes[1].set_title(f"{LATE_OBS} {filt}")
            axes[2].imshow(diff, origin="lower", cmap="coolwarm", vmin=-vmax, vmax=vmax)
            axes[2].set_title("late - early")
            for ax in axes:
                ax.scatter([early.shape[1] / 2.0], [early.shape[0] / 2.0], marker="+", s=70, color="#38bdf8", linewidths=1.2)
                ax.set_xticks([])
                ax.set_yticks([])
            fig.suptitle(f"MSA {int(cand['msa_id'])} z={float(cand['z_spec']):.4f} approximate difference cutout", fontsize=11)
            fig.savefig(outdir / f"msa_{int(cand['msa_id']):06d}_{filt}_epoch_difference.png", dpi=150)
            plt.close(fig)


def write_plots(summary_rows: list[dict[str, object]], rows: list[dict[str, object]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    for summary in summary_rows:
        msa_id = str(summary["msa_id"])
        group = [row for row in rows if str(row["msa_id"]) == msa_id and row["status"] == "ok"]
        if not group:
            continue
        fig, ax = plt.subplots(figsize=(8.5, 4.6), constrained_layout=True)
        for filt in FILTERS:
            fg = [row for row in group if row["filter"] == filt]
            if not fg:
                continue
            apertures = np.array([float(row["aperture_arcsec"]) for row in fg])
            snrs = np.array([float(row["flux_difference_snr"]) for row in fg])
            ax.scatter(apertures, snrs, label=filt, alpha=0.8)
        ax.axhline(0, color="#64748b", linewidth=0.8)
        ax.axhline(3, color="#ca8a04", linewidth=0.8, linestyle="--")
        ax.axhline(-3, color="#ca8a04", linewidth=0.8, linestyle="--")
        ax.set_xlabel("Aperture radius (arcsec)")
        ax.set_ylabel("late - early flux difference SNR")
        ax.set_title(f"MSA {int(msa_id)} variability sensitivity")
        ax.grid(alpha=0.18)
        ax.legend(fontsize=8)
        fig.savefig(outdir / f"msa_{int(msa_id):06d}_variability_sensitivity.png", dpi=150)
        plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--msa-ids", default="110003,10025,100004")
    parser.add_argument("--followup", type=Path, default=Path("data/index/followup_targets.csv"))
    parser.add_argument("--image-dir", type=Path, default=Path("data/raw/proposal2756-images"))
    parser.add_argument("--out", type=Path, default=Path("data/index/variability_sensitivity.csv"))
    parser.add_argument("--summary-out", type=Path, default=Path("data/index/variability_sensitivity_summary.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/variability_validation"))
    args = parser.parse_args()

    layers = load_images(args.image_dir)
    candidates = read_candidates(args.followup, args.msa_ids)
    apertures = [0.12, 0.16, 0.20, 0.24, 0.30]
    annuli = [(1.5, 3.0), (1.8, 3.8), (2.5, 5.0)]
    rows = build_sensitivity_rows(candidates, layers, apertures, annuli)
    summary_rows = summarize(rows)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    with args.summary_out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    write_plots(summary_rows, rows, args.plot_dir)
    write_difference_panels(candidates, layers, args.plot_dir, size_arcsec=4.0)

    print(f"Wrote {args.out}")
    print(f"Wrote {args.summary_out}")
    print(f"Wrote plots in {args.plot_dir}")
    for row in summary_rows:
        print(
            f"MSA {int(row['msa_id']):6d} {row['filter']} median_snr={float(row['median_diff_snr']):6.2f} "
            f"range=[{float(row['min_diff_snr']):6.2f},{float(row['max_diff_snr']):6.2f}] "
            f"ratio={float(row['median_late_over_early_ratio']):6.3f} {row['validation_read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
