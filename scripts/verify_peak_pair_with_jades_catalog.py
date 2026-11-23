#!/usr/bin/env python3
"""Cross-check blind JADES oxygen peak-pair candidates against local JADES catalog context."""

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


def as_float(value: str | None, default: float = np.nan) -> float:
    try:
        if value in ("", None):
            return default
        out = float(value)
        return out if np.isfinite(out) else default
    except Exception:
        return default


def verify_read(candidate: dict[str, str], context: dict[str, str], z_tolerance: float) -> str:
    if candidate.get("source_label") != "JADES":
        return "not-jades"
    if not context:
        return "no-local-catalog-context"
    z_blind = as_float(candidate.get("best_z_from_o3_5007"))
    z_catalog = as_float(context.get("z_spec") or context.get("z_best"))
    if not np.isfinite(z_blind) or not np.isfinite(z_catalog):
        return "missing-redshift-for-check"
    if abs(z_blind - z_catalog) <= z_tolerance:
        if candidate.get("read") == "strong-oiii-weak-oii-peak-pair":
            return "catalog-redshift-confirms-weak-oii-oxygen-candidate"
        return "catalog-redshift-confirms-oxygen-candidate"
    if context.get("catalog_best_line"):
        return "blind-oxygen-redshift-conflicts-with-catalog-line-id"
    return "blind-redshift-conflicts-with-catalog-redshift"


def build_rows(args: argparse.Namespace) -> list[dict[str, str]]:
    context = {row.get("target_name", ""): row for row in read_csv(args.jades_context)}
    rows = []
    for candidate in read_csv(args.candidates):
        ctx = context.get(candidate.get("target_name", ""))
        z_blind = as_float(candidate.get("best_z_from_o3_5007"))
        z_catalog = as_float(ctx.get("z_spec") or ctx.get("z_best")) if ctx else np.nan
        dz = z_blind - z_catalog if np.isfinite(z_blind) and np.isfinite(z_catalog) else np.nan
        rows.append(
            {
                **candidate,
                "catalog_match": ctx.get("catalog_match", "") if ctx else "",
                "catalog_z_spec": ctx.get("z_spec", "") if ctx else "",
                "catalog_z_best": ctx.get("z_best", "") if ctx else "",
                "catalog_z_spec_flag": ctx.get("z_spec_flag", "") if ctx else "",
                "catalog_best_line": ctx.get("catalog_best_line", "") if ctx else "",
                "catalog_best_line_snr": ctx.get("catalog_best_line_snr", "") if ctx else "",
                "catalog_o3_5007_snr": ctx.get("o3_5007_snr", "") if ctx else "",
                "catalog_hb_4861_snr": ctx.get("hb_4861_snr", "") if ctx else "",
                "catalog_ha_6563_snr": ctx.get("ha_6563_snr", "") if ctx else "",
                "delta_z_blind_minus_catalog": f"{dz:.6g}" if np.isfinite(dz) else "",
                "verification_read": verify_read(candidate, ctx, args.z_tolerance),
            }
        )
    priority = {
        "catalog-redshift-confirms-weak-oii-oxygen-candidate": 5,
        "catalog-redshift-confirms-oxygen-candidate": 4,
        "no-local-catalog-context": 3,
        "not-jades": 2,
        "blind-redshift-conflicts-with-catalog-redshift": 1,
        "blind-oxygen-redshift-conflicts-with-catalog-line-id": 0,
    }
    rows.sort(
        key=lambda row: (
            priority.get(row["verification_read"], -1),
            float(row.get("peak_pair_score") or 0),
        ),
        reverse=True,
    )
    return rows


def plot_rows(rows: list[dict[str, str]], out: Path, top: int) -> None:
    selected = rows[:top]
    if not selected:
        return
    labels = [f"{row['source_label']} {row['target_name']}" for row in selected][::-1]
    scores = [float(row.get("peak_pair_score") or 0) for row in selected][::-1]
    colors = [
        "#0f766e" if row["verification_read"].startswith("catalog-redshift-confirms") else
        "#b91c1c" if "conflicts" in row["verification_read"] else
        "#64748b"
        for row in selected
    ][::-1]
    fig, ax = plt.subplots(figsize=(10, max(4.8, 0.36 * len(selected))), constrained_layout=True)
    ax.barh(labels, scores, color=colors)
    ax.set_xlabel("Peak-pair score")
    ax.set_title("JADES Catalog Verification Of Blind Oxygen Candidates")
    ax.grid(axis="x", alpha=0.2)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/index/peak_pair_oxygen_candidates_highz.csv"))
    parser.add_argument("--jades-context", type=Path, default=Path("data/index/jades_spectra_catalog_context.csv"))
    parser.add_argument("--out", type=Path, default=Path("data/index/peak_pair_oxygen_candidates_jades_verified.csv"))
    parser.add_argument("--plot", type=Path, default=Path("data/derived/peak_pair_oxygen_candidates/jades_verified_scores.png"))
    parser.add_argument("--z-tolerance", type=float, default=0.08)
    parser.add_argument("--plot-top", type=int, default=30)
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
    for row in rows[:25]:
        print(
            f"{row['source_label']:>5} {row['target_name']:>24} blind_z={row['best_z_from_o3_5007']:>7} "
            f"cat_z={row['catalog_z_spec'] or row['catalog_z_best'] or '-':>7} "
            f"score={row['peak_pair_score']:>7} {row['verification_read']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
