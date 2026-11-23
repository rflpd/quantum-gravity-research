#!/usr/bin/env python3
"""Reproduce Mercury's relativistic perihelion residual as a benchmark."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


ARCSEC_PER_RADIAN = 206_264.80624709636
SECONDS_PER_JULIAN_CENTURY = 36_525.0 * 86_400.0


def mercury_gr_precession(
    solar_gm_m3_s2: float,
    speed_of_light_m_s: float,
    semi_major_axis_m: float,
    eccentricity: float,
    orbital_period_days: float,
) -> dict[str, float]:
    """Return Mercury GR precession per orbit and per Julian century."""
    delta_rad_per_orbit = (
        6.0
        * math.pi
        * solar_gm_m3_s2
        / (semi_major_axis_m * speed_of_light_m_s**2 * (1.0 - eccentricity**2))
    )
    delta_arcsec_per_orbit = delta_rad_per_orbit * ARCSEC_PER_RADIAN
    orbits_per_century = 36_525.0 / orbital_period_days
    return {
        "delta_rad_per_orbit": delta_rad_per_orbit,
        "delta_arcsec_per_orbit": delta_arcsec_per_orbit,
        "orbits_per_century": orbits_per_century,
        "delta_arcsec_per_century": delta_arcsec_per_orbit * orbits_per_century,
    }


def write_csv(path: Path, row: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(row.keys()))
        writer.writeheader()
        writer.writerow(row)


def plot_result(out: Path, predicted: float, observed_residual: float) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    labels = ["unexplained residual", "GR prediction", "post-GR residual"]
    values = [observed_residual, predicted, observed_residual - predicted]
    colors = ["#64748b", "#0f766e", "#b91c1c"]
    fig, ax = plt.subplots(figsize=(8.5, 4.8), constrained_layout=True)
    ax.bar(labels, values, color=colors)
    ax.axhline(0.0, color="#111827", linewidth=0.8)
    ax.set_ylabel("perihelion precession (arcsec / century)")
    ax.set_title("Mercury residual benchmark")
    for idx, value in enumerate(values):
        ax.text(idx, value + (1.2 if value >= 0 else -1.8), f"{value:.3f}", ha="center", va="bottom" if value >= 0 else "top")
    fig.savefig(out, dpi=150)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data/index/mercury_precession_benchmark.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/mercury_precession_benchmark/mercury_residual.png"))
    parser.add_argument("--observed-anomalous-arcsec-century", type=float, default=43.0)
    args = parser.parse_args()

    # Standard constants/orbital elements sufficient for this benchmark.
    solar_gm = 1.32712440018e20
    speed_of_light = 299_792_458.0
    semi_major_axis = 57_909_050_000.0
    eccentricity = 0.205630
    orbital_period_days = 87.9691

    result = mercury_gr_precession(solar_gm, speed_of_light, semi_major_axis, eccentricity, orbital_period_days)
    prediction = result["delta_arcsec_per_century"]
    observed = args.observed_anomalous_arcsec_century
    residual = observed - prediction
    fractional_error = residual / observed if observed else float("nan")
    bridge_score = max(0.0, 1.0 - abs(fractional_error))

    row = {
        "benchmark": "Mercury perihelion precession",
        "semi_major_axis_m": f"{semi_major_axis:.8g}",
        "eccentricity": f"{eccentricity:.8g}",
        "orbital_period_days": f"{orbital_period_days:.8g}",
        "solar_gm_m3_s2": f"{solar_gm:.12g}",
        "speed_of_light_m_s": f"{speed_of_light:.8g}",
        "observed_anomalous_arcsec_per_century": f"{observed:.8g}",
        "gr_predicted_arcsec_per_orbit": f"{result['delta_arcsec_per_orbit']:.8g}",
        "orbits_per_century": f"{result['orbits_per_century']:.8g}",
        "gr_predicted_arcsec_per_century": f"{prediction:.8g}",
        "post_gr_residual_arcsec_per_century": f"{residual:.8g}",
        "fractional_residual_vs_observed": f"{fractional_error:.8g}",
        "benchmark_recovery_score": f"{bridge_score:.8g}",
        "interpretation": "GR recovers Mercury's anomalous residual; use as residual-hunting calibration",
    }
    write_csv(args.out, row)
    plot_result(args.plot, prediction, observed)

    print(f"wrote {args.out}")
    print(f"wrote {args.plot}")
    print(f"GR prediction: {prediction:.3f} arcsec/century")
    print(f"Observed anomalous residual benchmark: {observed:.3f} arcsec/century")
    print(f"Post-GR residual against rounded benchmark: {residual:+.3f} arcsec/century")
    print(f"Benchmark recovery score: {bridge_score:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
