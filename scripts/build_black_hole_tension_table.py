#!/usr/bin/env python3
"""Build a creative-but-auditable black-hole tension score table."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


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


def soft_log_score(value: float, scale: float) -> float:
    if value <= 0:
        return 0.0
    return clamp(math.log10(1.0 + value) / math.log10(1.0 + scale))


def sigmoid(value: float) -> float:
    return 1.0 / (1.0 + math.exp(-value))


def chandra_scores(summary_path: Path) -> dict[str, float]:
    rows = read_csv(summary_path)
    out = {}
    for row in rows:
        band = row.get("energy_band", "")
        if band == "full_0p5_7kev":
            empirical_p = to_float(row.get("empirical_p_snr_ge_target"), 1.0)
            p_fixed = to_float(row.get("target_poisson_p_bg_fixed"), 1.0)
            out["xray_excess"] = clamp(-math.log10(max(empirical_p, 1e-8)) / 3.0)
            out["xray_fixed_background"] = clamp(-math.log10(max(p_fixed, 1e-12)) / 5.0)
            out["xray_simple_snr"] = to_float(row.get("target_simple_snr"), 0.0)
    return out


def component_scores(row: dict[str, str], uhz1_xray: dict[str, float]) -> tuple[dict[str, float], list[str]]:
    label = row.get("training_label", "")
    target = row.get("target_name", "")
    reasons: list[str] = []

    z = to_float(row.get("z_spec"))
    red_444_277 = to_float(row.get("image_red_f444w_over_f277w"))
    red_444_356 = to_float(row.get("image_red_f444w_over_f356w"))
    compactness = to_float(row.get("image_compactness_f444w_center_over_p95_area"))
    line_snr = to_float(row.get("image_max_line_snr"))
    delta_chi2 = to_float(row.get("linefit_delta_chi2_vs_continuum"))
    lightwave_peak = to_float(row.get("lightwave_strongest_residual_peak_snr"))
    variability_snr = abs(to_float(row.get("twepoch_max_abs_two_epoch_snr")))
    astrometry_sep = to_float(row.get("astrometry_max_epoch_centroid_sep_arcsec"))

    redshift_score = clamp((z - 5.0) / 5.0)
    if redshift_score > 0.6:
        reasons.append("very high redshift")

    ir_score = max(clamp((red_444_277 - 1.5) / 1.5), clamp((red_444_356 - 1.2) / 1.2))
    if ir_score > 0.5:
        reasons.append("red long-wavelength JWST color")

    compact_score = clamp((compactness - 0.8) / 0.5)
    if compact_score > 0.5:
        reasons.append("compact central light")

    line_score = max(soft_log_score(line_snr, 80.0), soft_log_score(delta_chi2, 5000.0))
    if line_score > 0.5:
        reasons.append("strong spectral line evidence")

    residual_score = clamp(lightwave_peak / 50.0)
    if residual_score > 0.4:
        reasons.append("structured spectral residuals")

    variability_score = clamp(variability_snr / 5.0)
    if variability_score > 0.5:
        reasons.append("possible two-epoch light change")

    xray_score = 0.0
    if target == "UHZ1":
        xray_score = uhz1_xray.get("xray_excess", 0.0)
        if xray_score > 0.3:
            reasons.append("weak local Chandra excess")
    elif row.get("xray_match") == "yes":
        xray_score = 0.45
        reasons.append("external/local X-ray match")

    anchor_score = 0.0
    if label == "external_confirmed_black_hole_anchor":
        anchor_score = 1.0
        reasons.append("published black-hole anchor")
    elif label == "external_black_hole_candidate_anchor":
        anchor_score = 0.8
        reasons.append("published black-hole candidate anchor")

    confusion_penalty = 0.0
    if astrometry_sep > 0.12:
        confusion_penalty += 0.1
        reasons.append("astrometry/crowding caution")
    if "not-robust" in row.get("varsens_variability_sensitivity_read", ""):
        confusion_penalty += 0.05

    components = {
        "redshift_score": redshift_score,
        "ir_color_score": ir_score,
        "compact_core_score": compact_score,
        "line_evidence_score": line_score,
        "spectral_residual_score": residual_score,
        "variability_score": variability_score,
        "xray_excess_score": xray_score,
        "external_anchor_score": anchor_score,
        "confusion_penalty": clamp(confusion_penalty),
    }
    return components, reasons


def tension_score(components: dict[str, float]) -> float:
    weighted = (
        1.2 * components["redshift_score"]
        + 1.0 * components["ir_color_score"]
        + 0.8 * components["compact_core_score"]
        + 1.0 * components["line_evidence_score"]
        + 0.45 * components["spectral_residual_score"]
        + 0.4 * components["variability_score"]
        + 1.4 * components["xray_excess_score"]
        + 1.6 * components["external_anchor_score"]
        - 1.2 * components["confusion_penalty"]
    )
    # Center near "needs multiple weak signals"; output is 0-100.
    return 100.0 * sigmoid(weighted - 3.0)


def plot(rows: list[dict[str, str]], outfile: Path) -> None:
    candidates = [row for row in rows if row.get("z_spec")]
    if not candidates:
        return
    x = [to_float(row["z_spec"]) for row in candidates]
    y = [to_float(row["black_hole_tension_score"]) for row in candidates]
    colors = [
        "tab:red" if "anchor" in row.get("training_label", "") else "tab:blue"
        for row in candidates
    ]
    outfile.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    ax.scatter(x, y, c=colors, alpha=0.85)
    for row, xi, yi in zip(candidates, x, y):
        if yi >= 55 or "anchor" in row.get("training_label", ""):
            ax.annotate(row["target_name"], (xi, yi), fontsize=7, xytext=(4, 4), textcoords="offset points")
    ax.set_xlabel("redshift")
    ax.set_ylabel("black-hole tension score")
    ax.set_title("Preliminary Multi-Observable Black-Hole Tension")
    ax.set_ylim(0, 105)
    fig.savefig(outfile, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-table", type=Path, default=Path("data/index/model_training_table.csv"))
    parser.add_argument("--uhz1-xray-summary", type=Path, default=Path("data/index/uhz1_chandra_local_control_summary.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/black_hole_tension_scores.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/black_hole_tension_scores/tension_vs_redshift.png"))
    args = parser.parse_args()

    uhz1_xray = chandra_scores(args.uhz1_xray_summary)
    rows = []
    for row in read_csv(args.model_table):
        components, reasons = component_scores(row, uhz1_xray)
        score = tension_score(components)
        rows.append(
            {
                "target_name": row.get("target_name", ""),
                "training_label": row.get("training_label", ""),
                "target_kind": row.get("target_kind", ""),
                "msa_id": row.get("msa_id", ""),
                "multiband_id": row.get("multiband_id", ""),
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "z_spec": row.get("z_spec", ""),
                "black_hole_tension_score": f"{score:.6g}",
                **{key: f"{value:.6g}" for key, value in components.items()},
                "reason": ";".join(reasons),
                "caution": "ranking score only; not a discovery claim",
            }
        )

    rows.sort(key=lambda row: to_float(row["black_hole_tension_score"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    plot(rows, args.plot)
    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote {args.plot}")
    for row in rows[:12]:
        print(
            f"{row['target_name']:>16} score={float(row['black_hole_tension_score']):6.2f} "
            f"z={row['z_spec']} {row['reason']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
