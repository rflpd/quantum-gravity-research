#!/usr/bin/env python3
"""Download products listed in a MAST/HLSP manifest CSV."""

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
    if uri.startswith("http://") or uri.startswith("https://"):
        return uri
    raise ValueError(f"unsupported dataURI: {uri}")


def download(url: str, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 0:
        return
    subprocess.run(["curl", "-L", "--fail", "-C", "-", "-o", str(out), url], check=True)


def write_manifest(path: Path, rows: list[dict[str, str]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def process_row(index: int, row: dict[str, str], outdir: Path, should_download: bool) -> dict[str, str]:
    filename = row.get("productFilename") or Path(row.get("dataURI", f"product-{index}")).name
    local_path = outdir / filename
    note = ""
    try:
        if should_download:
            download(url_for(row), local_path)
    except Exception as exc:
        note = f"{exc.__class__.__name__}: {exc}"
    exists = local_path.exists() and local_path.stat().st_size > 0
    size_mb = local_path.stat().st_size / 1024 / 1024 if exists else float(row.get("size_mb") or 0)
    return {
        **row,
        "download_index": str(index),
        "local_path": str(local_path),
        "downloaded": "yes" if exists else "planned",
        "local_size_mb": f"{size_mb:.6g}",
        "download_note": note,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--outdir", type=Path, required=True)
    parser.add_argument("--downloaded-manifest", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=0, help="0 means all rows.")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--workers", type=int, default=1, help="Parallel download workers. Use modest values for MAST/STScI.")
    args = parser.parse_args()

    rows = read_csv(args.manifest)
    if args.limit > 0:
        rows = rows[: args.limit]

    out_rows = []
    if args.workers > 1:
        try:
            with ThreadPoolExecutor(max_workers=args.workers) as executor:
                futures = {
                    executor.submit(process_row, index, row, args.outdir, args.download): index
                    for index, row in enumerate(rows, start=1)
                }
                for done_count, future in enumerate(as_completed(futures), start=1):
                    out_rows.append(future.result())
                    if done_count % 25 == 0 or done_count == len(futures):
                        out_rows.sort(key=lambda item: int(item["download_index"]))
                        write_manifest(args.downloaded_manifest, out_rows)
                        total_mb = sum(float(row.get("local_size_mb") or 0) for row in out_rows)
                        print(f"processed {done_count}/{len(futures)}; cumulative {total_mb:.3f} MB")
        except KeyboardInterrupt:
            out_rows.sort(key=lambda item: int(item["download_index"]))
            write_manifest(args.downloaded_manifest, out_rows)
            print(f"\ninterrupted; wrote partial manifest with {len(out_rows)} rows to {args.downloaded_manifest}")
            raise
    else:
        for index, row in enumerate(rows, start=1):
            try:
                out_rows.append(process_row(index, row, args.outdir, args.download))
            except KeyboardInterrupt:
                write_manifest(args.downloaded_manifest, out_rows)
                print(f"\ninterrupted; wrote partial manifest with {len(out_rows)} rows to {args.downloaded_manifest}")
                raise
            if index % 50 == 0 or index == len(rows):
                write_manifest(args.downloaded_manifest, out_rows)
                total_mb = sum(float(row.get("local_size_mb") or 0) for row in out_rows)
                print(f"processed {index}/{len(rows)}; cumulative {total_mb:.3f} MB")

    out_rows.sort(key=lambda item: int(item["download_index"]))
    write_manifest(args.downloaded_manifest, out_rows)

    total_mb = sum(float(row.get("local_size_mb") or 0) for row in out_rows)
    print(f"wrote {len(out_rows)} rows to {args.downloaded_manifest}")
    print(f"downloaded/planned size {total_mb:.3f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
