#!/usr/bin/env python3
"""Summarize per-target 2D spectrum trace checks."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        return float(value)
    except Exception:
        return default


def target_from_path(path: Path) -> str:
    match = re.search(r"msa(\d+)_2d_trace_check", path.name)
    if match:
        return f"MSA {int(match.group(1))}"
    return path.stem


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pattern", default="data/index/msa*_2d_trace_check.csv")
    parser.add_argument("--out", type=Path, default=Path("data/index/spectrum_2d_trace_evidence.csv"))
    args = parser.parse_args()

    rows = []
    for path in sorted(Path(".").glob(args.pattern)):
        line_rows = read_csv(path)
        supported = [row for row in line_rows if row.get("read") == "2d-line-trace-supported"]
        snrs = [as_float(row.get("line_snr_2d")) for row in line_rows if row.get("line_snr_2d")]
        target = target_from_path(path)
        read = "2d-trace-supported" if len(supported) >= 2 else "2d-trace-not-supported"
        if len(supported) == 1:
            read = "partial-2d-trace-support"
        rows.append(
            {
                "target_name": target,
                "trace_check": str(path),
                "n_lines_checked": str(len(line_rows)),
                "n_lines_supported": str(len(supported)),
                "max_line_snr_2d": f"{max(snrs):.6g}" if snrs else "",
                "min_line_snr_2d": f"{min(snrs):.6g}" if snrs else "",
                "trace_read": read,
                "supported_lines": ";".join(row["line"] for row in supported),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = list(rows[0].keys()) if rows else ["target_name"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.out}")
    for row in rows:
        print(f"{row['target_name']:>12} {row['trace_read']} max2d={row['max_line_snr_2d']} lines={row['supported_lines'] or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
