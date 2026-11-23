#!/usr/bin/env python3
"""Create a target list for broad/narrow line triage from ranked local spectra."""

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
        if value in ("", None):
            return default
        return float(value)
    except Exception:
        return default


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bridge", type=Path, default=Path("data/index/bridge_pressure_candidates.csv"))
    parser.add_argument("--line-fits", type=Path, default=Path("data/index/candidate_line_complex_fits.csv"))
    parser.add_argument("--extra-target", action="append", default=["MSA 100004"])
    parser.add_argument("--limit", type=int, default=24)
    parser.add_argument("--out", type=Path, default=Path("data/index/broad_narrow_target_list.csv"))
    args = parser.parse_args()

    line_by_name = {f"MSA {int(row['msa_id'])}": row for row in read_csv(args.line_fits) if row.get("msa_id")}
    bridge_rows = read_csv(args.bridge)
    selected: list[dict[str, str]] = []
    seen = set()

    for row in bridge_rows:
        name = row.get("target_name", "")
        if name not in line_by_name or name in seen:
            continue
        fit = line_by_name[name]
        selected.append(
            {
                "target_name": name,
                "z": fit.get("z_spec") or row.get("redshift", ""),
                "spectrum": fit.get("spectrum", ""),
                "role": row.get("diagnostic_read") or row.get("phase_label") or row.get("target_family", ""),
                "bridge_pressure_score": row.get("bridge_pressure_score", ""),
                "previous_line_delta_chi2": fit.get("delta_chi2_vs_continuum", ""),
            }
        )
        seen.add(name)
        if len(selected) >= args.limit:
            break

    for name in args.extra_target:
        if name in seen:
            continue
        if name == "MSA 100004":
            selected.append(
                {
                    "target_name": "MSA 100004",
                    "z": "7.884",
                    "spectrum": "data/raw/msa100004-spectrum-products/jw02756-o001_s000100004_nirspec_clear-prism_x1d.fits",
                    "role": "same_redshift_control_after_2d_trace_falsification",
                    "bridge_pressure_score": "",
                    "previous_line_delta_chi2": "",
                }
            )
            seen.add(name)

    selected = [row for row in selected if Path(row["spectrum"]).exists()]
    selected.sort(
        key=lambda row: (
            as_float(row.get("bridge_pressure_score")),
            as_float(row.get("previous_line_delta_chi2")),
        ),
        reverse=True,
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(selected[0].keys()) if selected else ["target_name"])
        writer.writeheader()
        writer.writerows(selected)

    print(f"wrote {len(selected)} rows to {args.out}")
    for row in selected[:20]:
        print(
            f"{row['target_name']:>10} z={row['z']:>8} bridge={row['bridge_pressure_score'] or '-':>7} "
            f"line_dchi2={row['previous_line_delta_chi2'] or '-':>9} {row['role']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
