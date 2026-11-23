#!/usr/bin/env python3
"""Infer [O III] doublet candidates from precomputed spectral peak lists."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


OIII_4959 = 0.4959
OIII_5007 = 0.5007
OII_3727 = 0.3727
H_BETA = 0.4861


def read_csv(path: Path) -> list[dict[str, str]]:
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


def parse_peaks(text: str) -> list[tuple[float, float]]:
    peaks = []
    for item in (text or "").split(";"):
        if ":" not in item:
            continue
        wave, snr = item.split(":", 1)
        peaks.append((as_float(wave, np.nan), as_float(snr, np.nan)))
    return [(wave, snr) for wave, snr in peaks if np.isfinite(wave) and np.isfinite(snr)]


def nearest_peak(
    peaks: list[tuple[float, float]],
    expected: float,
    tolerance_um: float,
    exclude_wave: float | None = None,
    min_separation_um: float = 0.0,
) -> tuple[float, float, float]:
    candidates = [
        peak for peak in peaks
        if exclude_wave is None or abs(peak[0] - exclude_wave) >= min_separation_um
    ]
    if not candidates:
        return np.nan, np.nan, np.nan
    best = min(candidates, key=lambda item: abs(item[0] - expected))
    delta = abs(best[0] - expected)
    if delta > tolerance_um:
        return np.nan, np.nan, delta
    return best[0], best[1], delta


def candidate_rows(
    scan_rows: list[dict[str, str]],
    source_label: str,
    tolerance_um: float,
    min_z: float,
    max_z: float,
    min_doublet_separation_um: float,
) -> list[dict[str, str]]:
    rows = []
    for row in scan_rows:
        peaks = parse_peaks(row.get("top_peak_wave_um_snr", ""))
        if len(peaks) < 2:
            continue
        for wave5007, snr5007 in peaks:
            z = wave5007 / OIII_5007 - 1.0
            if z < min_z or z > max_z:
                continue
            expected4959 = OIII_4959 * (1.0 + z)
            wave4959, snr4959, delta4959 = nearest_peak(
                peaks,
                expected4959,
                tolerance_um,
                exclude_wave=wave5007,
                min_separation_um=min_doublet_separation_um,
            )
            if not np.isfinite(snr4959):
                continue
            expected_oii = OII_3727 * (1.0 + z)
            expected_hbeta = H_BETA * (1.0 + z)
            _wave_oii, snr_oii, delta_oii = nearest_peak(peaks, expected_oii, tolerance_um)
            _wave_hbeta, snr_hbeta, delta_hbeta = nearest_peak(peaks, expected_hbeta, tolerance_um)
            ratio = snr5007 / snr4959 if snr4959 > 0 else np.nan
            ratio_penalty = min(abs(ratio - 2.98), 6.0) if np.isfinite(ratio) else 6.0
            weak_oii_bonus = 2.0 if not np.isfinite(snr_oii) or snr_oii < 3 else -0.5 * snr_oii
            score = snr5007 + 0.6 * snr4959 + weak_oii_bonus - 0.4 * ratio_penalty
            if snr5007 >= 8 and snr4959 >= 4 and (not np.isfinite(snr_oii) or snr_oii < 3):
                read = "strong-oiii-weak-oii-peak-pair"
            elif snr5007 >= 8 and snr4959 >= 4:
                read = "strong-oiii-peak-pair"
            elif snr5007 >= 5 and snr4959 >= 3:
                read = "moderate-oiii-peak-pair"
            else:
                read = "weak-oiii-peak-pair"
            rows.append(
                {
                    "source_label": source_label,
                    "target_name": row.get("target_name", ""),
                    "filename": row.get("filename", ""),
                    "extraction": row.get("extraction", ""),
                    "best_z_from_o3_5007": f"{z:.6g}",
                    "o3_5007_wave_um": f"{wave5007:.6g}",
                    "o3_5007_peak_snr": f"{snr5007:.6g}",
                    "o3_4959_expected_um": f"{expected4959:.6g}",
                    "o3_4959_wave_um": f"{wave4959:.6g}",
                    "o3_4959_peak_snr": f"{snr4959:.6g}",
                    "o3_doublet_snr_ratio": f"{ratio:.6g}" if np.isfinite(ratio) else "",
                    "hbeta_expected_um": f"{expected_hbeta:.6g}",
                    "hbeta_peak_snr": f"{snr_hbeta:.6g}" if np.isfinite(snr_hbeta) else "",
                    "oii_expected_um": f"{expected_oii:.6g}",
                    "oii_peak_snr": f"{snr_oii:.6g}" if np.isfinite(snr_oii) else "",
                    "peak_pair_score": f"{score:.6g}",
                    "read": read,
                    "parent_read": row.get("read", ""),
                    "parent_max_snr": row.get("max_positive_snr", ""),
                    "parent_red_blue_flux_ratio": row.get("red_blue_flux_ratio", ""),
                    "delta4959_um": f"{delta4959:.6g}",
                    "delta_oii_um": f"{delta_oii:.6g}" if np.isfinite(delta_oii) else "",
                    "delta_hbeta_um": f"{delta_hbeta:.6g}" if np.isfinite(delta_hbeta) else "",
                }
            )
    rows.sort(key=lambda item: as_float(item.get("peak_pair_score")), reverse=True)
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path, top: int) -> None:
    selected = rows[:top]
    if not selected:
        return
    labels = [f"{row['source_label']} {row['target_name']}" for row in selected][::-1]
    scores = [as_float(row["peak_pair_score"]) for row in selected][::-1]
    colors = ["#b91c1c" if row["read"] == "strong-oiii-weak-oii-peak-pair" else "#2563eb" for row in selected][::-1]
    fig, ax = plt.subplots(figsize=(10, max(4.8, 0.36 * len(selected))), constrained_layout=True)
    ax.barh(labels, scores, color=colors)
    ax.set_xlabel("Peak-pair oxygen score")
    ax.set_title("Blind [O III] Peak-Pair Candidates")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", action="append", required=True, help="LABEL:PATH to a scan CSV.")
    parser.add_argument("--out", type=Path, default=Path("data/index/peak_pair_oxygen_candidates.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/peak_pair_oxygen_candidates/peak_pair_scores.png"))
    parser.add_argument("--tolerance-um", type=float, default=0.035)
    parser.add_argument("--min-z", type=float, default=3.0)
    parser.add_argument("--max-z", type=float, default=9.4)
    parser.add_argument("--min-doublet-separation-um", type=float, default=0.018)
    parser.add_argument("--plot-top", type=int, default=30)
    args = parser.parse_args()

    rows = []
    for item in args.scan:
        label, path = item.split(":", 1)
        rows.extend(
            candidate_rows(
                read_csv(Path(path)),
                label,
                args.tolerance_um,
                args.min_z,
                args.max_z,
                args.min_doublet_separation_um,
            )
        )
    rows.sort(key=lambda item: as_float(item.get("peak_pair_score")), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = list(rows[0].keys()) if rows else ["target_name"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    plot_rows(rows, args.plot, args.plot_top)

    print(f"wrote {len(rows)} rows to {args.out}")
    print(f"wrote plot to {args.plot}")
    for row in rows[:25]:
        print(
            f"{row['source_label']:>5} {row['target_name']:>24} z={row['best_z_from_o3_5007']:>7} "
            f"score={row['peak_pair_score']:>7} O5007={row['o3_5007_peak_snr']:>6} "
            f"O4959={row['o3_4959_peak_snr']:>6} OII={row['oii_peak_snr'] or '-':>6} {row['read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
