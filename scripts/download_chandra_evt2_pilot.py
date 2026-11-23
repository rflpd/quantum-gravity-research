#!/usr/bin/env python3
"""Download a small pilot set of Chandra evt2 files from the HEASARC mirror."""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import urllib.request
from html.parser import HTMLParser
from pathlib import Path


BASE_URL = "https://heasarc.gsfc.nasa.gov/FTP/chandra/data/byobsid"
DEFAULT_OBSIDS = ("2212", "25926", "25955", "29207")


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return
        for name, value in attrs:
            if name == "href" and value:
                self.links.append(value)


def obs_group(obsid: str) -> str:
    return str(int(obsid) % 10)


def primary_url(obsid: str) -> str:
    return f"{BASE_URL}/{obs_group(obsid)}/{int(obsid)}/primary/"


def discover_primary_files(obsid: str) -> list[str]:
    url = primary_url(obsid)
    with urllib.request.urlopen(url, timeout=30) as response:
        html = response.read().decode("utf-8", errors="replace")
    parser = LinkParser()
    parser.feed(html)
    return [link for link in parser.links if not link.endswith("/")]


def download_file(url: str, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 0:
        return
    subprocess.run(["curl", "-L", "--fail", "-C", "-", "-o", str(out), url], check=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--obsids", nargs="*", default=list(DEFAULT_OBSIDS))
    parser.add_argument("--outdir", type=Path, default=Path("data/raw/chandra-uhz1-pilot"))
    parser.add_argument("--manifest", type=Path, default=Path("data/manifests/chandra_uhz1_evt2_pilot.csv"))
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    for obsid in args.obsids:
        try:
            files = discover_primary_files(obsid)
        except Exception as exc:
            rows.append(
                {
                    "obsid": obsid,
                    "filetype": "query_error",
                    "filename": "",
                    "url": primary_url(obsid),
                    "local_path": "",
                    "note": f"{exc.__class__.__name__}: {exc}",
                }
            )
            continue
        selected = [name for name in files if re.search(r"_evt2\.fits\.gz$", name) or re.search(r"_cntr_img2\.fits\.gz$", name)]
        for filename in selected:
            url = primary_url(obsid) + filename
            local_path = args.outdir / obsid / "primary" / filename
            if args.download:
                download_file(url, local_path)
            rows.append(
                {
                    "obsid": obsid,
                    "filetype": "evt2" if "_evt2" in filename else "cntr_img2",
                    "filename": filename,
                    "url": url,
                    "local_path": str(local_path),
                    "note": "",
                }
            )
        print(f"obsid {obsid}: discovered {len(files)} primary files, selected {len(selected)}")

    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    with args.manifest.open("w", newline="", encoding="utf-8") as handle:
        fieldnames = ["obsid", "filetype", "filename", "url", "local_path", "note"]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to {args.manifest}")
    if args.download:
        downloaded = [row for row in rows if row["local_path"] and Path(row["local_path"]).exists()]
        total_mb = sum(Path(row["local_path"]).stat().st_size for row in downloaded) / 1024 / 1024
        print(f"downloaded/existing {len(downloaded)} files, {total_mb:.3f} MB")
    else:
        print("dry run only; add --download to fetch files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
