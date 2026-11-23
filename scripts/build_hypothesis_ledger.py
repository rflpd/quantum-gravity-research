#!/usr/bin/env python3
"""Build a machine-readable hypothesis ledger from current project evidence."""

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


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value in ("", None):
            return default
        out = float(value)
        return out if np.isfinite(out) else default
    except Exception:
        return default


def find_row(rows: list[dict[str, str]], key: str, value: str) -> dict[str, str]:
    for row in rows:
        if row.get(key) == value:
            return row
    return {}


def hypothesis_rows(args: argparse.Namespace) -> list[dict[str, str]]:
    classifier = read_csv(args.physical_classifier)
    hidden = read_csv(args.mercury_hidden)
    narrow = read_csv(args.narrow_diagnostics)
    bridge = read_csv(args.bridge)
    lane_rows = read_csv(args.lane_comparison)
    stress_rows = read_csv(args.o32_stress)
    contrast10025 = read_csv(args.msa10025_line_contrast)
    contrast100004 = read_csv(args.msa100004_line_contrast)

    msa10025 = find_row(classifier, "target_name", "MSA 10025")
    msa301 = find_row(classifier, "target_name", "MSA 301")
    msa100004 = find_row(classifier, "target_name", "MSA 100004")
    mercury_best = hidden[0] if hidden else {}
    mercury_second = hidden[1] if len(hidden) > 1 else {}
    narrow10025 = find_row(narrow, "target_name", "MSA 10025")
    bridge10025 = find_row(bridge, "target_name", "MSA 10025")
    top_lane = lane_rows[0] if lane_rows else {}
    stress_survivors = [
        row for row in stress_rows
        if row.get("o32_read") in {"extreme-o32-survives", "lower-limit-extreme-o32"}
    ]
    oiii5007_10025 = find_row(contrast10025, "line", "OIII_5007")
    oiii5007_100004 = find_row(contrast100004, "line", "OIII_5007")

    rows = [
        {
            "hypothesis_id": "H01",
            "domain": "solar_system_gravity",
            "claim": "Synthetic Mercury calibration recovers a GR-like scaling against GR-generated targets.",
            "current_evidence": (
                f"best hidden-variable row alpha={mercury_best.get('alpha_relativistic_potential')}, "
                f"beta={mercury_best.get('beta_latus_rectum_factor')}, "
                f"gamma={mercury_best.get('gamma_eccentricity')}; "
                f"Venus/Earth/Mars RMS={mercury_best.get('inner_planet_rms_error_arcsec_century')}"
            ),
            "controls": "GR-generated Venus/Earth/Mars values; not independent observations",
            "falsifier": "Synthetic calibration cannot establish empirical validity; require held-out tracking predictions.",
            "next_test": "validate real MESSENGER tracking and reproduce a baseline orbit fit",
            "next_command": "python scripts/inspect_messenger_tracking_pilot.py",
            "survival_score": f"{max(0.0, 1.0 - as_float(mercury_best.get('inner_planet_rms_error_arcsec_century')) / 0.25):.6g}",
            "status": "synthetic_calibration_only",
        },
        {
            "hypothesis_id": "H02",
            "domain": "solar_system_gravity",
            "claim": "Alternative scalings differ from GR-generated planetary targets in the synthetic benchmark.",
            "current_evidence": (
                f"second row alpha={mercury_second.get('alpha_relativistic_potential')}, "
                f"beta={mercury_second.get('beta_latus_rectum_factor')}; "
                f"RMS={mercury_second.get('inner_planet_rms_error_arcsec_century')}"
            ),
            "controls": "Synthetic GR values for Venus; Earth; Mars",
            "falsifier": "Near-GR variant beats the GR-like term after more controls are added.",
            "next_test": "keep as negative-control class for equation discovery",
            "next_command": "python scripts/mercury_equation_sandbox.py",
            "survival_score": f"{max(0.0, 1.0 - as_float(mercury_second.get('inner_planet_rms_error_arcsec_century')) / 0.25):.6g}",
            "status": "synthetic_comparison_only",
        },
        {
            "hypothesis_id": "H03",
            "domain": "jwst_extreme_objects",
            "claim": "MSA 10025 is a dense-cocoon/obscured-AGN follow-up lead within the high-redshift narrow-line ionization-pressure class.",
            "current_evidence": (
                f"lane={msa10025.get('physical_lane')}; "
                f"O32={msa10025.get('o32_oiii_to_oii')}; "
                f"R23={msa10025.get('r23_oxygen_to_hbeta')}; "
                f"OIII/Hbeta={msa10025.get('oiii5007_to_hbeta_model')}; "
                f"trace={msa10025.get('trace_read')}; broad={msa10025.get('broad_read')}; "
                f"top physical lane={top_lane.get('lane')} weight={top_lane.get('posterior_weight_crude')}; "
                f"O32 stress survival={len(stress_survivors)}/{len(stress_rows)}; "
                f"2D OIII5007 contrast SNR={oiii5007_10025.get('contrast_snr_2d')}; "
                f"same-z control OIII5007 contrast SNR={oiii5007_100004.get('contrast_snr_2d')}"
            ),
            "controls": "MSA 100004 same-redshift falsified control; MSA 301 broad-line calibration; 28-target local pass",
            "falsifier": "Line ratios vanish in improved extraction, ordinary low-metallicity models explain all ratios and morphology, or analogs fail catalog/2D controls.",
            "next_test": "use WIDE/JADES analogs to test whether MSA 10025 is exceptional or part of a known strong-[O III]/weak-[O II] population",
            "next_command": "python scripts/build_peak_pair_oxygen_candidates.py --scan WIDE:data/index/wide_spec1d_pilot_scan.csv --scan JADES:data/index/jades_x1d_pilot_scan.csv --out data/index/peak_pair_oxygen_candidates_highz.csv --plot data/derived/peak_pair_oxygen_candidates/peak_pair_scores_highz.png --min-z 3.0 --tolerance-um 0.028",
            "survival_score": f"{min(1.0, 0.25 + as_float(narrow10025.get('narrow_diagnostic_score')) / 5.0):.6g}",
            "status": "active_lead",
        },
        {
            "hypothesis_id": "H04",
            "domain": "jwst_extreme_objects",
            "claim": "MSA 301 is a lower-redshift broad-line/accretion-like calibration source.",
            "current_evidence": (
                f"lane={msa301.get('physical_lane')}; "
                f"trace={msa301.get('trace_read')}; broad={msa301.get('broad_read')}; "
                f"high-ionization max SNR={msa301.get('high_ionization_snr_max')}"
            ),
            "controls": "2D spectral trace; strong-line comparison set; external X-ray/radio check not yet decisive",
            "falsifier": "Broad preference disappears under denser instrumental LSF-aware fit or source contamination explains it.",
            "next_test": "run denser broad-line fit and external catalog crossmatch for MSA 301",
            "next_command": "python scripts/fit_broad_narrow_line_models.py --targets data/index/broad_narrow_target_list.csv --workers 32",
            "survival_score": "0.68",
            "status": "calibration_lead",
        },
        {
            "hypothesis_id": "H05",
            "domain": "jwst_controls",
            "claim": "MSA 100004 is a useful same-redshift false-positive control.",
            "current_evidence": (
                f"lane={msa100004.get('physical_lane')}; "
                f"trace={msa100004.get('trace_read')}; "
                f"OIII/Hbeta={msa100004.get('oiii5007_to_hbeta_model')}"
            ),
            "controls": "same proposal, similar redshift to MSA 10025",
            "falsifier": "A better 2D extraction recovers the expected H-beta/[O III] trace.",
            "next_test": "keep in every classifier as a same-redshift negative control",
            "next_command": "python scripts/check_2d_spectrum_trace.py --s2d data/raw/msa100004-spectrum-products/jw02756-o001_s000100004_nirspec_clear-prism_s2d.fits --z 7.884",
            "survival_score": "0.42",
            "status": "negative_control",
        },
        {
            "hypothesis_id": "H06",
            "domain": "bridge_equation_search",
            "claim": "A useful final-theory candidate must compress residuals across weak gravity, strong gravity, and early-universe object lanes.",
            "current_evidence": (
                f"Mercury recovery is synthetic only; heuristic MSA10025 bridge score={bridge10025.get('bridge_pressure_score')}; "
                "no cross-domain variable discovered yet"
            ),
            "controls": "Solar System; Sgr A* orbits; black-hole shadows; GW ringdowns; JWST high-z spectra; cosmology",
            "falsifier": "Variable only improves one lane or requires independent free parameters for each object.",
            "next_test": "build cross-domain residual feature schema so variables can be compared without prose",
            "next_command": "python scripts/build_hypothesis_ledger.py",
            "survival_score": "0.25",
            "status": "program_hypothesis",
        },
    ]
    rows.sort(key=lambda row: float(row["survival_score"]), reverse=True)
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path) -> None:
    labels = [f"{row['hypothesis_id']} {row['domain']}" for row in rows][::-1]
    scores = [as_float(row["survival_score"]) for row in rows][::-1]
    colors = ["#0f766e" if row["status"] == "active_lead" else "#2563eb" if "survives" in row["status"] else "#64748b" for row in rows][::-1]
    fig, ax = plt.subplots(figsize=(10, 4.8), constrained_layout=True)
    ax.barh(labels, scores, color=colors)
    ax.set_xlim(0, 1)
    ax.set_xlabel("Survival score")
    ax.set_title("Hypothesis Ledger")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--physical-classifier", type=Path, default=Path("data/index/physical_line_classifier.csv"))
    parser.add_argument("--mercury-hidden", type=Path, default=Path("data/index/mercury_hidden_variable_search.csv"))
    parser.add_argument("--narrow-diagnostics", type=Path, default=Path("data/index/narrow_line_diagnostics_wide.csv"))
    parser.add_argument("--bridge", type=Path, default=Path("data/index/bridge_pressure_candidates.csv"))
    parser.add_argument("--lane-comparison", type=Path, default=Path("data/index/msa10025_physical_lane_comparison.csv"))
    parser.add_argument("--o32-stress", type=Path, default=Path("data/index/msa10025_oii_o32_stress_test.csv"))
    parser.add_argument("--msa10025-line-contrast", type=Path, default=Path("data/index/msa10025_diagnostic_2d_line_contrast.csv"))
    parser.add_argument("--msa100004-line-contrast", type=Path, default=Path("data/index/msa100004_diagnostic_2d_line_contrast.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/hypothesis_ledger.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/hypothesis_ledger/hypothesis_survival.png"))
    args = parser.parse_args()

    rows = hypothesis_rows(args)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    for row in rows:
        print(f"{row['hypothesis_id']} score={float(row['survival_score']):.2f} {row['status']} :: {row['claim']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
