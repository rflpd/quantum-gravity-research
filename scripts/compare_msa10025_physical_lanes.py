#!/usr/bin/env python3
"""Compare simple physical lanes for MSA 10025's narrow-line ratios."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


LANES = [
    {
        "lane": "ordinary_star_forming_hii",
        "expected": {"o32": 1.5, "r23": 5.0, "o3hb": 3.0, "high_ion": 1.0},
        "sigma_dex": {"o32": 0.45, "r23": 0.35, "o3hb": 0.35, "high_ion": 0.45},
        "description": "ordinary metal-enriched star-forming H II regions",
    },
    {
        "lane": "low_metallicity_high_ionization_starburst",
        "expected": {"o32": 20.0, "r23": 12.0, "o3hb": 7.0, "high_ion": 2.0},
        "sigma_dex": {"o32": 0.45, "r23": 0.40, "o3hb": 0.35, "high_ion": 0.45},
        "description": "very young, low-metallicity, high-ionization starburst",
    },
    {
        "lane": "dense_gas_extreme_emitter",
        "expected": {"o32": 40.0, "r23": 22.0, "o3hb": 8.0, "high_ion": 2.0},
        "sigma_dex": {"o32": 0.35, "r23": 0.35, "o3hb": 0.30, "high_ion": 0.40},
        "description": "compact dense gas with very high ionization parameter",
    },
    {
        "lane": "young_smbh_dense_ionized_cocoon",
        "expected": {"o32": 45.0, "r23": 24.0, "o3hb": 8.0, "high_ion": 2.5},
        "sigma_dex": {"o32": 0.32, "r23": 0.32, "o3hb": 0.28, "high_ion": 0.45},
        "description": "young accreting black hole candidate embedded in dense ionized gas; requires follow-up, not a claim",
    },
    {
        "lane": "shock_feedback_enhanced",
        "expected": {"o32": 8.0, "r23": 10.0, "o3hb": 4.0, "high_ion": 4.0},
        "sigma_dex": {"o32": 0.55, "r23": 0.45, "o3hb": 0.45, "high_ion": 0.40},
        "description": "shock or feedback contribution with harder lines",
    },
    {
        "lane": "obscured_weak_xray_accretion",
        "expected": {"o32": 35.0, "r23": 18.0, "o3hb": 8.0, "high_ion": 5.0},
        "sigma_dex": {"o32": 0.45, "r23": 0.45, "o3hb": 0.35, "high_ion": 0.45},
        "description": "obscured or weak-X-ray accretion mixed with narrow-line gas",
    },
]


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value in ("", None):
            return default
        out = float(value)
        return out if np.isfinite(out) else default
    except Exception:
        return default


def log_distance(value: float, expected: float, sigma_dex: float) -> float:
    if value <= 0 or expected <= 0:
        return 4.0
    return ((math.log10(value) - math.log10(expected)) / sigma_dex) ** 2


def observation(row: dict[str, str]) -> dict[str, float]:
    return {
        "o32": as_float(row.get("o32_oiii_to_oii")),
        "r23": as_float(row.get("r23_oxygen_to_hbeta")),
        "o3hb": as_float(row.get("oiii5007_to_hbeta_model")),
        "high_ion": max(as_float(row.get("high_ionization_snr_max")), 1.0),
    }


def compare(target: dict[str, str]) -> list[dict[str, str]]:
    obs = observation(target)
    rows = []
    for lane in LANES:
        chi2_terms = {
            key: log_distance(obs[key], lane["expected"][key], lane["sigma_dex"][key])
            for key in obs
        }
        chi2 = sum(chi2_terms.values())
        score = math.exp(-0.5 * chi2)
        rows.append(
            {
                "target_name": target["target_name"],
                "redshift": target["redshift"],
                "lane": lane["lane"],
                "relative_likelihood": f"{score:.8g}",
                "chi2_like_distance": f"{chi2:.8g}",
                "o32_observed": f"{obs['o32']:.6g}",
                "o32_expected": f"{lane['expected']['o32']:.6g}",
                "r23_observed": f"{obs['r23']:.6g}",
                "r23_expected": f"{lane['expected']['r23']:.6g}",
                "o3hb_observed": f"{obs['o3hb']:.6g}",
                "o3hb_expected": f"{lane['expected']['o3hb']:.6g}",
                "high_ion_observed": f"{obs['high_ion']:.6g}",
                "high_ion_expected": f"{lane['expected']['high_ion']:.6g}",
                "dominant_mismatch": max(chi2_terms, key=chi2_terms.get),
                "description": lane["description"],
            }
        )
    total = sum(as_float(row["relative_likelihood"]) for row in rows)
    for row in rows:
        row["posterior_weight_crude"] = f"{as_float(row['relative_likelihood']) / total:.8g}" if total else "0"
    rows.sort(key=lambda row: float(row["posterior_weight_crude"]), reverse=True)
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path) -> None:
    names = [row["lane"] for row in rows][::-1]
    weights = [as_float(row["posterior_weight_crude"]) for row in rows][::-1]
    fig, ax = plt.subplots(figsize=(9.5, 4.8), constrained_layout=True)
    ax.barh(names, weights, color="#0f766e")
    ax.set_xlabel("Crude relative weight")
    ax.set_title("MSA 10025 Physical Lane Comparison")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--classifier", type=Path, default=Path("data/index/physical_line_classifier.csv"))
    parser.add_argument("--target", default="MSA 10025")
    parser.add_argument("--out", type=Path, default=Path("data/index/msa10025_physical_lane_comparison.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/msa10025_physical_lane_comparison/lane_weights.png"))
    args = parser.parse_args()

    target = {}
    for row in read_csv(args.classifier):
        if row.get("target_name") == args.target:
            target = row
            break
    if not target:
        raise SystemExit(f"target not found in classifier table: {args.target}")

    rows = compare(target)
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
            f"{row['lane']:>40} weight={float(row['posterior_weight_crude']):.3f} "
            f"mismatch={row['dominant_mismatch']} :: {row['description']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
