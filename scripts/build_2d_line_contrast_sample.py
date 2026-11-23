#!/usr/bin/env python3
"""Run local-sideband 2D line-contrast scoring across downloaded s2d spectra."""

from __future__ import annotations

import argparse
import csv
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from check_2d_line_contrast import (
    DIAGNOSTIC_LINES,
    aperture_extract_1d,
    collapse_trace,
    line_contrast_rows,
    read_2d,
)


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


def redshift_lookup(args: argparse.Namespace) -> dict[str, float]:
    lookup: dict[str, float] = {}
    for path, key, value in [
        (args.bridge, "target_name", "redshift"),
        (args.physical, "target_name", "redshift"),
        (args.external_anchors, "target_name", "z"),
    ]:
        for row in read_csv(path):
            name = row.get(key, "")
            z = as_float(row.get(value), default=np.nan)
            if name and np.isfinite(z):
                lookup[name] = z

    for row in read_csv(args.jades_1074111):
        z = as_float(row.get("jades_z_spec") or row.get("jades_z_best"), default=np.nan)
        if np.isfinite(z):
            lookup["JADES 1074111"] = z
            lookup["goods-n-mediumjwst-00074111"] = z
    return lookup


def infer_target(path: Path) -> str:
    text = str(path)
    if "jades-1074111" in text or "00074111" in text:
        return "JADES 1074111"
    if "uhz1" in text.lower() or "s000036792" in text:
        return "UHZ1"
    match = re.search(r"s0*([1-9][0-9]*)_nirspec", path.name)
    if match:
        return f"MSA {int(match.group(1))}"
    match = re.search(r"msa([0-9]+)-spectrum-products", text)
    if match:
        return f"MSA {int(match.group(1))}"
    return path.stem


def instrument_label(path: Path) -> str:
    name = path.name.lower()
    if "clear-prism" in name or "clear_prism" in name:
        return "clear-prism"
    for label in ["g140m", "g235m", "g395m"]:
        if label in name:
            return label
    return "unknown"


def score_file(path: Path, z_lookup: dict[str, float], args: argparse.Namespace) -> tuple[list[dict[str, str]], dict[str, str]]:
    target_name = infer_target(path)
    z = z_lookup.get(target_name, np.nan)
    if not np.isfinite(z):
        line_rows = [
            {
                "target_name": target_name,
                "redshift": "",
                "s2d_path": str(path),
                "instrument_label": instrument_label(path),
                "line": "",
                "rest_um": "",
                "expected_observed_um": "",
                "source_row": "",
                "source_spatial_rows": "",
                "line_column_count": "",
                "sideband_column_count": "",
                "line_flux_sum": "",
                "sideband_median_per_column": "",
                "line_contrast_flux": "",
                "noise_estimate": "",
                "contrast_snr_2d": "",
                "read": "missing-redshift",
                "trace_peak_snr": "",
                "spatial_rows": "",
                "dispersion_columns": "",
            }
        ]
        summary = {
            "target_name": target_name,
            "redshift": "",
            "s2d_path": str(path),
            "instrument_label": instrument_label(path),
            "trace_peak_snr": "",
            "n_strong_lines": "0",
            "n_supported_lines": "0",
            "max_contrast_snr": "",
            "best_line": "",
            "oiii5007_contrast_snr": "",
            "oiii4959_contrast_snr": "",
            "oii3727_contrast_snr": "",
            "oxygen_signature_read": "missing-redshift",
        }
        return line_rows, summary

    sci, err, wave = read_2d(path)
    profile, profile_err, source_row = collapse_trace(sci, err)
    wave_1d, flux_1d, var_1d, source_rows = aperture_extract_1d(sci, err, wave, source_row, args.spatial_half_width)
    rows = line_contrast_rows(
        wave_1d,
        flux_1d,
        var_1d,
        DIAGNOSTIC_LINES,
        z,
        source_row,
        source_rows,
        args.half_window_um,
        args.sideband_inner,
        args.sideband_outer,
    )
    trace_peak_snr = float(np.nanmax(np.abs(profile / np.maximum(profile_err, 1e-30))))
    for row in rows:
        row.update(
            {
                "target_name": target_name,
                "redshift": f"{z:.6g}",
                "s2d_path": str(path),
                "instrument_label": instrument_label(path),
                "trace_peak_snr": f"{trace_peak_snr:.6g}",
                "spatial_rows": str(sci.shape[0]),
                "dispersion_columns": str(sci.shape[1]),
            }
        )

    finite_rows = [row for row in rows if row.get("contrast_snr_2d")]
    best = max(finite_rows, key=lambda row: as_float(row.get("contrast_snr_2d")), default={})
    strong = [row for row in rows if row.get("read") == "strong-2d-line-contrast"]
    supported = [row for row in rows if row.get("read") in {"strong-2d-line-contrast", "supported-2d-line-contrast"}]
    by_line = {row["line"]: row for row in rows}
    oiii5007 = as_float(by_line.get("OIII_5007", {}).get("contrast_snr_2d"), default=np.nan)
    oiii4959 = as_float(by_line.get("OIII_4959", {}).get("contrast_snr_2d"), default=np.nan)
    oii3727 = as_float(by_line.get("OII_3727", {}).get("contrast_snr_2d"), default=np.nan)
    if np.isfinite(oiii5007) and np.isfinite(oiii4959) and oiii5007 >= 5 and oiii4959 >= 3 and (
        not np.isfinite(oii3727) or oii3727 < 3
    ):
        oxygen_read = "strong-oiii-weak-oii"
    elif np.isfinite(oiii5007) and oiii5007 >= 3:
        oxygen_read = "oiii5007-supported"
    elif by_line.get("OIII_5007", {}).get("read") == "outside-2d-wavelength-coverage":
        oxygen_read = "oiii-outside-coverage"
    else:
        oxygen_read = "oxygen-signature-not-supported"

    summary = {
        "target_name": target_name,
        "redshift": f"{z:.6g}",
        "s2d_path": str(path),
        "instrument_label": instrument_label(path),
        "trace_peak_snr": f"{trace_peak_snr:.6g}",
        "n_strong_lines": str(len(strong)),
        "n_supported_lines": str(len(supported)),
        "max_contrast_snr": best.get("contrast_snr_2d", ""),
        "best_line": best.get("line", ""),
        "oiii5007_contrast_snr": f"{oiii5007:.6g}" if np.isfinite(oiii5007) else "",
        "oiii4959_contrast_snr": f"{oiii4959:.6g}" if np.isfinite(oiii4959) else "",
        "oii3727_contrast_snr": f"{oii3727:.6g}" if np.isfinite(oii3727) else "",
        "oxygen_signature_read": oxygen_read,
    }
    return rows, summary


def plot_summary(rows: list[dict[str, str]], out: Path) -> None:
    ranked = sorted(rows, key=lambda row: as_float(row.get("oiii5007_contrast_snr"), -99), reverse=True)
    if not ranked:
        return
    labels = [f"{row['target_name']} {row['instrument_label']}" for row in ranked][::-1]
    values = [as_float(row.get("oiii5007_contrast_snr"), 0.0) for row in ranked][::-1]
    colors = ["#b91c1c" if row["oxygen_signature_read"] == "strong-oiii-weak-oii" else "#334155" for row in ranked][::-1]
    fig, ax = plt.subplots(figsize=(10, max(4.5, 0.42 * len(ranked))), constrained_layout=True)
    ax.barh(labels, values, color=colors)
    ax.axvline(3, color="#f59e0b", linewidth=0.9)
    ax.axvline(5, color="#dc2626", linewidth=0.9)
    ax.set_xlabel("[O III]5007 local 2D contrast SNR")
    ax.set_title("Downloaded s2d Oxygen-Line Contrast")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = sorted({key for row in rows for key in row.keys()}) if rows else ["target_name"]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--s2d-glob", default="data/raw/**/*_s2d.fits")
    parser.add_argument("--bridge", type=Path, default=Path("data/index/bridge_pressure_candidates.csv"))
    parser.add_argument("--physical", type=Path, default=Path("data/index/physical_line_classifier.csv"))
    parser.add_argument("--external-anchors", type=Path, default=Path("data/index/external_black_hole_anchors.csv"))
    parser.add_argument("--jades-1074111", type=Path, default=Path("data/index/jades_1074111_target.csv"))
    parser.add_argument("--out-lines", type=Path, default=Path("data/index/2d_line_contrast_sample_lines.csv"))
    parser.add_argument("--out-summary", type=Path, default=Path("data/index/2d_line_contrast_sample_summary.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/2d_line_contrast_sample/oiii5007_contrast.png"))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--half-window-um", type=float, default=0.055)
    parser.add_argument("--spatial-half-width", type=int, default=1)
    parser.add_argument("--sideband-inner", type=float, default=1.5)
    parser.add_argument("--sideband-outer", type=float, default=4.0)
    args = parser.parse_args()

    paths = sorted(Path(".").glob(args.s2d_glob))
    lookup = redshift_lookup(args)
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        results = list(executor.map(lambda path: score_file(path, lookup, args), paths))

    line_rows = [row for lines, _summary in results for row in lines]
    summary_rows = [summary for _lines, summary in results]
    summary_rows.sort(key=lambda row: as_float(row.get("oiii5007_contrast_snr"), -99), reverse=True)
    write_csv(args.out_lines, line_rows)
    write_csv(args.out_summary, summary_rows)
    plot_summary(summary_rows, args.plot)

    print(f"wrote {len(line_rows)} line rows to {args.out_lines}")
    print(f"wrote {len(summary_rows)} summary rows to {args.out_summary}")
    print(f"wrote plot to {args.plot}")
    for row in summary_rows:
        print(
            f"{row['target_name']:>14} {row['instrument_label']:>11} z={row['redshift'] or '-':>8} "
            f"OIII5007={row['oiii5007_contrast_snr'] or '-':>8} OII={row['oii3727_contrast_snr'] or '-':>8} "
            f"{row['oxygen_signature_read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
