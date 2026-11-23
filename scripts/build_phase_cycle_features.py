#!/usr/bin/env python3
"""Build phase-cycle features for early black-hole/galaxy-state exploration."""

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
]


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


def robust_standardize(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    median = np.nanmedian(matrix, axis=0)
    q25 = np.nanpercentile(matrix, 25, axis=0)
    q75 = np.nanpercentile(matrix, 75, axis=0)
    scale = q75 - q25
    # These inputs are bounded 0-1 scores. A tiny IQR in a small pilot table can
    # otherwise make one feature dominate the geometry for numerical reasons.
    scale = np.maximum(scale, 0.25)
    return (matrix - median) / scale, median, scale


def pca(matrix: np.ndarray, n_components: int = 3) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    centered = matrix - matrix.mean(axis=0)
    _, singular_values, vt = np.linalg.svd(centered, full_matrices=False)
    coords = centered @ vt[:n_components].T
    explained = singular_values**2 / max(1, matrix.shape[0] - 1)
    ratio = explained / explained.sum() if explained.sum() > 0 else explained
    return coords, vt[:n_components], ratio[:n_components]


def phase_label(row: dict[str, str]) -> str:
    xray = to_float(row.get("xray_excess_score"))
    anchor = to_float(row.get("external_anchor_score"))
    redshift = to_float(row.get("redshift_score"))
    ir = to_float(row.get("ir_color_score"))
    compact = to_float(row.get("compact_core_score"))
    line = to_float(row.get("line_evidence_score"))
    residual = to_float(row.get("spectral_residual_score"))
    variability = to_float(row.get("variability_score"))

    if anchor >= 0.8 and xray > 0:
        return "anchored-early-accretion-candidate"
    if anchor >= 0.8:
        return "published-black-hole-anchor"
    if redshift >= 0.55 and ir >= 0.7 and compact >= 0.4 and line >= 0.5:
        return "frontier-compact-line-emitter"
    if redshift >= 0.7 and ir >= 0.6:
        return "frontier-red-assembly"
    if line >= 0.85 and residual >= 0.7:
        return "line-dominated-feedback-proxy"
    if variability >= 0.5 and compact >= 0.4:
        return "possible-duty-cycle-proxy"
    if ir >= 0.6 and compact >= 0.4:
        return "dusty-compact-growth-proxy"
    return "comparison-state"


def curl_proxy(coords: np.ndarray, z_values: np.ndarray, k: int = 5) -> np.ndarray:
    """Estimate local phase-space turning using redshift-ordered neighbors."""
    out = np.zeros(coords.shape[0])
    if coords.shape[0] < 4:
        return out
    for i, point in enumerate(coords):
        distances = np.linalg.norm(coords[:, :2] - point[:2], axis=1)
        order = [idx for idx in np.argsort(distances) if idx != i][:k]
        local = sorted(order + [i], key=lambda idx: z_values[idx])
        if len(local) < 3:
            continue
        turns = []
        for a, b, c in zip(local[:-2], local[1:-1], local[2:]):
            v1 = coords[b, :2] - coords[a, :2]
            v2 = coords[c, :2] - coords[b, :2]
            denom = np.linalg.norm(v1) * np.linalg.norm(v2)
            if denom == 0:
                continue
            cross = v1[0] * v2[1] - v1[1] * v2[0]
            turns.append(cross / denom)
        out[i] = float(np.nanmean(turns)) if turns else 0.0
    return out


def plot(rows: list[dict[str, str]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    x = np.array([to_float(row["phase_pc1"]) for row in rows])
    y = np.array([to_float(row["phase_pc2"]) for row in rows])
    score = np.array([to_float(row["black_hole_tension_score"]) for row in rows])
    z = np.array([to_float(row["z_spec"]) for row in rows])

    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    scatter = ax.scatter(x, y, c=score, cmap="viridis", s=46, alpha=0.9)
    for row, xi, yi in zip(rows, x, y):
        if to_float(row["black_hole_tension_score"]) >= 50 or "anchor" in row["training_label"]:
            ax.annotate(row["target_name"], (xi, yi), fontsize=7, xytext=(4, 4), textcoords="offset points")
    ax.axhline(0, color="0.8", lw=0.8)
    ax.axvline(0, color="0.8", lw=0.8)
    ax.set_xlabel("phase PC1")
    ax.set_ylabel("phase PC2")
    ax.set_title("Phase-Cycle Projection Colored By Black-Hole Tension")
    fig.colorbar(scatter, ax=ax, label="tension score")
    fig.savefig(outdir / "phase_pc1_pc2_tension.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    scatter = ax.scatter(z, score, c=np.abs([to_float(row["phase_curl_proxy"]) for row in rows]), cmap="plasma", s=46)
    ax.set_xlabel("redshift")
    ax.set_ylabel("black-hole tension score")
    ax.set_title("Tension vs Redshift Colored By Phase Turning")
    fig.colorbar(scatter, ax=ax, label="abs(curl proxy)")
    fig.savefig(outdir / "tension_redshift_curl_proxy.png", dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tension", type=Path, default=Path("data/index/black_hole_tension_scores.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/phase_cycle_features.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/phase_cycle_features"))
    args = parser.parse_args()

    source_rows = read_csv(args.tension)
    if not source_rows:
        raise SystemExit(f"no rows in {args.tension}")

    matrix = np.array([[to_float(row.get(feature)) for feature in FEATURES] for row in source_rows], dtype=float)
    standardized, median, scale = robust_standardize(matrix)
    coords, loadings, ratio = pca(standardized, n_components=min(3, standardized.shape[1], standardized.shape[0]))
    if coords.shape[1] < 3:
        coords = np.pad(coords, ((0, 0), (0, 3 - coords.shape[1])), constant_values=0.0)
    z_values = np.array([to_float(row.get("z_spec")) for row in source_rows], dtype=float)
    curl = curl_proxy(coords, z_values)

    rows = []
    for idx, row in enumerate(source_rows):
        out = dict(row)
        out["phase_pc1"] = f"{coords[idx, 0]:.8g}"
        out["phase_pc2"] = f"{coords[idx, 1]:.8g}"
        out["phase_pc3"] = f"{coords[idx, 2]:.8g}"
        out["phase_curl_proxy"] = f"{curl[idx]:.8g}"
        out["abs_phase_curl_proxy"] = f"{abs(curl[idx]):.8g}"
        out["phase_label"] = phase_label(row)
        out["phase_features_used"] = ";".join(FEATURES)
        out["phase_method"] = "robust-scaled PCA plus local redshift-ordered curl proxy"
        rows.append(out)

    rows.sort(
        key=lambda row: (
            to_float(row["black_hole_tension_score"]),
            abs(to_float(row["phase_curl_proxy"])),
            to_float(row["z_spec"]),
        ),
        reverse=True,
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    args.outdir.mkdir(parents=True, exist_ok=True)
    with (args.outdir / "phase_pca_loadings.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["component", "explained_variance_ratio", *FEATURES])
        for i in range(3):
            vals = loadings[i] if i < loadings.shape[0] else np.zeros(len(FEATURES))
            writer.writerow([f"PC{i + 1}", f"{ratio[i]:.8g}" if i < len(ratio) else "0", *[f"{v:.8g}" for v in vals]])

    with (args.outdir / "phase_feature_scaling.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["feature", "median", "iqr_scale"])
        for feature, med, scl in zip(FEATURES, median, scale):
            writer.writerow([feature, f"{med:.8g}", f"{scl:.8g}"])

    plot(rows, args.outdir)
    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plots/loadings to {args.outdir}")
    for row in rows[:12]:
        print(
            f"{row['target_name']:>16} tension={float(row['black_hole_tension_score']):6.2f} "
            f"pc=({float(row['phase_pc1']):+.2f},{float(row['phase_pc2']):+.2f}) "
            f"curl={float(row['phase_curl_proxy']):+.2f} {row['phase_label']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
