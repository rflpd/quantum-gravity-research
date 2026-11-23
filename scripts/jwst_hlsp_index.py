#!/usr/bin/env python3
"""Fetch and rank JWST high-level science product metadata from MAST.

This is deliberately a metadata-only script. It helps choose pilot datasets
before downloading large FITS products.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

import requests


HLSP_API_URL = "https://mast.stsci.edu/hlsp/api/v0.1/search"


DEFAULT_TERMS = {
    "agn",
    "black hole",
    "quasar",
    "active galactic nucleus",
    "accretion",
    "tidal disruption",
    "high redshift",
    "early universe",
    "reionization",
    "galaxy evolution",
    "deep field",
    "emission line",
    "variability",
    "lensing",
}

DEFAULT_PRIORITY_HLSPS = {
    "jades",
    "ceers",
    "glass-jwst",
    "fresco",
    "smiles",
    "phangs-jwst",
}


def load_seed_config(path: Path | None) -> tuple[set[str], set[str], int]:
    if path is None:
        return set(DEFAULT_TERMS), set(DEFAULT_PRIORITY_HLSPS), 40

    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    terms = {str(item).lower() for item in data.get("science_terms", [])}
    priorities = {str(item).lower() for item in data.get("priority_hlsps", [])}
    budget_gb = int(data.get("pilot_budget_gb", 40))
    return terms or set(DEFAULT_TERMS), priorities or set(DEFAULT_PRIORITY_HLSPS), budget_gb


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        return " ".join(normalize_text(item) for item in value)
    return str(value)


def request_hlsps(mission: str) -> list[dict[str, Any]]:
    params = {"mission": mission}
    response = requests.get(HLSP_API_URL, params=params, timeout=60)
    response.raise_for_status()
    payload = response.json()

    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("results", "data", "products", "rows"):
            rows = payload.get(key)
            if isinstance(rows, list):
                return rows

    raise ValueError(f"Unexpected HLSP API response shape: {type(payload).__name__}")


def score_row(row: dict[str, Any], terms: set[str], priority_hlsps: set[str]) -> tuple[int, list[str]]:
    haystack = " ".join(
        normalize_text(row.get(key))
        for key in (
            "hlsp_id",
            "id",
            "hp_id",
            "name",
            "title",
            "hp_title",
            "description",
            "hp_descriptions",
            "abstract",
            "hp_abstract",
            "keywords",
            "target",
            "hp_objtype",
            "instrument",
            "hp_prodtype",
            "product_type",
            "hp_wavelength",
            "hp_bibcode",
            "hp_citation",
        )
    ).lower()

    hits: list[str] = []
    score = 0

    for priority in sorted(priority_hlsps):
        if priority in haystack:
            score += 25
            hits.append(f"priority:{priority}")

    for term in sorted(terms):
        if term in haystack:
            score += 10
            hits.append(term)

    if re.search(r"nirspec|spectr|grism|slitless|line", haystack):
        score += 15
        hits.append("spectroscopy")

    if re.search(r"nircam|miri|niriss", haystack):
        score += 5
        hits.append("jwst-instrument")

    size_mb = row.get("hp_size_mb")
    try:
        size_mb_float = float(size_mb)
    except (TypeError, ValueError):
        size_mb_float = 0.0

    if 0 < size_mb_float <= 40_000:
        score += 8
        hits.append("pilot-size")
    elif size_mb_float > 100_000:
        score -= 5
        hits.append("large-download")

    return score, sorted(set(hits))


def flatten_row(row: dict[str, Any], terms: set[str], priority_hlsps: set[str]) -> dict[str, str]:
    score, hits = score_row(row, terms, priority_hlsps)
    return {
        "score": str(score),
        "hits": ";".join(hits),
        "hlsp_id": normalize_text(row.get("hlsp_id") or row.get("id") or row.get("hp_id")),
        "name": normalize_text(row.get("name") or row.get("title") or row.get("hp_title")),
        "mission": normalize_text(row.get("mission") or row.get("hp_mission")),
        "instrument": normalize_text(row.get("instrument") or row.get("hp_wavelength")),
        "target": normalize_text(row.get("target") or row.get("hp_objtype")),
        "product_type": normalize_text(row.get("product_type") or row.get("hp_prodtype")),
        "description": normalize_text(row.get("description") or row.get("abstract") or row.get("hp_descriptions")),
        "size_mb": normalize_text(row.get("hp_size_mb")),
        "filecount": normalize_text(row.get("hp_filecount")),
        "webpage": normalize_text(row.get("hp_webpage")),
        "last_update": normalize_text(row.get("hp_last_update")),
        "raw_json": json.dumps(row, sort_keys=True),
    }


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "score",
        "hits",
        "hlsp_id",
        "name",
        "mission",
        "instrument",
        "target",
        "product_type",
        "description",
        "size_mb",
        "filecount",
        "webpage",
        "last_update",
        "raw_json",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mission", default="jwst", help="HLSP mission filter.")
    parser.add_argument("--config", type=Path, default=Path("config/seed_queries.json"))
    parser.add_argument("--out", type=Path, default=Path("data/index/jwst_hlsp_index.csv"))
    parser.add_argument("--top", type=int, default=20)
    args = parser.parse_args()

    config_path = args.config if args.config.exists() else None
    terms, priority_hlsps, budget_gb = load_seed_config(config_path)

    rows = request_hlsps(args.mission)
    ranked = [flatten_row(row, terms, priority_hlsps) for row in rows]
    ranked.sort(key=lambda item: int(item["score"]), reverse=True)

    write_csv(args.out, ranked)

    print(f"Wrote {len(ranked)} rows to {args.out}")
    print(f"Pilot download budget target: {budget_gb} GB")
    print()
    print("Top ranked HLSP candidates:")
    for row in ranked[: args.top]:
        label = row["hlsp_id"] or row["name"] or "(unknown)"
        print(f"{row['score']:>3}  {label}  {row['hits']}")

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except requests.RequestException as exc:
        print(f"Network/API error: {exc}", file=sys.stderr)
        raise SystemExit(2)
