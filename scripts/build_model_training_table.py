#!/usr/bin/env python3
"""Build an AI-ready evidence table from the current JWST pilot data."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def keyed(path: Path, key: str) -> dict[str, dict[str, str]]:
    return {str(int(row[key])): row for row in read_csv(path) if row.get(key)}


def to_float(value: str | None, default: float = 0.0) -> float:
    try:
        return float(value) if value not in (None, "") else default
    except ValueError:
        return default


def aggregate_variability(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[str(int(row["msa_id"]))].append(row)

    out = {}
    for msa_id, group in grouped.items():
        best = max(group, key=lambda row: abs(to_float(row.get("flux_difference_snr"))))
        flags = sorted(set(row.get("variability_flag", "") for row in group if row.get("variability_flag")))
        out[msa_id] = {
            "max_abs_two_epoch_snr": f"{abs(to_float(best.get('flux_difference_snr'))):.6g}",
            "max_abs_two_epoch_filter": best.get("filter", ""),
            "max_abs_two_epoch_signed_snr": best.get("flux_difference_snr", ""),
            "max_abs_two_epoch_ratio": best.get("late_over_early_flux_ratio", ""),
            "rest_frame_epoch_delta_days": best.get("rest_frame_epoch_delta_days", ""),
            "two_epoch_flags": ";".join(flags),
        }
    return out


def aggregate_astrometry(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[str(int(row["msa_id"]))].append(row)
    out = {}
    for msa_id, group in grouped.items():
        supported = sum(1 for row in group if row.get("same_source_read") == "same-source-supported")
        plausible = sum(1 for row in group if row.get("same_source_read") == "same-source-plausible")
        mismatch = sum(1 for row in group if "mismatch" in row.get("same_source_read", ""))
        max_sep = max((to_float(row.get("epoch_centroid_separation_arcsec")) for row in group), default=0.0)
        if mismatch:
            read = "some-centroid-mismatch-or-contamination"
        elif supported == len(group):
            read = "all-filters-same-source-supported"
        elif supported + plausible == len(group):
            read = "all-filters-same-source-plausible"
        else:
            read = "not-fully-validated"
        out[msa_id] = {
            "same_source_supported_filters": str(supported),
            "same_source_plausible_filters": str(plausible),
            "same_source_mismatch_filters": str(mismatch),
            "max_epoch_centroid_sep_arcsec": f"{max_sep:.6g}",
            "same_source_summary": read,
        }
    return out


def aggregate_variability_sensitivity(rows: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[str(int(row["msa_id"]))].append(row)
    out = {}
    for msa_id, group in grouped.items():
        best = max(group, key=lambda row: abs(to_float(row.get("median_diff_snr"))))
        reads = sorted(set(row.get("validation_read", "") for row in group if row.get("validation_read")))
        out[msa_id] = {
            "variability_sensitivity_best_filter": best.get("filter", ""),
            "variability_sensitivity_median_snr": best.get("median_diff_snr", ""),
            "variability_sensitivity_read": ";".join(reads),
        }
    return out


def label(row: dict[str, str]) -> str:
    target_kind = row.get("target_kind", "")
    status = row.get("status", "")
    if "published_black_hole_anchor" in target_kind or "black_hole_anchor" in status:
        return "external_confirmed_black_hole_anchor"
    if "black_hole_candidate" in target_kind or "black_hole_candidate" in status:
        return "external_black_hole_candidate_anchor"
    z = to_float(row.get("z_spec"))
    science = row.get("science_read", "")
    if z >= 7 and "strong-continuum-tested-line-complex" in science and "red-compact" in science:
        return "frontier_high_z_candidate"
    if z >= 7 and "red-compact" in science:
        return "frontier_red_high_z_comparison"
    if "strong-continuum-tested-line-complex" in science:
        return "line_strong_comparison"
    return "comparison_or_low_evidence"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", type=Path, default=Path("data/index/frontier_targets.csv"))
    parser.add_argument("--image", type=Path, default=Path("data/index/candidate_image_feature_scores.csv"))
    parser.add_argument("--linefit", type=Path, default=Path("data/index/candidate_line_complex_fits.csv"))
    parser.add_argument("--lightwave", type=Path, default=Path("data/index/light_wave_structure.csv"))
    parser.add_argument("--variability", type=Path, default=Path("data/index/two_epoch_light_changes.csv"))
    parser.add_argument("--astrometry", type=Path, default=Path("data/index/epoch_astrometry_validation.csv"))
    parser.add_argument("--variability-sensitivity", type=Path, default=Path("data/index/variability_sensitivity_summary.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/model_training_table.csv"))
    args = parser.parse_args()

    image = keyed(args.image, "msa_id")
    linefit = keyed(args.linefit, "msa_id")
    lightwave = keyed(args.lightwave, "msa_id")
    variability = aggregate_variability(read_csv(args.variability))
    astrometry = aggregate_astrometry(read_csv(args.astrometry))
    sensitivity = aggregate_variability_sensitivity(read_csv(args.variability_sensitivity))

    rows = []
    for target in read_csv(args.frontier):
        msa_id = str(int(target["msa_id"])) if target.get("msa_id") else ""
        merged = {
            "training_label": label(target),
            "target_name": target.get("target_name", ""),
            "target_kind": target.get("target_kind", ""),
            "msa_id": msa_id,
            "multiband_id": target.get("multiband_id", ""),
            "ra": target.get("ra", ""),
            "dec": target.get("dec", ""),
            "z_spec": target.get("z_spec", ""),
            "frontier_target_score": target.get("frontier_target_score", ""),
            "science_read": target.get("science_read", ""),
            "status": target.get("status", ""),
            "xray_match": target.get("xray_match", ""),
        }
        if msa_id:
            merged.update(prefix("image_", image.get(msa_id, {})))
            merged.update(prefix("linefit_", linefit.get(msa_id, {})))
            merged.update(prefix("lightwave_", lightwave.get(msa_id, {})))
            merged.update(prefix("twepoch_", variability.get(msa_id, {})))
            merged.update(prefix("astrometry_", astrometry.get(msa_id, {})))
            merged.update(prefix("varsens_", sensitivity.get(msa_id, {})))
        rows.append(merged)

    fieldnames = sorted({key for row in rows for key in row})
    preferred = [
        "training_label",
        "target_name",
        "target_kind",
        "msa_id",
        "multiband_id",
        "ra",
        "dec",
        "z_spec",
        "frontier_target_score",
        "science_read",
        "status",
        "xray_match",
    ]
    fieldnames = preferred + [name for name in fieldnames if name not in preferred]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {args.out} ({len(rows)} rows)")
    for row in rows[:12]:
        print(f"{row['target_name']:>16} {row['training_label']} score={row['frontier_target_score']}")
    return 0


def prefix(prefix_text: str, row: dict[str, str]) -> dict[str, str]:
    skip = {"msa_id", "multiband_id", "ra", "dec", "z_spec"}
    return {prefix_text + key: value for key, value in row.items() if key not in skip}


if __name__ == "__main__":
    raise SystemExit(main())
