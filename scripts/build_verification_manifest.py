#!/usr/bin/env python3
"""Build verification manifests for local data, scripts, and key claims."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from astropy.io import fits


RAW_GLOBS = [
    "data/raw/**/*.fits",
    "data/manifests/*.csv",
]
DERIVED_GLOBS = [
    "data/index/*.csv",
    "data/derived/**/*.csv",
    "data/derived/**/*.png",
]
SCRIPT_GLOBS = [
    "scripts/*.py",
    "requirements.txt",
]


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect_paths(patterns: list[str]) -> list[Path]:
    paths: set[Path] = set()
    for pattern in patterns:
        paths.update(Path(".").glob(pattern))
    return sorted(path for path in paths if path.is_file())


def source_uri_lookup() -> dict[str, str]:
    lookup = {}
    for manifest in Path("data/manifests").glob("*.csv"):
        with manifest.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                filename = row.get("productFilename") or row.get("filename") or row.get("file")
                uri = row.get("dataURI") or row.get("uri") or row.get("download_url") or ""
                if filename and uri:
                    lookup[filename] = uri

    downloads = Path("data/raw/top-candidate-spectra/downloaded_top_candidate_spectra.csv")
    if downloads.exists():
        with downloads.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row.get("productFilename") and row.get("dataURI"):
                    lookup[row["productFilename"]] = row["dataURI"]
    return lookup


def fits_summary(path: Path) -> dict[str, str]:
    if path.suffix.lower() != ".fits":
        return {}
    try:
        with fits.open(path, memmap=True) as hdul:
            primary = hdul[0].header
            sci = hdul["SCI"].header if "SCI" in hdul else hdul[1].header if len(hdul) > 1 else primary
            shape = ""
            if "SCI" in hdul and hdul["SCI"].data is not None:
                shape = "x".join(str(part) for part in hdul["SCI"].data.shape)
            elif len(hdul) > 1 and hdul[1].data is not None:
                shape = "x".join(str(part) for part in hdul[1].data.shape)
            return {
                "fits_filter": str(primary.get("FILTER", sci.get("FILTER", ""))),
                "fits_instrument": str(primary.get("INSTRUME", "")),
                "fits_date_beg": str(primary.get("DATE-BEG", "")),
                "fits_date_end": str(primary.get("DATE-END", "")),
                "fits_target": str(primary.get("TARGNAME", "")),
                "fits_proposal": str(primary.get("PROGRAM", primary.get("PROPOSID", ""))),
                "fits_shape": shape,
            }
    except Exception as exc:
        return {"fits_read_error": exc.__class__.__name__}


def file_manifest_row(item: Path, source_lookup: dict[str, str]) -> dict[str, str]:
    stat = item.stat()
    row = {
        "path": str(item),
        "size_bytes": stat.st_size,
        "mtime_utc": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat(),
        "sha256": sha256_file(item),
        "source_uri": source_lookup.get(item.name, ""),
    }
    row.update(fits_summary(item))
    return row


def write_file_manifest(path: Path, patterns: list[str], out: Path, source_lookup: dict[str, str], workers: int) -> None:
    items = collect_paths(patterns)
    if workers > 1:
        with ThreadPoolExecutor(max_workers=workers) as executor:
            rows = list(executor.map(lambda item: file_manifest_row(item, source_lookup), items))
    else:
        rows = [file_manifest_row(item, source_lookup) for item in items]

    out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = sorted({key for row in rows for key in row.keys()})
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {out} ({len(rows)} rows)")


def command_result(command: list[str]) -> dict[str, object]:
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    return {
        "command": " ".join(command),
        "returncode": proc.returncode,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
    }


def write_run_check(out: Path) -> None:
    checks = [
        ["python", "-m", "py_compile", *[str(path) for path in sorted(Path("scripts").glob("*.py"))]],
        ["python", "scripts/build_frontier_target_table.py"],
        ["python", "scripts/scan_downloaded_candidate_spectra.py"],
    ]
    rows = [command_result(command) for command in checks]
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        json.dump(
            {
                "created_utc": datetime.now(tz=timezone.utc).isoformat(),
                "checks": rows,
            },
            handle,
            indent=2,
            sort_keys=True,
        )
        handle.write("\n")
    print(f"Wrote {out}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--outdir", type=Path, default=Path("data/verification"))
    parser.add_argument("--workers", type=int, default=1, help="Parallel file hashing/FITS-header workers.")
    args = parser.parse_args()

    lookup = source_uri_lookup()
    write_file_manifest(Path("."), RAW_GLOBS, args.outdir / "raw_file_manifest.csv", lookup, args.workers)
    write_file_manifest(Path("."), DERIVED_GLOBS, args.outdir / "derived_file_manifest.csv", lookup, args.workers)
    write_file_manifest(Path("."), SCRIPT_GLOBS, args.outdir / "script_manifest.csv", lookup, args.workers)
    write_run_check(args.outdir / "run_check.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
