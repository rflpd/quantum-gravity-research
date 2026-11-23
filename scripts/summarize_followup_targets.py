#!/usr/bin/env python3
"""Combine candidate rankings, downloaded spectra, and line scans."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/space_thing_candidates.csv"))
    parser.add_argument("--downloads", type=Path, default=Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv"))
    parser.add_argument("--line-scan", type=Path, default=Path("data/index/top_candidate_line_scan.csv"))
    parser.add_argument("--xray", type=Path, default=Path("data/index/top_candidate_xray_crossmatch.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/followup_targets.csv"))
    args = parser.parse_args()

    candidates = {row["msa_id"]: row for row in read_csv(args.candidates)}
    downloads = read_csv(args.downloads)
    line_rows = read_csv(args.line_scan)
    xray_rows = read_csv(args.xray) if args.xray.exists() else []

    spectrum_to_msa = {}
    for row in downloads:
        spectrum_to_msa[row["productFilename"]] = row["msa_id"]

    by_msa: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in line_rows:
        msa = spectrum_to_msa.get(row["spectrum"])
        if msa:
            by_msa[msa].append(row)

    xray_by_msa: dict[str, bool] = defaultdict(bool)
    for row in xray_rows:
        if row.get("match_status") == "match":
            xray_by_msa[row["candidate_msa_id"]] = True

    out_rows = []
    for msa, rows in by_msa.items():
        candidate = candidates[msa]
        rows.sort(key=lambda row: float(row["peak_snr_over_local_baseline"]), reverse=True)
        max_snr = float(rows[0]["peak_snr_over_local_baseline"])
        strong_lines = [
            row["line"]
            for row in rows
            if float(row["peak_snr_over_local_baseline"]) >= 10.0
            and float(row["integrated_excess_flux_wave_units"]) > 0
        ]
        unique_strong = sorted(set(strong_lines))
        followup_score = int(candidate["frontier_score"]) + min(int(max_snr), 100) + 25 * int(xray_by_msa[msa])
        if float(candidate["z_spec"]) >= 7:
            followup_score += 25
        if len(unique_strong) >= 3:
            followup_score += 20
        out_rows.append(
            {
                "followup_score": str(followup_score),
                "msa_id": msa,
                "multiband_id": candidate["multiband_id"],
                "ra": candidate["ra"],
                "dec": candidate["dec"],
                "z_spec": candidate["z_spec"],
                "frontier_score": candidate["frontier_score"],
                "xray_match": "yes" if xray_by_msa[msa] else "no",
                "max_line_snr": f"{max_snr:.3f}",
                "top_line": rows[0]["line"],
                "top_line_peak_um": rows[0]["peak_wave_um"],
                "strong_positive_lines": ";".join(unique_strong),
                "candidate_reason": candidate["candidate_reason"],
                "recommended_next_step": recommend(candidate, xray_by_msa[msa], unique_strong),
            }
        )

    out_rows.sort(key=lambda row: int(row["followup_score"]), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "followup_score",
        "msa_id",
        "multiband_id",
        "ra",
        "dec",
        "z_spec",
        "frontier_score",
        "xray_match",
        "max_line_snr",
        "top_line",
        "top_line_peak_um",
        "strong_positive_lines",
        "candidate_reason",
        "recommended_next_step",
    ]
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Wrote {len(out_rows)} follow-up targets to {args.out}")
    for row in out_rows[:15]:
        print(
            f"score={row['followup_score']} msa={row['msa_id']} z={row['z_spec']} "
            f"max_snr={row['max_line_snr']} top={row['top_line']} "
            f"next={row['recommended_next_step']}"
        )
    return 0


def recommend(candidate: dict[str, str], xray_match: bool, lines: list[str]) -> str:
    z = float(candidate["z_spec"])
    if z >= 7 and len(lines) >= 2:
        return "inspect spectrum and query image/cutout products"
    if xray_match:
        return "prioritize as accretion-confirmed candidate"
    if len(lines) >= 3:
        return "fit emission lines and compare morphology"
    return "keep as lower-priority spectral candidate"


if __name__ == "__main__":
    raise SystemExit(main())
