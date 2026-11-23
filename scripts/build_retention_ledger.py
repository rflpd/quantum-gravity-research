#!/usr/bin/env python3
"""Build a retention ledger for checked data and disk-reclaim candidates."""

from __future__ import annotations

import argparse
import csv
import hashlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path


RAW_PATTERNS = ("data/raw/**/*", "data/manifests/*.csv")
EVIDENCE_PATTERNS = ("data/index/*.csv", "data/derived/**/*.csv", "docs/*.md", "README.md", "AGENT_HANDOFF.md")
PROTECTED_TOKENS = (
    "qso1a",
    "qso1",
    "uhz1",
    "top-candidate",
    "jades-1074111",
    "jades-catalogs",
    "glass-jwst",
    "proposal2756",
)
LOW_VALUE_TOKENS = (
    "jades-1175619",
    "fast_test",
    "test-no-download",
)


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect_files(patterns: tuple[str, ...]) -> list[Path]:
    files: set[Path] = set()
    for pattern in patterns:
        files.update(path for path in Path(".").glob(pattern) if path.is_file())
    return sorted(files)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""


def evidence_references(paths: list[Path], raw_path: Path) -> list[str]:
    refs = []
    raw_text = str(raw_path)
    raw_name = raw_path.name
    for path in paths:
        text = read_text(path)
        if raw_text in text or raw_name in text:
            refs.append(str(path))
    return refs


def source_lookup() -> dict[str, str]:
    lookup = {}
    for manifest in Path("data/manifests").glob("*.csv"):
        with manifest.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                filename = row.get("productFilename") or row.get("filename") or row.get("file")
                uri = row.get("dataURI") or row.get("uri") or row.get("download_url") or ""
                if filename and uri:
                    lookup[filename] = uri
    for downloaded in Path("data/raw").glob("**/downloaded*.csv"):
        with downloaded.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                local_path = row.get("local_path", "")
                uri = row.get("dataURI") or row.get("uri") or row.get("download_url") or ""
                if local_path and uri:
                    lookup[Path(local_path).name] = uri
    return lookup


def recommendation(path: Path, size_mb: float, referenced: bool, source_uri: str) -> tuple[str, str]:
    text = str(path).lower()
    if any(token in text for token in LOW_VALUE_TOKENS):
        return "review_reclaim_candidate", "known low-value/test lane; keep ledger and source URI before deleting"
    if path.suffix.lower() == ".csv" and ("manifest" in text or "downloaded" in path.name):
        return "keep_manifest", "small provenance file needed to reproduce downloads"
    if any(token in text for token in PROTECTED_TOKENS):
        return "keep_active_evidence", "active science target or anchor lane"
    if referenced:
        if size_mb >= 100:
            return "review_large_active", "large file is referenced by evidence; delete only after derived products are sufficient"
        return "keep_referenced", "referenced by local evidence"
    if size_mb >= 50 and source_uri:
        return "reclaim_candidate", "large unreferenced raw file with source URI recorded"
    if size_mb >= 50:
        return "review_source_before_reclaim", "large unreferenced file but source URI is missing"
    return "keep_low_cost", "small file; not worth reclaiming yet"


def redownload_command(path: Path, source_uri: str) -> str:
    if not source_uri:
        return ""
    if source_uri.startswith("mast:"):
        url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri={source_uri}"
    else:
        url = source_uri
    return f"curl -L --fail -C - -o {path} '{url}'"


def handling_status(refs: list[str]) -> str:
    if not refs:
        return "not_yet_linked_to_derived_evidence"
    if any(ref.startswith("docs/") for ref in refs):
        return "documented_and_processed"
    return "processed_to_local_outputs"


def ledger_row(path: Path, evidence_paths: list[Path], sources: dict[str, str], compute_hash: bool) -> dict[str, str]:
    stat = path.stat()
    size_mb = stat.st_size / 1024 / 1024
    refs = evidence_references(evidence_paths, path)
    referenced = bool(refs)
    source_uri = sources.get(path.name, "")
    keep_action, reason = recommendation(path, size_mb, referenced, source_uri)
    return {
        "path": str(path),
        "size_mb": f"{size_mb:.6f}",
        "mtime_utc": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat(),
        "referenced_by_local_evidence": "yes" if referenced else "no",
        "handling_status": handling_status(refs),
        "handling_records": ";".join(refs[:20]),
        "source_uri": source_uri,
        "redownload_command": redownload_command(path, source_uri),
        "sha256": sha256_file(path) if compute_hash else "",
        "retention_recommendation": keep_action,
        "reason": reason,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data/retention/retention_ledger.csv"))
    parser.add_argument("--hash", action="store_true", help="Compute SHA256 for all files. Slower but stronger.")
    parser.add_argument("--workers", type=int, default=1, help="Parallel ledger workers, most useful with --hash.")
    args = parser.parse_args()

    evidence_paths = collect_files(EVIDENCE_PATTERNS)
    sources = source_lookup()
    paths = collect_files(RAW_PATTERNS)
    if args.workers > 1:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            rows = list(executor.map(lambda path: ledger_row(path, evidence_paths, sources, args.hash), paths))
    else:
        rows = [ledger_row(path, evidence_paths, sources, args.hash) for path in paths]

    rows.sort(
        key=lambda row: (
            row["retention_recommendation"] not in {"reclaim_candidate", "review_reclaim_candidate", "review_source_before_reclaim"},
            -float(row["size_mb"]),
            row["path"],
        )
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = list(rows[0].keys()) if rows else ["path"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    reclaim = [row for row in rows if "reclaim" in row["retention_recommendation"]]
    reclaim_mb = sum(float(row["size_mb"]) for row in reclaim)
    print(f"Wrote {args.out} ({len(rows)} rows)")
    print(f"Potential reclaim queue: {len(reclaim)} files, {reclaim_mb:.1f} MB")
    for row in reclaim[:20]:
        print(f"{row['retention_recommendation']:>28} {float(row['size_mb']):9.1f} MB {row['path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
