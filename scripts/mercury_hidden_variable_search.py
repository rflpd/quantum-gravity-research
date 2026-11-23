#!/usr/bin/env python3
"""Reverse-engineer hidden-variable scalings for the Mercury residual."""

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


def orbits_per_century(planet: dict[str, float | str]) -> float:
    return 36_525.0 / float(planet["period_days"])


def gr_arcsec_century(planet: dict[str, float | str]) -> float:
    a = float(planet["a_m"])
    e = float(planet["e"])
    delta_rad_orbit = 6.0 * math.pi * SOLAR_GM / (a * C**2 * (1.0 - e**2))
    return delta_rad_orbit * ARCSEC_PER_RADIAN * orbits_per_century(planet)


def variables(planet: dict[str, float | str]) -> dict[str, float]:
    a = float(planet["a_m"])
    e = float(planet["e"])
    epsilon = SOLAR_GM / (a * C**2)
    return {
        "orbits_per_century": orbits_per_century(planet),
        "relativistic_potential": epsilon,
        "orbital_speed_sq_over_c_sq": epsilon,
        "semi_latus_rectum_factor": 1.0 / (1.0 - e**2),
        "eccentricity": max(e, 1e-9),
        "eccentricity_sq": max(e * e, 1e-12),
    }


def target_values(observed_mercury: float) -> dict[str, float]:
    values = {str(planet["name"]): gr_arcsec_century(planet) for planet in PLANETS}
    values["Mercury"] = observed_mercury
    return values


def term_value(planet: dict[str, float | str], alpha: float, beta: float, gamma: float) -> float:
    vals = variables(planet)
    return (
        vals["orbits_per_century"]
        * vals["relativistic_potential"] ** alpha
        * vals["semi_latus_rectum_factor"] ** beta
        * vals["eccentricity"] ** gamma
    )


def build_rows(observed_mercury: float, step: float) -> list[dict[str, str]]:
    targets = target_values(observed_mercury)
    mercury = PLANETS[0]
    rows = []
    grid = np.arange(-2.0, 3.0 + 0.5 * step, step)
    gamma_grid = np.arange(0.0, 2.0 + 0.5 * step, step)

    for alpha in grid:
        for beta in grid:
            for gamma in gamma_grid:
                mercury_term = term_value(mercury, alpha, beta, gamma)
                if not np.isfinite(mercury_term) or mercury_term == 0:
                    continue
                amplitude = observed_mercury / mercury_term
                predictions = {}
                errors = []
                for planet in PLANETS:
                    name = str(planet["name"])
                    predicted = amplitude * term_value(planet, alpha, beta, gamma)
                    predictions[name] = predicted
                    if name != "Mercury":
                        errors.append(predicted - targets[name])
                rms = math.sqrt(float(np.mean(np.square(errors))))
                max_abs = max(abs(item) for item in errors)
                rows.append(
                    {
                        "alpha_relativistic_potential": f"{alpha:.6g}",
                        "beta_latus_rectum_factor": f"{beta:.6g}",
                        "gamma_eccentricity": f"{gamma:.6g}",
                        "fit_amplitude": f"{amplitude:.12g}",
                        "inner_planet_rms_error_arcsec_century": f"{rms:.8g}",
                        "inner_planet_max_abs_error_arcsec_century": f"{max_abs:.8g}",
                        "mercury_prediction": f"{predictions['Mercury']:.8g}",
                        "venus_prediction": f"{predictions['Venus']:.8g}",
                        "venus_target": f"{targets['Venus']:.8g}",
                        "earth_prediction": f"{predictions['Earth']:.8g}",
                        "earth_target": f"{targets['Earth']:.8g}",
                        "mars_prediction": f"{predictions['Mars']:.8g}",
                        "mars_target": f"{targets['Mars']:.8g}",
                        "read": "",
                    }
                )

    rows.sort(key=lambda row: float(row["inner_planet_rms_error_arcsec_century"]))
    for row in rows:
        alpha = float(row["alpha_relativistic_potential"])
        beta = float(row["beta_latus_rectum_factor"])
        gamma = float(row["gamma_eccentricity"])
        if abs(alpha - 1.0) < 1e-9 and abs(beta - 1.0) < 1e-9 and abs(gamma) < 1e-9:
            row["read"] = "GR-like hidden variable: potential times 1/(1-e^2), per orbit"
        elif float(row["inner_planet_rms_error_arcsec_century"]) < 0.05:
            row["read"] = "near-GR scaling candidate"
        else:
            row["read"] = "fits Mercury but strains controls"
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path, limit: int) -> None:
    selected = rows[:limit]
    labels = [
        f"a={row['alpha_relativistic_potential']}, b={row['beta_latus_rectum_factor']}, g={row['gamma_eccentricity']}"
        for row in selected
    ][::-1]
    values = [float(row["inner_planet_rms_error_arcsec_century"]) for row in selected][::-1]
    colors = ["#0f766e" if "GR-like" in row["read"] else "#64748b" for row in selected][::-1]
    fig, ax = plt.subplots(figsize=(10, max(4.8, 0.38 * len(selected))), constrained_layout=True)
    ax.barh(labels, values, color=colors)
    ax.set_xlabel("RMS error on Venus/Earth/Mars after fitting Mercury (arcsec / century)")
    ax.set_title("Hidden-Variable Search From Mercury")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--observed-mercury-arcsec-century", type=float, default=43.0)
    parser.add_argument("--step", type=float, default=0.25)
    parser.add_argument("--out", type=Path, default=Path("data/index/mercury_hidden_variable_search.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/mercury_hidden_variable_search/top_hidden_variable_scalings.png"))
    parser.add_argument("--plot-top", type=int, default=18)
    args = parser.parse_args()

    rows = build_rows(args.observed_mercury_arcsec_century, args.step)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot, args.plot_top)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    for row in rows[:12]:
        print(
            "alpha={alpha_relativistic_potential:>5} beta={beta_latus_rectum_factor:>5} "
            "gamma={gamma_eccentricity:>5} rms={inner_planet_rms_error_arcsec_century:>9} "
            "{read}".format(**row)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
