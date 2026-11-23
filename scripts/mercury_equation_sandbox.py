#!/usr/bin/env python3
"""Try simple perihelion-correction ansatzes against the Mercury benchmark."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


ARCSEC_PER_RADIAN = 206_264.80624709636
SOLAR_GM = 1.32712440018e20
C = 299_792_458.0


PLANETS = [
    {"name": "Mercury", "a_m": 57_909_050_000.0, "e": 0.205630, "period_days": 87.9691},
    {"name": "Venus", "a_m": 108_208_000_000.0, "e": 0.006772, "period_days": 224.701},
    {"name": "Earth", "a_m": 149_597_870_700.0, "e": 0.0167086, "period_days": 365.256},
    {"name": "Mars", "a_m": 227_939_200_000.0, "e": 0.0934, "period_days": 686.980},
]


def orbits_per_century(period_days: float) -> float:
    return 36_525.0 / period_days


def gr_arcsec_century(planet: dict[str, float | str]) -> float:
    a = float(planet["a_m"])
    e = float(planet["e"])
    delta_rad_orbit = 6.0 * math.pi * SOLAR_GM / (a * C**2 * (1.0 - e**2))
    return delta_rad_orbit * ARCSEC_PER_RADIAN * orbits_per_century(float(planet["period_days"]))


def features(planet: dict[str, float | str]) -> dict[str, float]:
    a = float(planet["a_m"])
    e = float(planet["e"])
    p = float(planet["period_days"])
    n = orbits_per_century(p)
    mercury_a = float(PLANETS[0]["a_m"])
    return {
        "constant_per_century": 1.0,
        "constant_per_orbit": n,
        "inverse_a_per_orbit": n * (mercury_a / a),
        "inverse_a2_per_orbit": n * (mercury_a / a) ** 2,
        "gr_like": n * (mercury_a / (a * (1.0 - e**2))),
        "eccentricity_enhanced": n * (mercury_a / (a * (1.0 - e**2) ** 2)),
        "sqrt_inverse_a": n * math.sqrt(mercury_a / a),
    }


def fit_to_mercury(feature_name: str, mercury_residual: float) -> float:
    f_mercury = features(PLANETS[0])[feature_name]
    return mercury_residual / f_mercury


def build_rows(observed_mercury: float) -> list[dict[str, str]]:
    gr_by_planet = {str(planet["name"]): gr_arcsec_century(planet) for planet in PLANETS}
    rows = []
    for feature_name in features(PLANETS[0]).keys():
        amplitude = fit_to_mercury(feature_name, observed_mercury)
        residuals = []
        predictions = {}
        for planet in PLANETS:
            name = str(planet["name"])
            predicted = amplitude * features(planet)[feature_name]
            predictions[name] = predicted
            if name != "Mercury":
                residuals.append(predicted - gr_by_planet[name])
        rms = math.sqrt(float(np.mean(np.square(residuals)))) if residuals else 0.0
        mercury_error = predictions["Mercury"] - gr_by_planet["Mercury"]
        rows.append(
            {
                "ansatz": feature_name,
                "fit_amplitude": f"{amplitude:.12g}",
                "mercury_prediction_arcsec_century": f"{predictions['Mercury']:.8g}",
                "mercury_gr_arcsec_century": f"{gr_by_planet['Mercury']:.8g}",
                "mercury_minus_gr_arcsec_century": f"{mercury_error:.8g}",
                "venus_prediction_arcsec_century": f"{predictions['Venus']:.8g}",
                "venus_gr_arcsec_century": f"{gr_by_planet['Venus']:.8g}",
                "earth_prediction_arcsec_century": f"{predictions['Earth']:.8g}",
                "earth_gr_arcsec_century": f"{gr_by_planet['Earth']:.8g}",
                "mars_prediction_arcsec_century": f"{predictions['Mars']:.8g}",
                "mars_gr_arcsec_century": f"{gr_by_planet['Mars']:.8g}",
                "inner_planet_rms_error_vs_gr": f"{rms:.8g}",
                "read": "best_scaling" if feature_name == "gr_like" else "guess_scaling_test",
            }
        )
    rows.sort(key=lambda row: float(row["inner_planet_rms_error_vs_gr"]))
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path) -> None:
    names = [row["ansatz"] for row in rows][::-1]
    rms = [float(row["inner_planet_rms_error_vs_gr"]) for row in rows][::-1]
    colors = ["#0f766e" if name == "gr_like" else "#64748b" for name in names]
    fig, ax = plt.subplots(figsize=(9.5, 4.8), constrained_layout=True)
    ax.barh(names, rms, color=colors)
    ax.set_xlabel("RMS error against GR for Venus/Earth/Mars (arcsec / century)")
    ax.set_title("Mercury-Fit Equation Guess Sandbox")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--observed-mercury-arcsec-century", type=float, default=43.0)
    parser.add_argument("--out", type=Path, default=Path("data/index/mercury_equation_sandbox.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/mercury_equation_sandbox/equation_guess_scalings.png"))
    args = parser.parse_args()

    rows = build_rows(args.observed_mercury_arcsec_century)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot)

    print(f"wrote {args.out}")
    print(f"wrote {args.plot}")
    for row in rows:
        print(
            f"{row['ansatz']:>24} rms={float(row['inner_planet_rms_error_vs_gr']):7.3f} "
            f"Venus={float(row['venus_prediction_arcsec_century']):6.2f}/{float(row['venus_gr_arcsec_century']):5.2f} "
            f"Earth={float(row['earth_prediction_arcsec_century']):6.2f}/{float(row['earth_gr_arcsec_century']):5.2f} "
            f"Mars={float(row['mars_prediction_arcsec_century']):6.2f}/{float(row['mars_gr_arcsec_century']):5.2f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
