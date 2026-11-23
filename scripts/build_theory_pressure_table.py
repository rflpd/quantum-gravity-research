#!/usr/bin/env python3
"""Rank candidates by relevance to the GR/QM/early-universe end goal."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value, default: float = 0.0) -> float:
    try:
        if value in ("", None):
            return default
        out = float(value)
        return out if np.isfinite(out) else default
    except Exception:
        return default


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, value))


def norm_redshift(z: float) -> float:
    return clamp((z - 6.0) / 6.0)


def norm_log_ratio(value: float, pivot: float = 1.0, span: float = 2.0) -> float:
    if value <= 0:
        return 0.0
    return clamp((np.log10(value) - np.log10(pivot)) / span)


def norm_snr(value: float, scale: float = 20.0) -> float:
    return clamp(value / scale)


def status_penalty(status: str) -> float:
    if status == "reject-neighbor-contaminated":
        return 0.35
    if status == "xray-offset-needs-caution":
        return 0.25
    if status == "weak-local-image-check":
        return 0.20
    return 0.0


def add_project_rows(rows: list[dict[str, str]], source: Path) -> list[dict[str, str]]:
    out = []
    for row in rows:
        z = as_float(row.get("z_spec"))
        redshift = norm_redshift(z)
        accretion = as_float(row.get("accreting_black_hole_score"))
        anchor = as_float(row.get("externally_anchored_black_hole_score"))
        dusty = as_float(row.get("dusty_compact_growth_score"))
        line = as_float(row.get("line_evidence_score"))
        residual = as_float(row.get("spectral_residual_score"))
        xray = as_float(row.get("xray_excess_score"))
        variability = as_float(row.get("variability_score"))
        compact = as_float(row.get("compact_core_score"))
        score = (
            2.0 * redshift
            + 1.5 * xray
            + 1.4 * anchor
            + 1.1 * accretion
            + 0.9 * line
            + 0.7 * residual
            + 0.6 * compact
            + 0.5 * variability
            - 0.4 * dusty
        )
        notes = []
        if anchor > 0.2:
            notes.append("external black-hole anchor")
        if xray > 0.2:
            notes.append("X-ray/accretion channel present")
        if z >= 10:
            notes.append("very early universe")
        elif z >= 7:
            notes.append("early universe")
        if line > 0.6:
            notes.append("strong line evidence")
        if residual > 0.5:
            notes.append("structured spectrum")
        if dusty > accretion and anchor < 0.2:
            notes.append("dust/growth explanation still competitive")
        out.append(
            {
                "target_name": row.get("target_name", ""),
                "source_family": "abell2744_or_uhz1",
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift_or_photoz": f"{z:.6g}" if z else "",
                "theory_pressure_score": f"{score:.6g}",
                "redshift_pressure": f"{redshift:.6g}",
                "accretion_pressure": f"{max(accretion, anchor, xray):.6g}",
                "verification_strength": f"{max(anchor, line, xray):.6g}",
                "confusion_penalty": row.get("confusion_penalty", ""),
                "best_current_explanation": row.get("best_explanation", ""),
                "status": "known-anchor-or-local-candidate",
                "why_it_matters": "; ".join(notes),
                "primary_table": str(source),
            }
        )
    return out


def add_jades_spectroscopic_rows(rows: list[dict[str, str]], source: Path) -> list[dict[str, str]]:
    out = []
    for row in rows:
        if row.get("photometry_match") != "yes":
            continue
        z = as_float(row.get("z_best"))
        if z < 7:
            continue
        redshift = norm_redshift(z)
        hiion = norm_snr(as_float(row.get("high_ionization_line_snr_max")))
        line = norm_snr(as_float(row.get("catalog_best_line_snr")), 80.0)
        photoz_delta = as_float(row.get("spec_photoz_delta_norm"), 9.0)
        photoz_support = clamp(1.0 - photoz_delta / 0.2)
        red_color = norm_log_ratio(as_float(row.get("red_blue_stack_ratio")), pivot=1.0, span=2.0)
        score = 2.2 * redshift + 1.0 * hiion + 0.8 * line + 0.9 * photoz_support + 0.5 * red_color
        notes = []
        if z >= 10:
            notes.append("spectroscopic z>10")
        if hiion > 0.3:
            notes.append("high-ionization line channel")
        if photoz_support > 0.7:
            notes.append("photo-z supports spectroscopic redshift")
        if red_color > 0.4:
            notes.append("red/dropout color supports frontier nature")
        out.append(
            {
                "target_name": row.get("target_name", ""),
                "source_family": "jades_spectroscopic_frontier",
                "ra": row.get("phot_ra") or row.get("ra", ""),
                "dec": row.get("phot_dec") or row.get("dec", ""),
                "redshift_or_photoz": row.get("z_best", ""),
                "theory_pressure_score": f"{score:.6g}",
                "redshift_pressure": f"{redshift:.6g}",
                "accretion_pressure": f"{hiion:.6g}",
                "verification_strength": f"{max(line, photoz_support):.6g}",
                "confusion_penalty": "0",
                "best_current_explanation": row.get("catalog_context_label", ""),
                "status": "spectroscopic-frontier-anchor",
                "why_it_matters": "; ".join(notes),
                "primary_table": str(source),
            }
        )
    return out


def add_jades_image_rows(rows: list[dict[str, str]], source: Path) -> list[dict[str, str]]:
    out = []
    for row in rows:
        spec_match = row.get("jades_spectroscopic_match") == "yes"
        z = as_float(row.get("jades_z_best")) if spec_match else as_float(row.get("photoz_eazy"))
        redshift = norm_redshift(z)
        red_color = norm_log_ratio(as_float(row.get("red_blue_stack_ratio")), pivot=1.0, span=2.0)
        compact = clamp(0.2 / max(as_float(row.get("fwhm_arcsec"), 9.0), 1e-6))
        best_image_snr = max(
            as_float(row.get("f277w_snr")),
            as_float(row.get("f356w_snr")),
            as_float(row.get("f444w_snr")),
        )
        image_strength = norm_snr(best_image_snr, 10.0)
        xray_sep = as_float(row.get("nearest_xray_arcsec"), 99.0)
        xray = clamp((3.0 - xray_sep) / 3.0) if xray_sep < 99 else 0.0
        line = norm_snr(as_float(row.get("jades_best_line_snr")), 80.0)
        hiion = norm_snr(as_float(row.get("jades_high_ionization_snr_max")), 20.0)
        spec_bonus = 0.9 if spec_match else 0.0
        penalty = status_penalty(row.get("image_sanity_status", ""))
        neighbor = as_float(row.get("neighbor_peak_ratio"))
        if neighbor > 3:
            penalty += 0.2
        raw_score = (
            1.7 * redshift
            + 0.8 * red_color
            + 0.7 * compact
            + 0.8 * image_strength
            + 0.7 * xray
            + 0.8 * line
            + 1.0 * hiion
            + spec_bonus
            - penalty
        )
        score = raw_score * (0.78 if spec_match else 0.55)
        notes = []
        if spec_match:
            notes.append(f"JADES spectroscopic catalog z={z:.3g}")
        if z >= 10:
            notes.append("photo-z frontier lead")
        if red_color > 0.4:
            notes.append("strong red/dropout color")
        if line > 0.2:
            notes.append("catalog line channel")
        if hiion > 0.2:
            notes.append("catalog high-ionization channel")
        if image_strength > 0.5:
            notes.append("local image detection survives first aperture check")
        if xray > 0:
            notes.append("nearby X-ray catalog source, must verify overlay")
        if penalty:
            notes.append("image/confusion caution")
        out.append(
            {
                "target_name": f"JADES {row.get('jades_nircam_id', '')}",
                "source_family": "jades_image_line_sanity" if spec_match else "jades_photometric_image_sanity",
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift_or_photoz": row.get("jades_z_best") if spec_match else row.get("photoz_eazy", ""),
                "theory_pressure_score": f"{score:.6g}",
                "redshift_pressure": f"{redshift:.6g}",
                "accretion_pressure": f"{max(xray, hiion):.6g}",
                "verification_strength": f"{max(image_strength, red_color, line, 0.8 if spec_match else 0):.6g}",
                "confusion_penalty": f"{penalty:.6g}",
                "best_current_explanation": row.get("line_context_label") or row.get("image_sanity_status", ""),
                "status": "image-plus-spectroscopic-followup" if spec_match else "photometric-lead-needs-spectrum",
                "why_it_matters": "; ".join(
                    notes
                    + ([] if spec_match else ["verification-discounted until spectrum or cleaner external evidence"])
                ),
                "primary_table": str(source),
            }
        )
    return out


def plot(rows: list[dict[str, str]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    top = rows[:25]
    names = [row["target_name"] for row in top]
    scores = [as_float(row["theory_pressure_score"]) for row in top]
    colors = {
        "abell2744_or_uhz1": "#377eb8",
        "jades_spectroscopic_frontier": "#4daf4a",
        "jades_image_line_sanity": "#ff7f00",
        "jades_photometric_image_sanity": "#984ea3",
    }
    bar_colors = [colors.get(row["source_family"], "#777777") for row in top]
    y = np.arange(len(top))
    fig, ax = plt.subplots(figsize=(10, 7), constrained_layout=True)
    ax.barh(y, scores, color=bar_colors)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlabel("theory pressure score")
    ax.set_title("Targets Ranked By Physics-Relevance Pressure")
    fig.savefig(outdir / "theory_pressure_top_targets.png", dpi=160)
    plt.close(fig)

    x = [as_float(row["redshift_pressure"]) for row in rows]
    yv = [as_float(row["accretion_pressure"]) for row in rows]
    c = [as_float(row["theory_pressure_score"]) for row in rows]
    fig, ax = plt.subplots(figsize=(7, 5), constrained_layout=True)
    scatter = ax.scatter(x, yv, c=c, cmap="inferno", s=38)
    ax.set_xlabel("redshift / early-universe pressure")
    ax.set_ylabel("accretion / high-energy pressure")
    ax.set_title("Why Targets Matter For The End Goal")
    fig.colorbar(scatter, ax=ax, label="theory pressure")
    fig.savefig(outdir / "theory_pressure_phase_plane.png", dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--physical", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--jades-spectra", type=Path, default=Path("data/index/jades_spectra_photometry_context.csv"))
    parser.add_argument("--jades-image", type=Path, default=Path("data/index/jades_image_sanity_line_context.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/theory_pressure_targets.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/derived/theory_pressure"))
    args = parser.parse_args()

    rows = []
    rows.extend(add_project_rows(read_csv(args.physical), args.physical))
    rows.extend(add_jades_spectroscopic_rows(read_csv(args.jades_spectra), args.jades_spectra))
    rows.extend(add_jades_image_rows(read_csv(args.jades_image), args.jades_image))
    rows.sort(key=lambda row: as_float(row["theory_pressure_score"]), reverse=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    plot(rows, args.outdir)
    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plots to {args.outdir}")
    for row in rows[:20]:
        print(
            f"{row['target_name']:>30} score={as_float(row['theory_pressure_score']):5.2f} "
            f"{row['source_family']} {row['status']} :: {row['why_it_matters']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
