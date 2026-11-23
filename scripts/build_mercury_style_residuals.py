#!/usr/bin/env python3
"""Build a Mercury-style residual table for bridge-pressure candidates."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


FEATURES = [
    "redshift_score",
    "ir_color_score",
    "compact_core_score",
    "line_evidence_score",
    "spectral_residual_score",
    "variability_score",
    "xray_excess_score",
    "external_anchor_score",
    "abs_phase_curl_proxy",
]

FEATURE_WEIGHTS = {
    "redshift_score": 0.95,
    "ir_color_score": 0.85,
    "compact_core_score": 0.8,
    "line_evidence_score": 1.0,
    "spectral_residual_score": 0.75,
    "variability_score": 0.5,
    "xray_excess_score": 1.25,
    "external_anchor_score": 1.3,
    "abs_phase_curl_proxy": 0.35,
}

NON_BH_MODELS = [
    "ordinary_star_forming",
    "dusty_compact_growth",
    "feedback_line_dominated",
    "frontier_red_assembly",
    "artifact_or_confusion",
]

BH_MODELS = [
    "accreting_black_hole",
    "externally_anchored_black_hole",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def read_trace_evidence(path: Path) -> dict[str, dict[str, str]]:
    return {row["target_name"]: row for row in read_csv(path) if row.get("target_name")}


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value in (None, ""):
            return default
        out = float(value)
        return out if math.isfinite(out) else default
    except Exception:
        return default


def feature_value(row: dict[str, str], feature: str) -> float:
    return as_float(row.get(feature), 0.0)


def model_distance(row: dict[str, str], model: str) -> float:
    return as_float(row.get(f"{model}_distance"), 1.0)


def model_score(row: dict[str, str], model: str) -> float:
    return as_float(row.get(f"{model}_score"), 0.0)


def best_model(row: dict[str, str], models: list[str]) -> str:
    return min(models, key=lambda model: model_distance(row, model))


def unexplained_features(row: dict[str, str], ordinary_model: str) -> tuple[str, float]:
    contributions = []
    # Distances are already computed against fixed templates in
    # fit_candidate_physical_states.py. Here we record which observed features
    # are most responsible for the remaining mismatch by comparing each feature
    # with the model-specific distance contribution proxy available in scores.
    for feature in FEATURES:
        value = feature_value(row, feature)
        weight = FEATURE_WEIGHTS[feature]
        if ordinary_model == "ordinary_star_forming":
            expected = {
                "redshift_score": 0.15,
                "ir_color_score": 0.2,
                "compact_core_score": 0.25,
                "line_evidence_score": 0.45,
                "spectral_residual_score": 0.2,
                "variability_score": 0.05,
                "xray_excess_score": 0.0,
                "external_anchor_score": 0.0,
                "abs_phase_curl_proxy": 0.1,
            }[feature]
        elif ordinary_model == "dusty_compact_growth":
            expected = {
                "redshift_score": 0.5,
                "ir_color_score": 0.9,
                "compact_core_score": 0.7,
                "line_evidence_score": 0.35,
                "spectral_residual_score": 0.25,
                "variability_score": 0.05,
                "xray_excess_score": 0.05,
                "external_anchor_score": 0.0,
                "abs_phase_curl_proxy": 0.25,
            }[feature]
        elif ordinary_model == "feedback_line_dominated":
            expected = {
                "redshift_score": 0.2,
                "ir_color_score": 0.45,
                "compact_core_score": 0.55,
                "line_evidence_score": 0.95,
                "spectral_residual_score": 0.85,
                "variability_score": 0.15,
                "xray_excess_score": 0.05,
                "external_anchor_score": 0.0,
                "abs_phase_curl_proxy": 0.2,
            }[feature]
        elif ordinary_model == "frontier_red_assembly":
            expected = {
                "redshift_score": 0.9,
                "ir_color_score": 0.9,
                "compact_core_score": 0.35,
                "line_evidence_score": 0.25,
                "spectral_residual_score": 0.15,
                "variability_score": 0.05,
                "xray_excess_score": 0.0,
                "external_anchor_score": 0.0,
                "abs_phase_curl_proxy": 0.3,
            }[feature]
        else:
            expected = {
                "redshift_score": 0.25,
                "ir_color_score": 0.65,
                "compact_core_score": 0.25,
                "line_evidence_score": 0.25,
                "spectral_residual_score": 0.8,
                "variability_score": 0.7,
                "xray_excess_score": 0.25,
                "external_anchor_score": 0.0,
                "abs_phase_curl_proxy": 0.55,
            }[feature]
        contributions.append((weight * (value - expected) ** 2, feature, value, expected))
    contributions.sort(reverse=True)
    label = ";".join(f"{feature}:{value:.3g}-expected{expected:.3g}" for _, feature, value, expected in contributions[:4])
    total = math.sqrt(sum(item[0] for item in contributions) / sum(FEATURE_WEIGHTS.values()))
    return label, total


def residual_read(
    row: dict[str, str],
    ordinary_model: str,
    bh_model: str,
    delta: float,
    residual: float,
    trace_read: str,
) -> str:
    z = as_float(row.get("z_spec"), -1)
    xray = as_float(row.get("xray_excess_score"))
    external = as_float(row.get("external_anchor_score"))
    line = as_float(row.get("line_evidence_score"))
    margin = as_float(row.get("explanation_margin"), 1.0)
    if external > 0 and bh_model == "externally_anchored_black_hole":
        return "known-anchor-calibration"
    if trace_read == "2d-trace-not-supported" and margin < 0.05:
        return "near-tie-falsified-by-2d-trace"
    if trace_read == "2d-trace-supported" and z >= 7:
        return "2d-supported-frontier-residual"
    if delta > 0.08 and residual > 0.35 and (xray > 0.15 or z >= 7):
        return "bridge-residual-priority"
    if margin < 0.05 and z >= 7:
        return "model-near-tie-priority"
    if line > 0.8 and residual > 0.3:
        return "line-physics-control"
    if ordinary_model == "artifact_or_confusion":
        return "confusion-falsification-needed"
    return "ordinary-model-mostly-absorbs"


def plot(rows: list[dict[str, str]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    top = rows[:18]
    names = [row["target_name"] for row in top]
    residuals = [as_float(row["ordinary_model_residual_distance"]) for row in top]
    deltas = [as_float(row["bh_advantage_over_ordinary_distance"]) for row in top]
    y = np.arange(len(top))
    fig, ax = plt.subplots(figsize=(9, 7), constrained_layout=True)
    ax.barh(y - 0.18, residuals, height=0.32, label="ordinary residual distance")
    ax.barh(y + 0.18, deltas, height=0.32, label="BH distance advantage")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)
    ax.invert_yaxis()
    ax.axvline(0, color="#111827", linewidth=0.8)
    ax.set_xlabel("distance units")
    ax.set_title("Mercury-Style Residual Ranking")
    ax.legend(fontsize=8)
    fig.savefig(outdir / "mercury_style_residual_ranking.png", dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fits", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--trace-evidence", type=Path, default=Path("data/index/spectrum_2d_trace_evidence.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/mercury_style_bridge_residuals.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/mercury_style_bridge_residuals"))
    args = parser.parse_args()

    trace_by_target = read_trace_evidence(args.trace_evidence)
    rows = []
    for row in read_csv(args.fits):
        ordinary = best_model(row, NON_BH_MODELS)
        bh = best_model(row, BH_MODELS)
        ordinary_distance = model_distance(row, ordinary)
        bh_distance = model_distance(row, bh)
        advantage = ordinary_distance - bh_distance
        unexplained, residual_proxy = unexplained_features(row, ordinary)
        trace = trace_by_target.get(row.get("target_name", ""), {})
        trace_read = trace.get("trace_read", "")
        trace_adjustment = 0.0
        if trace_read == "2d-trace-supported":
            trace_adjustment = 0.65
        elif trace_read == "2d-trace-not-supported":
            trace_adjustment = -0.45
        score = (
            2.0 * max(0.0, advantage)
            + 1.4 * residual_proxy
            + 0.8 * as_float(row.get("redshift_score"))
            + 0.7 * as_float(row.get("xray_excess_score"))
            + 0.6 * as_float(row.get("external_anchor_score"))
            + 0.5 * max(0.0, 0.08 - as_float(row.get("explanation_margin"), 1.0)) / 0.08
            + trace_adjustment
        )
        rows.append(
            {
                "target_name": row.get("target_name", ""),
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift": row.get("z_spec", ""),
                "mercury_style_residual_score": f"{score:.6g}",
                "best_non_bh_model": ordinary,
                "best_bh_model": bh,
                "ordinary_model_residual_distance": f"{ordinary_distance:.6g}",
                "bh_model_distance": f"{bh_distance:.6g}",
                "bh_advantage_over_ordinary_distance": f"{advantage:.6g}",
                "template_explanation_margin": row.get("explanation_margin", ""),
                "trace_read": trace_read,
                "n_2d_lines_supported": trace.get("n_lines_supported", ""),
                "max_line_snr_2d": trace.get("max_line_snr_2d", ""),
                "unexplained_feature_terms": unexplained,
                "residual_read": residual_read(row, ordinary, bh, advantage, residual_proxy, trace_read),
                "source_table": str(args.fits),
            }
        )

    rows.sort(key=lambda item: float(item["mercury_style_residual_score"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot(rows, args.outdir)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plots to {args.outdir}")
    for row in rows[:16]:
        print(
            f"{row['target_name']:>16} score={float(row['mercury_style_residual_score']):5.2f} "
            f"z={row['redshift'] or '-':>8} {row['residual_read']} "
            f"ordinary={row['best_non_bh_model']} bh={row['best_bh_model']} "
            f"adv={float(row['bh_advantage_over_ordinary_distance']):+.3f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
