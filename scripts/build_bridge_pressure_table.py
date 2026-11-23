#!/usr/bin/env python3
"""Rank candidates that put pressure on the current physical explanation set."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        return float(value)
    except Exception:
        return default


def clamp(value: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return min(hi, max(lo, value))


def model_instability(row: dict[str, str]) -> float:
    margin = as_float(row.get("explanation_margin"), 1.0)
    return clamp((0.18 - margin) / 0.18)


def bridge_score(row: dict[str, str]) -> tuple[float, list[str]]:
    tension = clamp(as_float(row.get("black_hole_tension_score")) / 55.0)
    instability = model_instability(row)
    redshift = as_float(row.get("redshift_score"))
    line = max(as_float(row.get("line_evidence_score")), as_float(row.get("spectral_residual_score")))
    xray = as_float(row.get("xray_excess_score"))
    anchor = as_float(row.get("external_anchor_score"))
    curl = as_float(row.get("abs_phase_curl_proxy"))
    accretion = max(as_float(row.get("accreting_black_hole_score")), as_float(row.get("externally_anchored_black_hole_score")))
    artifact = as_float(row.get("artifact_or_confusion_score"))

    score = (
        2.0 * tension
        + 1.4 * instability
        + 1.1 * redshift
        + 0.9 * line
        + 1.1 * xray
        + 1.0 * anchor
        + 0.6 * curl
        + 0.8 * accretion
        - 0.8 * artifact
    )
    reasons = []
    if tension >= 0.75:
        reasons.append("high multi-observable tension")
    if instability >= 0.7:
        reasons.append("current templates nearly tied")
    if redshift >= 0.5:
        reasons.append("early-universe redshift pressure")
    if line >= 0.7:
        reasons.append("strong spectral/line structure")
    if xray > 0:
        reasons.append("X-ray/accretion channel present")
    if anchor > 0:
        reasons.append("external black-hole anchor")
    if curl >= 0.25:
        reasons.append("phase-cycle curl proxy elevated")
    if artifact >= 0.15:
        reasons.append("artifact/confusion caution")
    return score, reasons


def read_trace_evidence(path: Path) -> dict[str, dict[str, str]]:
    return {row.get("target_name", ""): row for row in read_csv(path)}


def trace_adjustment(row: dict[str, str] | None) -> tuple[float, list[str]]:
    if not row:
        return 0.0, []
    trace_read = row.get("trace_read", "")
    if trace_read == "2d-trace-supported":
        return 0.6, ["2D spectral trace support"]
    if trace_read == "2d-trace-not-supported":
        return -0.5, ["2D trace falsification"]
    return 0.0, []


def physical_rows(path: Path, trace_evidence: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    rows = []
    for row in read_csv(path):
        score, reasons = bridge_score(row)
        trace_row = trace_evidence.get(row.get("target_name", ""))
        adjustment, trace_reasons = trace_adjustment(trace_row)
        score += adjustment
        reasons.extend(trace_reasons)
        rows.append(
            {
                "target_name": row.get("target_name", ""),
                "target_family": "abell2744_or_external",
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift": row.get("z_spec", ""),
                "bridge_pressure_score": f"{score:.6g}",
                "black_hole_tension_score": row.get("black_hole_tension_score", ""),
                "best_explanation": row.get("best_explanation", ""),
                "second_best_explanation": row.get("second_best_explanation", ""),
                "explanation_margin": row.get("explanation_margin", ""),
                "phase_label": row.get("phase_label", ""),
                "evidence_strength": f"{max(as_float(row.get('line_evidence_score')), as_float(row.get('xray_excess_score')), as_float(row.get('external_anchor_score'))):.6g}",
                "trace_read": trace_row.get("trace_read", "") if trace_row else "",
                "n_2d_lines_supported": trace_row.get("n_lines_supported", "") if trace_row else "",
                "max_line_snr_2d": trace_row.get("max_line_snr_2d", "") if trace_row else "",
                "caution": row.get("caution", ""),
                "why_interesting": "; ".join(reasons) or "low bridge pressure",
                "source_table": str(path),
            }
        )
    return rows


def image_rows(path: Path) -> list[dict[str, str]]:
    rows = []
    for row in read_csv(path):
        if row.get("image_sanity_status") != "image-survives-basic-check":
            continue
        photoz = as_float(row.get("photoz_eazy"))
        score = 0.5 + clamp((photoz - 7.0) / 8.0) + clamp(as_float(row.get("rank_score")) / 12.0)
        if row.get("jades_spectroscopic_match") == "yes":
            score += 0.8
        if as_float(row.get("jades_high_ionization_snr_max")) > 8:
            score += 0.6
        rows.append(
            {
                "target_name": f"JADES {row.get('jades_nircam_id', '')}",
                "target_family": "jades_image_sanity",
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift": row.get("jades_z_best") or row.get("photoz_eazy", ""),
                "bridge_pressure_score": f"{score:.6g}",
                "black_hole_tension_score": "",
                "best_explanation": "photometric_or_spectroscopic_frontier",
                "second_best_explanation": "",
                "explanation_margin": "",
                "phase_label": row.get("image_sanity_status", ""),
                "evidence_strength": row.get("rank_score", ""),
                "trace_read": "",
                "n_2d_lines_supported": "",
                "max_line_snr_2d": "",
                "caution": "needs spectrum/external support unless spectroscopic match is present",
                "why_interesting": "frontier image survives local sanity check",
                "source_table": str(path),
            }
        )
    return rows


def spectrum_rows(path: Path, family: str) -> list[dict[str, str]]:
    rows = []
    for row in read_csv(path):
        if row.get("followup_priority") != "strong-line-control-high-priority":
            continue
        score = 0.7 + clamp(as_float(row.get("best_max_positive_snr")) / 100.0) + clamp(as_float(row.get("best_n_peaks_snr_gt_4")) / 12.0)
        rows.append(
            {
                "target_name": row.get("target_name", ""),
                "target_family": family,
                "ra": row.get("ra", ""),
                "dec": row.get("dec", ""),
                "redshift": "",
                "bridge_pressure_score": f"{score:.6g}",
                "black_hole_tension_score": "",
                "best_explanation": "strong_line_control",
                "second_best_explanation": "",
                "explanation_margin": "",
                "phase_label": row.get("followup_priority", ""),
                "evidence_strength": row.get("best_max_positive_snr", ""),
                "trace_read": "",
                "n_2d_lines_supported": "",
                "max_line_snr_2d": "",
                "caution": "line-rich control; redshift/AGN interpretation not established here",
                "why_interesting": "strong multi-peak spectral structure for control/equation fitting",
                "source_table": str(path),
            }
        )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--physical", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--jades-image", type=Path, default=Path("data/index/jades_image_sanity_line_context.csv"))
    parser.add_argument("--jades-spectra", type=Path, default=Path("data/index/jades_spectra_pilot_unique_targets.csv"))
    parser.add_argument("--wide-spectra", type=Path, default=Path("data/index/wide_spectra_pilot_unique_targets.csv"))
    parser.add_argument("--trace-evidence", type=Path, default=Path("data/index/spectrum_2d_trace_evidence.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/bridge_pressure_candidates.csv"))
    args = parser.parse_args()

    trace_evidence = read_trace_evidence(args.trace_evidence)
    rows = []
    rows.extend(physical_rows(args.physical, trace_evidence))
    rows.extend(image_rows(args.jades_image))
    rows.extend(spectrum_rows(args.jades_spectra, "jades_spectrum_control"))
    rows.extend(spectrum_rows(args.wide_spectra, "wide_spectrum_control"))
    rows.sort(key=lambda row: float(row["bridge_pressure_score"]), reverse=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else ["target_name"]
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for row in rows[:25]:
        print(
            f"{row['target_name']:>28} score={float(row['bridge_pressure_score']):5.2f} "
            f"z={row['redshift'] or '-':>8} {row['target_family']} :: {row['why_interesting']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
