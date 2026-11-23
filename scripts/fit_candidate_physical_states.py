#!/usr/bin/env python3
"""Fit transparent competing physical-state explanations to candidates."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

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

MODEL_TEMPLATES = {
    "externally_anchored_black_hole": {
        "redshift_score": 0.65,
        "ir_color_score": 0.25,
        "compact_core_score": 0.25,
        "line_evidence_score": 0.25,
        "spectral_residual_score": 0.15,
        "variability_score": 0.05,
        "xray_excess_score": 0.25,
        "external_anchor_score": 0.9,
        "abs_phase_curl_proxy": 0.2,
    },
    "ordinary_star_forming": {
        "redshift_score": 0.15,
        "ir_color_score": 0.2,
        "compact_core_score": 0.25,
        "line_evidence_score": 0.45,
        "spectral_residual_score": 0.2,
        "variability_score": 0.05,
        "xray_excess_score": 0.0,
        "external_anchor_score": 0.0,
        "abs_phase_curl_proxy": 0.1,
    },
    "dusty_compact_growth": {
        "redshift_score": 0.5,
        "ir_color_score": 0.9,
        "compact_core_score": 0.7,
        "line_evidence_score": 0.35,
        "spectral_residual_score": 0.25,
        "variability_score": 0.05,
        "xray_excess_score": 0.05,
        "external_anchor_score": 0.0,
        "abs_phase_curl_proxy": 0.25,
    },
    "accreting_black_hole": {
        "redshift_score": 0.75,
        "ir_color_score": 0.65,
        "compact_core_score": 0.8,
        "line_evidence_score": 0.75,
        "spectral_residual_score": 0.5,
        "variability_score": 0.35,
        "xray_excess_score": 0.75,
        "external_anchor_score": 0.7,
        "abs_phase_curl_proxy": 0.35,
    },
    "feedback_line_dominated": {
        "redshift_score": 0.2,
        "ir_color_score": 0.45,
        "compact_core_score": 0.55,
        "line_evidence_score": 0.95,
        "spectral_residual_score": 0.85,
        "variability_score": 0.15,
        "xray_excess_score": 0.05,
        "external_anchor_score": 0.0,
        "abs_phase_curl_proxy": 0.2,
    },
    "frontier_red_assembly": {
        "redshift_score": 0.9,
        "ir_color_score": 0.9,
        "compact_core_score": 0.35,
        "line_evidence_score": 0.25,
        "spectral_residual_score": 0.15,
        "variability_score": 0.05,
        "xray_excess_score": 0.0,
        "external_anchor_score": 0.0,
        "abs_phase_curl_proxy": 0.3,
    },
    "artifact_or_confusion": {
        "redshift_score": 0.25,
        "ir_color_score": 0.65,
        "compact_core_score": 0.25,
        "line_evidence_score": 0.25,
        "spectral_residual_score": 0.8,
        "variability_score": 0.7,
        "xray_excess_score": 0.25,
        "external_anchor_score": 0.0,
        "abs_phase_curl_proxy": 0.55,
    },
}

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


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def to_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value in (None, ""):
            return default
        out = float(value)
        return out if math.isfinite(out) else default
    except ValueError:
        return default


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, value))


def feature_vector(row: dict[str, str]) -> dict[str, float]:
    return {
        "redshift_score": to_float(row.get("redshift_score")),
        "ir_color_score": to_float(row.get("ir_color_score")),
        "compact_core_score": to_float(row.get("compact_core_score")),
        "line_evidence_score": to_float(row.get("line_evidence_score")),
        "spectral_residual_score": to_float(row.get("spectral_residual_score")),
        "variability_score": to_float(row.get("variability_score")),
        "xray_excess_score": to_float(row.get("xray_excess_score")),
        "external_anchor_score": to_float(row.get("external_anchor_score")),
        "abs_phase_curl_proxy": clamp(to_float(row.get("abs_phase_curl_proxy"))),
    }


def model_distance(features: dict[str, float], template: dict[str, float]) -> float:
    total = 0.0
    weight_sum = 0.0
    for feature in FEATURES:
        weight = FEATURE_WEIGHTS[feature]
        total += weight * (features[feature] - template[feature]) ** 2
        weight_sum += weight
    return math.sqrt(total / weight_sum)


def softmax_from_distances(distances: dict[str, float], temperature: float) -> dict[str, float]:
    logits = {name: -distance / temperature for name, distance in distances.items()}
    max_logit = max(logits.values())
    exp = {name: math.exp(value - max_logit) for name, value in logits.items()}
    denom = sum(exp.values())
    return {name: value / denom for name, value in exp.items()}


def evidence_notes(row: dict[str, str], scores: dict[str, float]) -> str:
    notes = []
    if to_float(row.get("external_anchor_score")) > 0:
        notes.append("external anchor dominates fit")
    if to_float(row.get("xray_excess_score")) > 0.25:
        notes.append("X-ray excess supports accretion lane")
    if to_float(row.get("ir_color_score")) > 0.7:
        notes.append("very red JWST color")
    if to_float(row.get("line_evidence_score")) > 0.8:
        notes.append("strong line evidence")
    if to_float(row.get("spectral_residual_score")) > 0.7:
        notes.append("large residual structure")
    if to_float(row.get("variability_score")) > 0.5:
        notes.append("possible variability, not robust alone")
    if to_float(row.get("confusion_penalty")) > 0.05:
        notes.append("confusion/artifact caution")
    best = max(scores, key=scores.get)
    if best in {"accreting_black_hole", "externally_anchored_black_hole"} and scores[best] < 0.35:
        notes.append("accretion fit is weak in absolute terms")
    return ";".join(notes)


def plot(rows: list[dict[str, str]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    names = [row["target_name"] for row in rows[:15]]
    accretion = [to_float(row["accreting_black_hole_score"]) for row in rows[:15]]
    anchored = [to_float(row["externally_anchored_black_hole_score"]) for row in rows[:15]]
    dusty = [to_float(row["dusty_compact_growth_score"]) for row in rows[:15]]
    feedback = [to_float(row["feedback_line_dominated_score"]) for row in rows[:15]]

    y = np.arange(len(names))
    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    ax.barh(y - 0.3, accretion, height=0.2, label="accreting black hole")
    ax.barh(y - 0.1, anchored, height=0.2, label="external anchor")
    ax.barh(y + 0.1, dusty, height=0.2, label="dusty compact growth")
    ax.barh(y + 0.3, feedback, height=0.2, label="feedback line dominated")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("model score")
    ax.set_title("Competing Physical-State Fits")
    ax.legend(fontsize=8)
    fig.savefig(outdir / "top_candidate_physical_state_scores.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 5), constrained_layout=True)
    x = [to_float(row["dusty_compact_growth_score"]) for row in rows]
    yv = [to_float(row["accreting_black_hole_score"]) for row in rows]
    c = [to_float(row["black_hole_tension_score"]) for row in rows]
    scatter = ax.scatter(x, yv, c=c, cmap="viridis", s=45)
    for row, xi, yi in zip(rows, x, yv):
        if to_float(row["black_hole_tension_score"]) >= 50 or "anchor" in row["training_label"]:
            ax.annotate(row["target_name"], (xi, yi), fontsize=7, xytext=(4, 4), textcoords="offset points")
    ax.set_xlabel("dusty compact growth score")
    ax.set_ylabel("accreting black hole score")
    ax.set_title("Accretion vs Dust Dual Explanation")
    fig.colorbar(scatter, ax=ax, label="tension score")
    fig.savefig(outdir / "accretion_vs_dust_dual_fit.png", dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", type=Path, default=Path("data/index/phase_cycle_features.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/candidate_physical_state_fits"))
    parser.add_argument("--temperature", type=float, default=0.22)
    args = parser.parse_args()

    rows = []
    for row in read_csv(args.phase):
        features = feature_vector(row)
        distances = {
            name: model_distance(features, template)
            for name, template in MODEL_TEMPLATES.items()
        }
        scores = softmax_from_distances(distances, args.temperature)
        ranked = sorted(scores, key=scores.get, reverse=True)
        best = ranked[0]
        second = ranked[1]
        out = {
            "target_name": row.get("target_name", ""),
            "training_label": row.get("training_label", ""),
            "target_kind": row.get("target_kind", ""),
            "msa_id": row.get("msa_id", ""),
            "multiband_id": row.get("multiband_id", ""),
            "ra": row.get("ra", ""),
            "dec": row.get("dec", ""),
            "z_spec": row.get("z_spec", ""),
            "black_hole_tension_score": row.get("black_hole_tension_score", ""),
            "phase_label": row.get("phase_label", ""),
            "best_explanation": best,
            "best_explanation_score": f"{scores[best]:.8g}",
            "second_best_explanation": second,
            "second_best_explanation_score": f"{scores[second]:.8g}",
            "explanation_margin": f"{scores[best] - scores[second]:.8g}",
            "evidence_notes": evidence_notes(row, scores),
            "caution": "template fit for ranking and falsification; not a discovery claim",
        }
        for name in MODEL_TEMPLATES:
            out[f"{name}_score"] = f"{scores[name]:.8g}"
            out[f"{name}_distance"] = f"{distances[name]:.8g}"
        for feature in FEATURES:
            out[feature] = f"{features[feature]:.8g}"
        rows.append(out)

    rows.sort(
        key=lambda row: (
            to_float(row["black_hole_tension_score"]),
            max(
                to_float(row["accreting_black_hole_score"]),
                to_float(row["externally_anchored_black_hole_score"]),
            ),
        ),
        reverse=True,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    plot(rows, args.outdir)
    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plots to {args.outdir}")
    for row in rows[:12]:
        print(
            f"{row['target_name']:>16} acc={float(row['accreting_black_hole_score']):.3f} "
            f"best={row['best_explanation']} margin={float(row['explanation_margin']):.3f} "
            f"notes={row['evidence_notes']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
