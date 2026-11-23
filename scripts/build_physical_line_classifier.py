#!/usr/bin/env python3
"""Classify candidate spectra with simple, reproducible narrow-line diagnostics."""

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


def positive_flux(row: dict[str, str], min_snr: float = 2.0) -> float:
    snr = as_float(row.get("peak_snr_over_local_baseline"))
    flux = as_float(row.get("integrated_excess_flux_wave_units"))
    if snr < min_snr or flux <= 0:
        return 0.0
    return flux


def by_spectrum_and_line(rows: list[dict[str, str]]) -> dict[tuple[str, str], dict[str, str]]:
    return {(row.get("spectrum", ""), row.get("line", "")): row for row in rows}


def target_spectrum_name(path: str) -> str:
    return Path(path).name


def safe_ratio(num: float, den: float) -> float:
    return num / den if den > 0 else 0.0


def classify(row: dict[str, str]) -> tuple[str, str]:
    o32 = as_float(row["o32_oiii_to_oii"])
    r23 = as_float(row["r23_oxygen_to_hbeta"])
    o3hb = as_float(row["oiii5007_to_hbeta_model"])
    high_ion = as_float(row["high_ionization_snr_max"])
    broad_read = row["broad_read"]
    trace_read = row["trace_read"]
    z = as_float(row["redshift"])
    oxygen_read = row.get("oxygen_signature_read", "")

    if trace_read == "2d-trace-not-supported":
        return "falsified_or_control", "expected H-beta/[O III] trace failed 2D support"
    if "broad-hbeta-supported" in broad_read:
        return "broad_line_calibration", "broad H-beta improves model; use as accretion-like calibration"
    if high_ion >= 4:
        return "hard_radiation_followup", "possible high-ionization UV/optical line flag"
    if z >= 7 and o3hb >= 6 and o32 >= 10 and oxygen_read == "strong-oiii-weak-oii":
        return (
            "dense_cocoon_or_obscured_agn_followup",
            "high-z, high-O32 narrow-line object with strong 2D [O III] and weak [O II]",
        )
    if z >= 7 and o3hb >= 6 and o32 >= 10:
        return "extreme_ionization_parameter_candidate", "high-z, high [O III]/H-beta, very high O32"
    if z >= 7 and o3hb >= 6:
        return "high_z_extreme_oiii_candidate", "high-z with strong [O III] relative to H-beta"
    if r23 >= 10 and o3hb >= 4:
        return "extreme_emission_line_galaxy_like", "oxygen lines dominate Balmer line in low-resolution spectrum"
    return "ordinary_or_ambiguous_line_emitter", "current crude ratios do not isolate a special lane"


def build_rows(args: argparse.Namespace) -> list[dict[str, str]]:
    line_rows = by_spectrum_and_line(read_csv(args.line_scan))
    broad_rows = read_csv(args.broad_narrow)
    trace_by_target = {row.get("target_name", ""): row for row in read_csv(args.trace)}
    physical_by_target = {row.get("target_name", ""): row for row in read_csv(args.physical)}
    contrast_by_target = {
        row.get("target_name", ""): row
        for row in read_csv(args.contrast_summary)
        if row.get("instrument_label") == "clear-prism" or row.get("target_name", "").startswith("MSA")
    }

    rows = []
    for broad in broad_rows:
        target = broad["target_name"]
        spectrum = target_spectrum_name(broad["spectrum"])
        flux = {line: positive_flux(line_rows.get((spectrum, line), {})) for line in [
            "OII_3727",
            "NeV_3426",
            "CIV_1549",
            "HeII_1640",
            "CIII_1909",
            "H_gamma",
            "H_beta",
            "OIII_4959",
            "OIII_5007",
            "H_alpha",
        ]}
        snr = {
            line: as_float(line_rows.get((spectrum, line), {}).get("peak_snr_over_local_baseline"))
            for line in flux
        }

        oiii = flux["OIII_4959"] + flux["OIII_5007"]
        o32 = safe_ratio(oiii, flux["OII_3727"])
        r23 = safe_ratio(flux["OII_3727"] + oiii, flux["H_beta"])
        oiii_hbeta_scan = safe_ratio(flux["OIII_5007"], flux["H_beta"])
        hgamma_hbeta = safe_ratio(flux["H_gamma"], flux["H_beta"])
        halpha_hbeta = safe_ratio(flux["H_alpha"], flux["H_beta"])
        high_ion_snr = max(snr["NeV_3426"], snr["CIV_1549"], snr["HeII_1640"], snr["CIII_1909"])
        trace = trace_by_target.get(target, {})
        physical = physical_by_target.get(target, {})
        contrast = contrast_by_target.get(target, {})
        oiii5007_contrast = as_float(contrast.get("oiii5007_contrast_snr"))
        oiii4959_contrast = as_float(contrast.get("oiii4959_contrast_snr"))
        oii_contrast = as_float(contrast.get("oii3727_contrast_snr"))
        o3hb_model = as_float(broad.get("oiii_5007_to_hbeta_narrow"))
        dense_cocoon_score = 0.0
        if as_float(broad["z"]) >= 7:
            dense_cocoon_score += 0.25
        dense_cocoon_score += 0.20 * min(max((o3hb_model - 4.0) / 6.0, 0.0), 1.0)
        dense_cocoon_score += 0.20 * min(max((o32 - 8.0) / 32.0, 0.0), 1.0)
        dense_cocoon_score += 0.25 if contrast.get("oxygen_signature_read") == "strong-oiii-weak-oii" else 0.0
        dense_cocoon_score += 0.10 if broad.get("broad_read", "") == "narrow-model-sufficient" else 0.0

        out = {
            "target_name": target,
            "redshift": broad["z"],
            "spectrum": broad["spectrum"],
            "trace_read": trace.get("trace_read", ""),
            "broad_read": broad.get("broad_read", ""),
            "best_current_explanation": physical.get("best_explanation", ""),
            "o32_oiii_to_oii": f"{o32:.6g}" if o32 else "",
            "r23_oxygen_to_hbeta": f"{r23:.6g}" if r23 else "",
            "oiii5007_to_hbeta_scan": f"{oiii_hbeta_scan:.6g}" if oiii_hbeta_scan else "",
            "oiii5007_to_hbeta_model": broad.get("oiii_5007_to_hbeta_narrow", ""),
            "oiii5007_to_4959_model": broad.get("oiii_5007_to_4959_narrow", ""),
            "hgamma_to_hbeta_scan": f"{hgamma_hbeta:.6g}" if hgamma_hbeta else "",
            "halpha_to_hbeta_scan": f"{halpha_hbeta:.6g}" if halpha_hbeta else "",
            "oii_snr": f"{snr['OII_3727']:.6g}" if snr["OII_3727"] else "",
            "hbeta_snr": f"{snr['H_beta']:.6g}" if snr["H_beta"] else "",
            "oiii5007_snr": f"{snr['OIII_5007']:.6g}" if snr["OIII_5007"] else "",
            "neV_snr": f"{snr['NeV_3426']:.6g}" if snr["NeV_3426"] else "",
            "civ_snr": f"{snr['CIV_1549']:.6g}" if snr["CIV_1549"] else "",
            "heii_snr": f"{snr['HeII_1640']:.6g}" if snr["HeII_1640"] else "",
            "ciii_snr": f"{snr['CIII_1909']:.6g}" if snr["CIII_1909"] else "",
            "high_ionization_snr_max": f"{high_ion_snr:.6g}" if high_ion_snr else "",
            "oiii5007_contrast_snr_2d": f"{oiii5007_contrast:.6g}" if oiii5007_contrast else "",
            "oiii4959_contrast_snr_2d": f"{oiii4959_contrast:.6g}" if oiii4959_contrast else "",
            "oii3727_contrast_snr_2d": f"{oii_contrast:.6g}" if oii_contrast else "",
            "oxygen_signature_read": contrast.get("oxygen_signature_read", ""),
            "dense_cocoon_obscured_agn_score": f"{dense_cocoon_score:.6g}",
        }
        lane, reason = classify(out)
        out["physical_lane"] = lane
        out["reason"] = reason
        rows.append(out)

    lane_priority = {
        "dense_cocoon_or_obscured_agn_followup": 6,
        "extreme_ionization_parameter_candidate": 5,
        "high_z_extreme_oiii_candidate": 4,
        "broad_line_calibration": 3,
        "hard_radiation_followup": 2,
        "extreme_emission_line_galaxy_like": 1,
    }
    rows.sort(
        key=lambda row: (
            lane_priority.get(row["physical_lane"], 0),
            as_float(row.get("redshift")),
            as_float(row.get("oiii5007_to_hbeta_model")),
        ),
        reverse=True,
    )
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path, limit: int) -> None:
    selected = rows[:limit]
    if not selected:
        return
    names = [row["target_name"] for row in selected][::-1]
    o3hb = [as_float(row["oiii5007_to_hbeta_model"]) for row in selected][::-1]
    o32 = [min(as_float(row["o32_oiii_to_oii"]), 50.0) for row in selected][::-1]
    y = np.arange(len(selected))
    fig, ax = plt.subplots(figsize=(10, max(4.5, 0.36 * len(selected))), constrained_layout=True)
    ax.barh(y - 0.18, o3hb, height=0.34, color="#2563eb", label="[O III]5007/H-beta model")
    ax.barh(y + 0.18, o32, height=0.34, color="#dc2626", label="O32 scan, capped at 50")
    ax.set_yticks(y, names)
    ax.set_xlabel("Ratio")
    ax.set_title("Crude Narrow-Line Physical Diagnostics")
    ax.grid(axis="x", alpha=0.2)
    ax.legend(fontsize=8)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--line-scan", type=Path, default=Path("data/index/top_candidate_line_scan.csv"))
    parser.add_argument("--broad-narrow", type=Path, default=Path("data/index/broad_narrow_line_model_comparison_wide.csv"))
    parser.add_argument("--trace", type=Path, default=Path("data/index/spectrum_2d_trace_evidence.csv"))
    parser.add_argument("--physical", type=Path, default=Path("data/index/candidate_physical_state_fits.csv"))
    parser.add_argument("--contrast-summary", type=Path, default=Path("data/index/2d_line_contrast_sample_summary.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/physical_line_classifier.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/physical_line_classifier/line_ratio_diagnostics.png"))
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
    for row in rows[:16]:
        print(
            f"{row['target_name']:>10} z={float(row['redshift']):5.2f} "
            f"{row['physical_lane']} O32={row['o32_oiii_to_oii'] or '-'} "
            f"O3Hb={row['oiii5007_to_hbeta_model'] or '-'} :: {row['reason']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
