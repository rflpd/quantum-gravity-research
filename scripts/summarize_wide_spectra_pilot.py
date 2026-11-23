#!/usr/bin/env python3
"""Collapse WIDE spectrum scans to one row per target."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path


def as_float(row: dict[str, str], key: str, default: float = 0.0) -> float:
    try:
        value = row.get(key, "")
        return float(value) if value != "" else default
    except ValueError:
        return default


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "target_name",
        "ra",
        "dec",
        "n_spectra",
        "best_filename",
        "best_read",
        "best_max_positive_snr",
        "best_max_positive_snr_wave_um",
        "best_n_peaks_snr_gt_4",
        "median_max_positive_snr",
        "red_blue_flux_ratio_median",
        "nod_agreement_read",
        "reads_seen",
        "top_peak_wave_um_snr",
        "followup_priority",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def priority_for(best: dict[str, str], n_spectra: int, snr_values: list[float]) -> str:
    read = best.get("read", "")
    peaks = int(as_float(best, "n_peaks_snr_gt_4"))
    max_snr = as_float(best, "max_positive_snr")
    if read == "multi-peak-strong-line-candidate" and peaks >= 6 and min(snr_values) >= 8:
        return "strong-line-control-high-priority"
    if read == "multi-peak-strong-line-candidate" and max_snr >= 15:
        return "strong-line-control"
    if read == "red-continuum-control-or-dust-candidate":
        return "red-continuum-control"
    if n_spectra >= 2 and max_snr >= 8:
        return "single-line-or-check"
    return "baseline-comparison"


def summarize(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row.get("target_name", "")].append(row)

    out_rows = []
    for target, target_rows in grouped.items():
        target_rows.sort(key=lambda row: as_float(row, "max_positive_snr"), reverse=True)
        best = target_rows[0]
        snr_values = [as_float(row, "max_positive_snr") for row in target_rows]
        red_blue_values = [
            as_float(row, "red_blue_flux_ratio", default=float("nan"))
            for row in target_rows
            if row.get("red_blue_flux_ratio")
        ]
        reads = Counter(row.get("read", "") for row in target_rows)
        nod_agreement = "same-read" if len(reads) == 1 else "mixed-read"
        out_rows.append(
            {
                "target_name": target,
                "ra": best.get("ra", ""),
                "dec": best.get("dec", ""),
                "n_spectra": str(len(target_rows)),
                "best_filename": best.get("filename", ""),
                "best_read": best.get("read", ""),
                "best_max_positive_snr": f"{as_float(best, 'max_positive_snr'):.6g}",
                "best_max_positive_snr_wave_um": best.get("max_positive_snr_wave_um", ""),
                "best_n_peaks_snr_gt_4": best.get("n_peaks_snr_gt_4", ""),
                "median_max_positive_snr": f"{sorted(snr_values)[len(snr_values) // 2]:.6g}",
                "red_blue_flux_ratio_median": f"{sorted(red_blue_values)[len(red_blue_values) // 2]:.6g}"
                if red_blue_values
                else "",
                "nod_agreement_read": nod_agreement,
                "reads_seen": ";".join(f"{key}:{value}" for key, value in sorted(reads.items())),
                "top_peak_wave_um_snr": best.get("top_peak_wave_um_snr", ""),
                "followup_priority": priority_for(best, len(target_rows), snr_values),
            }
        )

    out_rows.sort(
        key=lambda row: (
            row["followup_priority"] != "strong-line-control-high-priority",
            row["followup_priority"] != "strong-line-control",
            -as_float(row, "best_max_positive_snr"),
            row["target_name"],
        )
    )
    return out_rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", type=Path, default=Path("data/index/wide_spectra_pilot_scan.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/wide_spectra_pilot_unique_targets.csv"))
    args = parser.parse_args()

    rows = read_rows(args.scan)
    out_rows = summarize(rows)
    write_rows(args.out, out_rows)

    counts = Counter(row["followup_priority"] for row in out_rows)
    print(f"wrote {len(out_rows)} unique targets to {args.out}")
    for key, value in sorted(counts.items()):
        print(f"{key}: {value}")
    print("top targets:")
    for row in out_rows[:15]:
        print(
            f"{row['target_name']:>24} snr={float(row['best_max_positive_snr']):6.2f} "
            f"peaks={row['best_n_peaks_snr_gt_4']:>2} {row['followup_priority']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
