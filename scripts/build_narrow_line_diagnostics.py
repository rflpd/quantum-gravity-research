#!/usr/bin/env python3
"""Build narrow-line physics diagnostics for bridge-pressure candidates."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def index_by(rows: list[dict[str, str]], key: str) -> dict[str, dict[str, str]]:
    return {row.get(key, ""): row for row in rows if row.get(key, "")}


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value in ("", None):
            return default
        out = float(value)
        return out if np.isfinite(out) else default
    except Exception:
        return default


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, value))


def ratio_quality(oiii_ratio: float) -> tuple[float, str]:
    if oiii_ratio <= 0:
        return 0.0, "missing-doublet-ratio"
    distance = abs(oiii_ratio - 2.98)
    quality = clamp(1.0 - distance / 1.5)
    if quality >= 0.8:
        return quality, "atomic-doublet-ratio-consistent"
    if quality >= 0.45:
        return quality, "atomic-doublet-ratio-rough"
    return quality, "atomic-doublet-ratio-poor"


def diagnostic_read(
    trace_read: str,
    broad_read: str,
    oiii_hbeta: float,
    doublet_quality: float,
    xray: float,
    redshift: float,
) -> str:
    if trace_read == "2d-trace-not-supported":
        return "control-or-falsified-line-complex"
    if "broad-hbeta-supported" in broad_read:
        return "broad-line-accretion-candidate"
    if trace_read == "2d-trace-supported" and broad_read == "narrow-model-sufficient":
        if oiii_hbeta >= 5 and doublet_quality >= 0.6 and xray <= 0.05:
            return "extreme-narrow-line-weak-xray-pressure"
        if oiii_hbeta >= 5 and doublet_quality >= 0.6:
            return "extreme-narrow-line-ionization-pressure"
        return "narrow-line-supported"
    if redshift >= 7 and oiii_hbeta >= 5:
        return "high-z-narrow-line-followup"
    return "comparison-or-insufficient-evidence"


def pressure_score(
    bridge: float,
    trace_read: str,
    broad_read: str,
    oiii_hbeta: float,
    doublet_quality: float,
    xray: float,
    redshift: float,
) -> float:
    score = 0.45 * bridge
    score += 0.9 if trace_read == "2d-trace-supported" else 0.0
    score -= 0.7 if trace_read == "2d-trace-not-supported" else 0.0
    score += 0.65 * clamp((oiii_hbeta - 3.0) / 7.0)
    score += 0.45 * doublet_quality
    score += 0.35 * clamp((redshift - 6.0) / 4.0)
    score += 0.25 if broad_read == "narrow-model-sufficient" else 0.0
    score += 0.45 if "broad-hbeta-supported" in broad_read else 0.0
    score += 0.25 if xray > 0 else 0.0
    return score


def build_rows(args: argparse.Namespace) -> list[dict[str, str]]:
    bridge_rows = index_by(read_csv(args.bridge), "target_name")
    broad_rows = index_by(read_csv(args.broad_narrow), "target_name")
    trace_rows = index_by(read_csv(args.trace), "target_name")
    physical_rows = index_by(read_csv(args.physical), "target_name")

    target_names = sorted(set(bridge_rows) | set(broad_rows) | set(trace_rows))
    rows = []
    for target_name in target_names:
        bridge = bridge_rows.get(target_name, {})
        broad = broad_rows.get(target_name, {})
        trace = trace_rows.get(target_name, {})
        physical = physical_rows.get(target_name, {})

        bridge_score = as_float(bridge.get("bridge_pressure_score"))
        redshift = as_float(bridge.get("redshift") or broad.get("z") or physical.get("z_spec"))
        trace_read = trace.get("trace_read") or bridge.get("trace_read", "")
        broad_read = broad.get("broad_read", "")
        oiii_hbeta = as_float(broad.get("oiii_5007_to_hbeta_narrow"))
        oiii_doublet = as_float(broad.get("oiii_5007_to_4959_narrow"))
        doublet_score, doublet_read = ratio_quality(oiii_doublet)
        xray = as_float(physical.get("xray_excess_score"))
        line_gain = as_float(broad.get("narrow_delta_chi2_vs_continuum"))
        broad_delta_aic = as_float(broad.get("delta_aic_narrow_minus_broad"))
        score = pressure_score(bridge_score, trace_read, broad_read, oiii_hbeta, doublet_score, xray, redshift)
        read = diagnostic_read(trace_read, broad_read, oiii_hbeta, doublet_score, xray, redshift)

        notes = []
        if trace_read:
            notes.append(trace_read)
        if broad_read:
            notes.append(broad_read)
        if oiii_hbeta >= 5:
            notes.append("high [O III]/H-beta")
        if doublet_score >= 0.6:
            notes.append(doublet_read)
        if xray <= 0.05 and redshift >= 7 and oiii_hbeta >= 5:
            notes.append("X-ray weak/non-detected in local score")

        rows.append(
            {
                "target_name": target_name,
                "redshift": f"{redshift:.6g}" if redshift else "",
                "narrow_diagnostic_score": f"{score:.6g}",
                "bridge_pressure_score": f"{bridge_score:.6g}" if bridge_score else "",
                "trace_read": trace_read,
                "n_2d_lines_supported": trace.get("n_lines_supported") or bridge.get("n_2d_lines_supported", ""),
                "max_line_snr_2d": trace.get("max_line_snr_2d") or bridge.get("max_line_snr_2d", ""),
                "broad_read": broad_read,
                "delta_aic_narrow_minus_broad": broad.get("delta_aic_narrow_minus_broad", ""),
                "narrow_delta_chi2_vs_continuum": f"{line_gain:.6g}" if line_gain else "",
                "oiii_5007_to_hbeta_narrow": f"{oiii_hbeta:.6g}" if oiii_hbeta else "",
                "oiii_5007_to_4959_narrow": f"{oiii_doublet:.6g}" if oiii_doublet else "",
                "oiii_doublet_read": doublet_read,
                "xray_excess_score": f"{xray:.6g}" if xray else "",
                "best_current_explanation": bridge.get("best_explanation") or physical.get("best_explanation", ""),
                "diagnostic_read": read,
                "why_interesting": "; ".join(notes) or "low diagnostic pressure",
            }
        )

    rows.sort(key=lambda row: float(row["narrow_diagnostic_score"]), reverse=True)
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path, limit: int) -> None:
    selected = rows[:limit]
    if not selected:
        return
    names = [row["target_name"] for row in selected][::-1]
    scores = [as_float(row["narrow_diagnostic_score"]) for row in selected][::-1]
    colors = ["#dc2626" if "pressure" in row["diagnostic_read"] else "#2563eb" for row in selected][::-1]
    fig, ax = plt.subplots(figsize=(9.5, max(4.5, 0.36 * len(selected))), constrained_layout=True)
    ax.barh(names, scores, color=colors)
    ax.set_xlabel("Narrow-line diagnostic score")
    ax.set_title("Narrow-Line Physics Pressure")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bridge", type=Path, default=Path("data/index/bridge_pressure_candidates.csv"))
    parser.add_argument("--broad-narrow", type=Path, default=Path("data/index/broad_narrow_line_model_comparison.csv"))
    parser.add_argument("--trace", type=Path, default=Path("data/index/spectrum_2d_trace_evidence.csv"))
    parser.add_argument("--physical", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/narrow_line_diagnostics.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/narrow_line_diagnostics/narrow_line_pressure.png"))
    parser.add_argument("--plot-top", type=int, default=20)
    args = parser.parse_args()

    rows = build_rows(args)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else ["target_name"])
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot, args.plot_top)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    for row in rows[:12]:
        print(
            f"{row['target_name']:>12} score={float(row['narrow_diagnostic_score']):5.2f} "
            f"z={row['redshift'] or '-':>7} {row['diagnostic_read']} :: {row['why_interesting']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
