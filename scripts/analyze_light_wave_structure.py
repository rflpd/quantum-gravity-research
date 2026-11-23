#!/usr/bin/env python3
"""Analyze wavelength-domain light structure in JWST x1d spectra."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle


def load_spectrum(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with fits.open(path, memmap=True) as hdul:
        data = hdul["EXTRACT1D"].data
        wave = np.asarray(data["WAVELENGTH"], dtype=float)
        flux = np.asarray(data["FLUX"], dtype=float)
        err_name = "FLUX_ERROR" if "FLUX_ERROR" in data.names else "ERROR"
        err = np.asarray(data[err_name], dtype=float)
    good = np.isfinite(wave) & np.isfinite(flux) & np.isfinite(err) & (err > 0)
    wave, flux, err = wave[good], flux[good], err[good]
    order = np.argsort(wave)
    return wave[order], flux[order], err[order]


def moving_quantile(values: np.ndarray, width: int, quantile: float) -> np.ndarray:
    if width % 2 == 0:
        width += 1
    half = width // 2
    out = np.empty_like(values, dtype=float)
    for idx in range(values.size):
        lo = max(0, idx - half)
        hi = min(values.size, idx + half + 1)
        out[idx] = np.nanquantile(values[lo:hi], quantile)
    return out


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 3:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    return float(1.4826 * mad)


def interpolate_uniform(x: np.ndarray, y: np.ndarray, n: int = 900) -> tuple[np.ndarray, np.ndarray]:
    grid = np.linspace(float(np.nanmin(x)), float(np.nanmax(x)), n)
    interp = np.interp(grid, x, y)
    return grid, interp


def autocorrelation_period(grid: np.ndarray, residual: np.ndarray) -> tuple[float, float]:
    centered = residual - np.nanmean(residual)
    corr = np.correlate(centered, centered, mode="full")
    corr = corr[corr.size // 2 :]
    if corr[0] != 0:
        corr = corr / corr[0]
    spacing = float(np.nanmedian(np.diff(grid)))
    lags = np.arange(corr.size) * spacing
    mask = (lags > 0.015) & (lags < 0.35)
    if mask.sum() == 0:
        return float("nan"), float("nan")
    idx = int(np.nanargmax(corr[mask]))
    return float(lags[mask][idx]), float(corr[mask][idx])


def periodogram_period(grid: np.ndarray, residual: np.ndarray, err_level: float) -> tuple[float, float]:
    centered = residual - np.nanmedian(residual)
    min_period = 0.018
    max_period = 0.45
    frequency = np.linspace(1.0 / max_period, 1.0 / min_period, 2500)
    dy = np.full_like(centered, max(err_level, np.nanstd(centered) * 0.25, 1e-30))
    power = LombScargle(grid, centered, dy).power(frequency)
    idx = int(np.nanargmax(power))
    return float(1.0 / frequency[idx]), float(power[idx])


def peak_summary(wave_rest: np.ndarray, residual_snr: np.ndarray) -> tuple[int, float, str]:
    threshold = 5.0
    peaks = []
    for idx in range(1, residual_snr.size - 1):
        if residual_snr[idx] >= threshold and residual_snr[idx] >= residual_snr[idx - 1] and residual_snr[idx] >= residual_snr[idx + 1]:
            peaks.append((float(residual_snr[idx]), float(wave_rest[idx])))
    peaks.sort(reverse=True)
    top = ";".join(f"{wave:.5f}:{snr:.1f}" for snr, wave in peaks[:8])
    strongest = peaks[0][0] if peaks else float("nan")
    return len(peaks), strongest, top


def analyze_one(item: dict[str, str], outdir: Path, make_plot: bool) -> dict[str, str]:
    msa_id = str(int(item["msa_id"]))
    z = float(item["z_spec"])
    path = Path(item["local_path"])
    wave_obs, flux, err = load_spectrum(path)
    wave_rest = wave_obs / (1.0 + z)

    continuum = moving_quantile(flux, width=41, quantile=0.35)
    residual = flux - continuum
    sigma = robust_sigma(residual)
    if not np.isfinite(sigma) or sigma <= 0:
        sigma = float(np.nanmedian(err))
    residual_snr = residual / np.maximum(err, sigma * 0.1)

    grid, residual_grid = interpolate_uniform(wave_rest, residual / max(sigma, 1e-30))
    ac_period, ac_strength = autocorrelation_period(grid, residual_grid)
    pg_period, pg_power = periodogram_period(grid, residual_grid, 1.0)
    n_peaks, strongest_peak_snr, top_peaks = peak_summary(wave_rest, residual_snr)

    plot_path = outdir / f"msa_{int(msa_id):06d}_light_wave_structure.png"
    if make_plot:
        plot_one(
            wave_rest,
            flux,
            continuum,
            residual_snr,
            grid,
            residual_grid,
            msa_id,
            z,
            ac_period,
            ac_strength,
            pg_period,
            pg_power,
            plot_path,
        )

    return {
        "msa_id": msa_id,
        "multiband_id": item["multiband_id"],
        "z_spec": f"{z:.6f}",
        "spectrum": str(path),
        "rest_wave_min_um": f"{float(np.nanmin(wave_rest)):.6f}",
        "rest_wave_max_um": f"{float(np.nanmax(wave_rest)):.6f}",
        "residual_robust_sigma": f"{sigma:.6g}",
        "n_residual_peaks_snr_gt_5": str(n_peaks),
        "strongest_residual_peak_snr": f"{strongest_peak_snr:.6g}",
        "top_rest_peaks_um_snr": top_peaks,
        "autocorr_best_rest_period_um": f"{ac_period:.6g}",
        "autocorr_strength": f"{ac_strength:.6g}",
        "periodogram_best_rest_period_um": f"{pg_period:.6g}",
        "periodogram_power": f"{pg_power:.6g}",
        "plot_path": str(plot_path) if make_plot else "",
        "interpretation": interpret(n_peaks, strongest_peak_snr, ac_strength, pg_power),
    }


def interpret(n_peaks: int, strongest_peak_snr: float, ac_strength: float, pg_power: float) -> str:
    tags = []
    if n_peaks >= 2 and np.isfinite(strongest_peak_snr) and strongest_peak_snr >= 8:
        tags.append("line-dominated-wave-structure")
    if np.isfinite(ac_strength) and ac_strength >= 0.35 and np.isfinite(pg_power) and pg_power >= 0.2:
        tags.append("possible-broad-residual-periodicity")
    if not tags:
        tags.append("weak-or-no-coherent-residual-wave")
    return ";".join(tags)


def plot_one(
    wave_rest: np.ndarray,
    flux: np.ndarray,
    continuum: np.ndarray,
    residual_snr: np.ndarray,
    grid: np.ndarray,
    residual_grid: np.ndarray,
    msa_id: str,
    z: float,
    ac_period: float,
    ac_strength: float,
    pg_period: float,
    pg_power: float,
    out: Path,
) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(11, 8), constrained_layout=True, sharex=False)
    axes[0].plot(wave_rest, flux, color="#334155", linewidth=0.7, label="flux")
    axes[0].plot(wave_rest, continuum, color="#dc2626", linewidth=1.1, label="smoothed continuum")
    axes[0].set_title(f"MSA {int(msa_id)} z={z:.4f}: rest-frame light-wave structure")
    axes[0].set_ylabel("Flux")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.18)

    axes[1].plot(wave_rest, residual_snr, color="#0f766e", linewidth=0.8)
    axes[1].axhline(5.0, color="#ca8a04", linewidth=0.8, linestyle="--")
    axes[1].axhline(0.0, color="#64748b", linewidth=0.7)
    axes[1].set_ylabel("Residual SNR")
    axes[1].grid(alpha=0.18)

    axes[2].plot(grid, residual_grid, color="#4f46e5", linewidth=0.8)
    axes[2].set_xlabel("Rest-frame wavelength (um)")
    axes[2].set_ylabel("Uniform residual")
    axes[2].set_title(
        f"autocorr period ~{ac_period:.4g} um strength {ac_strength:.2f}; "
        f"periodogram ~{pg_period:.4g} um power {pg_power:.2f}",
        fontsize=10,
    )
    axes[2].grid(alpha=0.18)

    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=150)
    plt.close(fig)


def read_manifest(path: Path, msa_ids: str) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if msa_ids.lower() == "all":
        return rows
    wanted = {str(int(part.strip())) for part in msa_ids.split(",")}
    return [row for row in rows if str(int(row["msa_id"])) in wanted]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--msa-id", default="10025,110003")
    parser.add_argument("--manifest", type=Path, default=Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/light_wave_structure.csv"))
    parser.add_argument("--plot-dir", type=Path, default=Path("data/derived/light_wave_structure"))
    parser.add_argument("--workers", type=int, default=1, help="Parallel workers for no-plot spectral structure measurement.")
    parser.add_argument("--no-plots", action="store_true", help="Skip plot generation for fast bulk sweeps.")
    args = parser.parse_args()

    items = read_manifest(args.manifest, args.msa_id)
    if args.workers > 1 and args.no_plots:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            rows = list(executor.map(lambda item: analyze_one(item, args.plot_dir, False), items))
    else:
        rows = [analyze_one(item, args.plot_dir, not args.no_plots) for item in items]
    rows.sort(key=lambda row: float(row["strongest_residual_peak_snr"]), reverse=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {args.out}")
    for row in rows:
        print(
            f"MSA {row['msa_id']:>6} peaks>5={row['n_residual_peaks_snr_gt_5']:>2} "
            f"strongest={float(row['strongest_residual_peak_snr']):6.1f} "
            f"period={float(row['periodogram_best_rest_period_um']):.4f}um "
            f"{row['interpretation']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
