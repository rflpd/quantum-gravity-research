#!/usr/bin/env python3
"""Score candidate image cutouts for red, compact JWST counterparts."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np


FILTERS = ("F277W", "F356W", "F444W")


def as_float(value: str) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutouts", type=Path, default=Path("data/index/top_candidate_image_cutouts.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/candidate_image_feature_scores.csv"))
    args = parser.parse_args()

    grouped: dict[str, dict[str, dict[str, str]]] = defaultdict(dict)
    metadata: dict[str, dict[str, str]] = {}
    rgb_paths: dict[str, str] = {}
    with args.cutouts.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["filter"] in FILTERS:
                grouped[row["msa_id"]][row["filter"]] = row
                metadata[row["msa_id"]] = row
            elif row["filter"] == "RGB_F444W_F356W_F277W" and row["status"] == "ok":
                rgb_paths[row["msa_id"]] = row["png_path"]

    rows = []
    for msa_id, by_filter in grouped.items():
        meta = metadata[msa_id]
        has_full_rgb = all(f in by_filter and by_filter[f]["status"] == "ok" for f in FILTERS)
        z = as_float(meta["z_spec"])
        line_snr = as_float(meta["max_line_snr"])

        center = {f: as_float(by_filter.get(f, {}).get("center_3px_sum", "")) for f in FILTERS}
        peak = {f: as_float(by_filter.get(f, {}).get("peak_flux", "")) for f in FILTERS}
        p95 = {f: as_float(by_filter.get(f, {}).get("p95_flux", "")) for f in FILTERS}

        eps = 1e-12
        red_f444_f277 = center["F444W"] / (center["F277W"] + eps) if has_full_rgb else np.nan
        red_f444_f356 = center["F444W"] / (center["F356W"] + eps) if has_full_rgb else np.nan
        compact_f444 = center["F444W"] / (9.0 * p95["F444W"] + eps) if has_full_rgb else np.nan

        high_z_bonus = max(0.0, min(40.0, (z - 3.0) * 8.0)) if np.isfinite(z) else 0.0
        red_bonus = 25.0 * max(0.0, min(2.0, red_f444_f277 - 1.0)) if np.isfinite(red_f444_f277) else 0.0
        compact_bonus = 20.0 * max(0.0, min(2.0, compact_f444 - 0.6)) if np.isfinite(compact_f444) else 0.0
        line_bonus = min(35.0, max(0.0, line_snr / 3.0)) if np.isfinite(line_snr) else 0.0
        coverage_bonus = 20.0 if has_full_rgb else -20.0
        image_priority_score = high_z_bonus + red_bonus + compact_bonus + line_bonus + coverage_bonus

        rows.append(
            {
                "image_priority_score": round(image_priority_score, 3),
                "msa_id": msa_id,
                "multiband_id": meta["multiband_id"],
                "ra": meta["ra"],
                "dec": meta["dec"],
                "z_spec": meta["z_spec"],
                "max_line_snr": meta["max_line_snr"],
                "top_line": meta["top_line"],
                "has_full_rgb_cutout": str(has_full_rgb).lower(),
                "center_f277w": center["F277W"],
                "center_f356w": center["F356W"],
                "center_f444w": center["F444W"],
                "red_f444w_over_f277w": red_f444_f277,
                "red_f444w_over_f356w": red_f444_f356,
                "compactness_f444w_center_over_p95_area": compact_f444,
                "peak_f444w": peak["F444W"],
                "rgb_png": rgb_paths.get(msa_id, "") if has_full_rgb else "",
                "read": classify(z, red_f444_f277, compact_f444, line_snr, has_full_rgb),
            }
        )

    rows.sort(key=lambda row: float(row["image_priority_score"]), reverse=True)
    fieldnames = list(rows[0].keys()) if rows else []
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {args.out}")
    for row in rows[:8]:
        print(
            f"MSA {row['msa_id']:>6} score={row['image_priority_score']:>7} "
            f"z={float(row['z_spec']):.3f} red444/277={float(row['red_f444w_over_f277w']):.2f} "
            f"lineSNR={float(row['max_line_snr']):.1f} {row['read']}"
        )
    return 0


def classify(z: float, red_ratio: float, compactness: float, line_snr: float, covered: bool) -> str:
    if not covered:
        return "needs another NIRCam pointing"
    tags = []
    if np.isfinite(z) and z >= 7.0:
        tags.append("very-high-z")
    elif np.isfinite(z) and z >= 5.0:
        tags.append("high-z")
    if np.isfinite(red_ratio) and red_ratio >= 2.0:
        tags.append("red-longwave-counterpart")
    if np.isfinite(compactness) and compactness >= 1.0:
        tags.append("compact-centered-source")
    if np.isfinite(line_snr) and line_snr >= 25.0:
        tags.append("strong-line-spectrum")
    return ";".join(tags) if tags else "comparison-source"


if __name__ == "__main__":
    raise SystemExit(main())
