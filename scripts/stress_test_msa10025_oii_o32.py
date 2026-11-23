#!/usr/bin/env python3
"""Stress-test MSA 10025's O II-driven O32 ratio."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


LINES = {
    "OII_3727": 0.3727,
    "H_beta": 0.4861,
    "OIII_4959": 0.4959,
    "OIII_5007": 0.5007,
}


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


def robust_sigma(values: np.ndarray) -> float:
    finite = values[np.isfinite(values)]
    if finite.size < 5:
        return float("nan")
    med = np.nanmedian(finite)
    mad = np.nanmedian(np.abs(finite - med))
    return float(1.4826 * mad) if mad > 0 else float(np.nanstd(finite))


def line_measure(
    wave: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
    observed_um: float,
    window_um: float,
    side_inner: float,
    side_outer: float,
) -> dict[str, float]:
    distance = np.abs(wave - observed_um)
    line_mask = distance <= window_um
    side_mask = (distance > side_inner * window_um) & (distance <= side_outer * window_um)
    if int(line_mask.sum()) < 2 or int(side_mask.sum()) < 4:
        return {"flux": 0.0, "snr": 0.0, "peak_snr": 0.0, "n": float(line_mask.sum())}
    baseline = float(np.nanmedian(flux[side_mask]))
    excess = flux[line_mask] - baseline
    integrated = float(np.trapezoid(excess, wave[line_mask]))
    noise_density = robust_sigma((flux[side_mask] - baseline) / err[side_mask])
    local_snr = excess / err[line_mask]
    peak_snr = float(np.nanmax(local_snr))
    quadrature_snr = float(np.nansum(excess / err[line_mask]) / np.sqrt(max(int(line_mask.sum()), 1)))
    snr = max(peak_snr, quadrature_snr if np.isfinite(quadrature_snr) else 0.0)
    if np.isfinite(noise_density) and noise_density > 2.5:
        snr /= noise_density / 2.5
    return {"flux": max(0.0, integrated), "snr": snr, "peak_snr": peak_snr, "n": float(line_mask.sum())}


def safe_ratio(num: float, den: float) -> float:
    return num / den if den > 0 else 0.0


def stress_rows(args: argparse.Namespace) -> list[dict[str, str]]:
    wave, flux, err = load_spectrum(args.spectrum)
    rows = []
    for window in np.linspace(args.min_window_um, args.max_window_um, args.window_steps):
        for min_snr in args.min_snr_values:
            measures = {}
            for line, rest_um in LINES.items():
                observed = rest_um * (1.0 + args.z)
                if observed < float(wave.min()) or observed > float(wave.max()):
                    measures[line] = {"flux": 0.0, "snr": 0.0, "peak_snr": 0.0, "n": 0.0}
                else:
                    measures[line] = line_measure(wave, flux, err, observed, window, args.side_inner, args.side_outer)
            usable = {line: value["flux"] if value["snr"] >= min_snr else 0.0 for line, value in measures.items()}
            oiii = usable["OIII_4959"] + usable["OIII_5007"]
            oii = usable["OII_3727"]
            hbeta = usable["H_beta"]
            o32 = safe_ratio(oiii, oii)
            r23 = safe_ratio(oii + oiii, hbeta)
            o3hb = safe_ratio(usable["OIII_5007"], hbeta)
            if oii == 0 and oiii > 0:
                o32_read = "lower-limit-extreme-o32"
            elif o32 >= 20:
                o32_read = "extreme-o32-survives"
            elif o32 >= 10:
                o32_read = "high-o32-survives"
            elif o32 > 0:
                o32_read = "o32-not-extreme"
            else:
                o32_read = "insufficient-o32"
            rows.append(
                {
                    "target_name": args.target_name,
                    "z": f"{args.z:.6f}",
                    "window_um": f"{window:.6f}",
                    "min_snr_threshold": f"{min_snr:.3f}",
                    "oii_flux_used": f"{oii:.8g}",
                    "oii_snr": f"{measures['OII_3727']['snr']:.6g}",
                    "hbeta_flux_used": f"{hbeta:.8g}",
                    "hbeta_snr": f"{measures['H_beta']['snr']:.6g}",
                    "oiii4959_flux_used": f"{usable['OIII_4959']:.8g}",
                    "oiii4959_snr": f"{measures['OIII_4959']['snr']:.6g}",
                    "oiii5007_flux_used": f"{usable['OIII_5007']:.8g}",
                    "oiii5007_snr": f"{measures['OIII_5007']['snr']:.6g}",
                    "o32": f"{o32:.6g}" if o32 else "",
                    "r23": f"{r23:.6g}" if r23 else "",
                    "oiii5007_hbeta": f"{o3hb:.6g}" if o3hb else "",
                    "o32_read": o32_read,
                }
            )
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path) -> None:
    fig, ax = plt.subplots(figsize=(9.5, 4.8), constrained_layout=True)
    thresholds = sorted({float(row["min_snr_threshold"]) for row in rows})
    for threshold in thresholds:
        selected = [row for row in rows if float(row["min_snr_threshold"]) == threshold]
        x = [float(row["window_um"]) for row in selected]
        y = [min(float(row["o32"]) if row["o32"] else 100.0, 100.0) for row in selected]
        ax.plot(x, y, marker="o", linewidth=1.2, label=f"min SNR {threshold:g}")
    ax.axhline(10, color="#64748b", linestyle="--", linewidth=1, label="high O32")
    ax.axhline(20, color="#dc2626", linestyle="--", linewidth=1, label="extreme O32")
    ax.set_xlabel("line half-window (um)")
    ax.set_ylabel("O32, capped at 100")
    ax.set_title("MSA 10025 O32 Robustness Sweep")
    ax.grid(alpha=0.2)
    ax.legend(fontsize=8)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-name", default="MSA 10025")
    parser.add_argument("--z", type=float, default=7.882)
    parser.add_argument("--spectrum", type=Path, default=Path("data/raw/msa10025-spectrum-products/jw02756-o001_s000010025_nirspec_clear-prism_x1d.fits"))
    parser.add_argument("--out", type=Path, default=Path("data/index/msa10025_oii_o32_stress_test.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/msa10025_oii_o32_stress_test/o32_robustness.png"))
    parser.add_argument("--min-window-um", type=float, default=0.035)
    parser.add_argument("--max-window-um", type=float, default=0.095)
    parser.add_argument("--window-steps", type=int, default=13)
    parser.add_argument("--min-snr-values", type=float, nargs="+", default=[1.5, 2.0, 2.5, 3.0])
    parser.add_argument("--side-inner", type=float, default=1.5)
    parser.add_argument("--side-outer", type=float, default=4.0)
    args = parser.parse_args()

    rows = stress_rows(args)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot)

    survived = [row for row in rows if row["o32_read"] in {"extreme-o32-survives", "lower-limit-extreme-o32"}]
    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    print(f"extreme/lower-limit O32 rows: {len(survived)} / {len(rows)}")
    for row in rows[:8]:
        print(
            f"window={float(row['window_um']):.3f} minsnr={float(row['min_snr_threshold']):.1f} "
            f"OII_snr={float(row['oii_snr']):.2f} O32={row['o32'] or 'lower-limit'} {row['o32_read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
