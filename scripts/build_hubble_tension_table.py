#!/usr/bin/env python3
"""Build a compact H0 tension table from documented benchmark measurements."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


MEASUREMENTS = [
    {
        "measurement_id": "planck2018_lcdm",
        "method": "early_universe_cmb",
        "probe": "Planck CMB anisotropies under base LCDM",
        "redshift_regime": "early",
        "H0_km_s_Mpc": 67.4,
        "H0_sigma": 0.5,
        "depends_on_LCDM": "yes",
        "main_systematics": "CMB modelling; LCDM inference; lensing amplitude anomaly",
        "source_url": "https://arxiv.org/abs/1807.06209",
        "download_status": "summary-recorded",
    },
    {
        "measurement_id": "shoes_jwst_hst_2026",
        "method": "local_distance_ladder",
        "probe": "Cepheid-calibrated Type Ia supernovae with JWST/HST cross-check",
        "redshift_regime": "late",
        "H0_km_s_Mpc": 73.49,
        "H0_sigma": 0.93,
        "depends_on_LCDM": "no",
        "main_systematics": "Cepheid calibration; SN Ia calibration; crowding/blending; photometric zeropoints",
        "source_url": "https://www.researchgate.net/publication/396672060_The_Perfect_Host_JWST_Cepheid_Observations_in_a_Background-free_Type_Ia_Supernova_Host_Confirm_No_Bias_in_Hubble-constant_Measurements",
        "download_status": "summary-recorded; replace with primary table when fetched",
    },
    {
        "measurement_id": "h0licow_timedelay",
        "method": "strong_lens_time_delays",
        "probe": "H0LiCOW time-delay lenses",
        "redshift_regime": "late",
        "H0_km_s_Mpc": 73.3,
        "H0_sigma": 1.75,
        "depends_on_LCDM": "weak",
        "main_systematics": "lens mass modelling; mass-sheet degeneracy; line-of-sight structure",
        "source_url": "https://shsuyu.github.io/",
        "download_status": "summary-recorded",
    },
    {
        "measurement_id": "tdcosmo_hierarchical_2020",
        "method": "strong_lens_time_delays",
        "probe": "TDCOSMO hierarchical lens modelling",
        "redshift_regime": "late",
        "H0_km_s_Mpc": 67.4,
        "H0_sigma": 3.65,
        "depends_on_LCDM": "weak",
        "main_systematics": "lens population priors; mass-profile assumptions; stellar kinematics",
        "source_url": "https://ui.adsabs.harvard.edu/abs/2020A%26A...643A.165B/abstract",
        "download_status": "summary-recorded",
    },
    {
        "measurement_id": "desi_bao_lcdm",
        "method": "bao",
        "probe": "DESI BAO plus model inference",
        "redshift_regime": "intermediate",
        "H0_km_s_Mpc": 67.5,
        "H0_sigma": 1.0,
        "depends_on_LCDM": "yes",
        "main_systematics": "BAO reconstruction; sound-horizon calibration; model combination",
        "source_url": "https://data.desi.lbl.gov/",
        "download_status": "placeholder-summary; replace with exact DR2 likelihood",
    },
]


def tension(row: dict[str, object], anchor: dict[str, object]) -> tuple[float, float, float]:
    delta = float(row["H0_km_s_Mpc"]) - float(anchor["H0_km_s_Mpc"])
    sigma = math.sqrt(float(row["H0_sigma"]) ** 2 + float(anchor["H0_sigma"]) ** 2)
    return delta, sigma, delta / sigma if sigma else 0.0


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def plot(rows: list[dict[str, object]], out: Path) -> None:
    labels = [str(row["measurement_id"]) for row in rows][::-1]
    values = [float(row["H0_km_s_Mpc"]) for row in rows][::-1]
    errors = [float(row["H0_sigma"]) for row in rows][::-1]
    colors = ["#1d4ed8" if row["redshift_regime"] == "early" else "#b91c1c" for row in rows][::-1]
    fig, ax = plt.subplots(figsize=(10, 4.8), constrained_layout=True)
    ax.barh(labels, values, xerr=errors, color=colors, alpha=0.88)
    ax.set_xlabel("H0 (km/s/Mpc)")
    ax.set_title("Compact Hubble-Tension Measurement Ledger")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data/index/hubble_tension_measurements.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/hubble_tension/h0_measurements.png"))
    args = parser.parse_args()

    anchor = MEASUREMENTS[0]
    rows = []
    for item in MEASUREMENTS:
        delta, sigma, tsig = tension(item, anchor)
        row = dict(item)
        row["delta_H0_vs_planck"] = f"{delta:.6g}"
        row["combined_sigma_vs_planck"] = f"{sigma:.6g}"
        row["tension_sigma_vs_planck"] = f"{tsig:.6g}"
        rows.append(row)

    write_csv(args.out, rows)
    plot(rows, args.plot)
    print(f"wrote {args.out}")
    print(f"wrote {args.plot}")
    for row in rows:
        print(
            f"{row['measurement_id']:>28} H0={float(row['H0_km_s_Mpc']):5.2f} +/- {float(row['H0_sigma']):4.2f} "
            f"tension_vs_planck={float(row['tension_sigma_vs_planck']):5.2f} sigma"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
