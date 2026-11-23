#!/usr/bin/env python3
"""Download a filtered subset from a product manifest."""

from __future__ import annotations

import argparse
import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def url_for(row: dict[str, str]) -> str:
    uri = row.get("dataURI", "")
    if uri.startswith("mast:"):
        return f"https://mast.stsci.edu/api/v0.1/Download/file?uri={uri}"
    if uri.startswith("https://") or uri.startswith("http://"):
        return uri
    raise ValueError(f"unsupported dataURI: {uri}")


def matches(row: dict[str, str], contains: list[str], endswith: list[str]) -> bool:
    filename = row.get("productFilename", "")
    text = " ".join(str(value) for value in row.values())
    if contains and not all(token in text for token in contains):
        return False
    if endswith and not any(filename.endswith(suffix) for suffix in endswith):
        return False
    return True


def download_one(index: int, row: dict[str, str], outdir: Path, should_download: bool) -> dict[str, str]:
    filename = row.get("productFilename") or Path(row.get("dataURI", f"product-{index}")).name
    local_path = outdir / filename
    note = ""
    try:
        if should_download:
            local_path.parent.mkdir(parents=True, exist_ok=True)
            if not local_path.exists() or local_path.stat().st_size == 0:
                subprocess.run(["curl", "-L", "--fail", "-C", "-", "-o", str(local_path), url_for(row)], check=True)
    except Exception as exc:
        note = f"{exc.__class__.__name__}: {exc}"
    exists = local_path.exists() and local_path.stat().st_size > 0
    local_size_mb = local_path.stat().st_size / 1024 / 1024 if exists else 0.0
    return {
        **row,
        "subset_index": str(index),
        "local_path": str(local_path),
        "downloaded": "yes" if exists else "planned",
        "local_size_mb": f"{local_size_mb:.6g}",
        "download_note": note,
    }


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--downloaded-manifest", type=Path, required=True)
    parser.add_argument("--contains", action="append", default=[], help="Token that must appear in the row text. Can be repeated.")
    parser.add_argument("--endswith", action="append", default=[], help="Product filename suffix to keep. Can be repeated.")
    parser.add_argument("--max-total-mb", type=float, default=500.0)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()

    selected = [row for row in read_csv(args.manifest) if matches(row, args.contains, args.endswith)]
    kept = []
    total_mb = 0.0
    for row in sorted(selected, key=lambda item: float(item.get("size_mb") or 0)):
        size_mb = float(row.get("size_mb") or 0)
        if total_mb + size_mb > args.max_total_mb:
            continue
        kept.append(row)
        total_mb += size_mb

    out_rows = []
    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            futures = {
                executor.submit(download_one, index, row, args.outdir, args.download): index
                for index, row in enumerate(kept, start=1)
            }
            for future in as_completed(futures):
                out_rows.append(future.result())
    else:
        out_rows = [download_one(index, row, args.outdir, args.download) for index, row in enumerate(kept, start=1)]
    out_rows.sort(key=lambda row: int(row["subset_index"]))
    write_csv(args.downloaded_manifest, out_rows)

    downloaded_mb = sum(float(row.get("local_size_mb") or 0) for row in out_rows)
    print(f"selected {len(kept)} rows from {args.manifest}; planned {total_mb:.3f} MB")
    print(f"wrote {args.downloaded_manifest}")
    print(f"downloaded local size {downloaded_mb:.3f} MB")
    for row in out_rows[:30]:
        print(f"{row['downloaded']:>8} {float(row.get('local_size_mb') or 0):8.3f} MB {row.get('productFilename', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
