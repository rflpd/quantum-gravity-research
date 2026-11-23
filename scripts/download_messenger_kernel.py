#!/usr/bin/env python3
"""Download the large MESSENGER kernel in validated, resumable HTTP ranges."""

import argparse
import hashlib
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
NAME = "msgr_140501_150429_recon_gsfc_1.bsp"
URL = "https://naif.jpl.nasa.gov/pub/naif/pds/data/mess-e_v_h-spice-6-v1.0/messsp_1000/data/spk/" + NAME
DEST = ROOT / "data/raw/messenger-kernels" / NAME
CHUNK = 4 * 1024 * 1024


def download(url, destination, manifest, magic=b"DAF/SPK ", workers=8):
    if not 1 <= workers <= 8:
        raise ValueError("Archive downloads support one to eight workers")
    with requests.head(url, timeout=(10, 20)) as response:
        response.raise_for_status()
        size = int(response.headers["Content-Length"])
        modified = response.headers["Last-Modified"]
    folder = destination.with_suffix(".chunks")
    folder.mkdir(parents=True, exist_ok=True)
    metadata = {"url": url, "bytes": size, "last_modified": modified, "chunk_bytes": CHUNK}
    meta_path = folder / "metadata.json"
    if meta_path.exists() and json.loads(meta_path.read_text()) != metadata:
        raise ValueError("Remote metadata changed; cached chunks require review")
    meta_path.write_text(json.dumps(metadata, indent=2) + "\n")

    def get_chunk(index):
        start = index * CHUNK
        end = min(size, start + CHUNK) - 1
        path = folder / f"{index:04d}.bin"
        digest_path = path.with_suffix(".sha256")
        if path.exists() and digest_path.exists() and path.stat().st_size == end - start + 1:
            if hashlib.sha256(path.read_bytes()).hexdigest() == digest_path.read_text().strip():
                return path
        for attempt in range(5):
            try:
                with requests.get(url, headers={"Range": f"bytes={start}-{end}",
                                                "If-Range": modified, "Accept-Encoding": "identity"},
                                  stream=True, timeout=(10, 20)) as response:
                    response.raise_for_status()
                    if response.status_code != 206 or response.headers.get("Content-Range") != f"bytes {start}-{end}/{size}":
                        raise ValueError("Server did not return the requested range")
                    if response.headers.get("Last-Modified") != modified:
                        raise ValueError("Remote file changed during download")
                    temporary = path.with_suffix(".part")
                    count = 0
                    digest = hashlib.sha256()
                    with temporary.open("wb") as handle:
                        for block in response.iter_content(128 * 1024):
                            count += len(block)
                            if count > end - start + 1:
                                raise ValueError("Oversized range response")
                            handle.write(block)
                            digest.update(block)
                    if count != end - start + 1:
                        raise ValueError("Truncated range response")
                    temporary.replace(path)
                    digest_path.write_text(digest.hexdigest() + "\n")
                    return path
            except (requests.RequestException, ValueError) as error:
                print(f"chunk {index} attempt {attempt + 1}: {error}", flush=True)
                if attempt == 4:
                    raise
                time.sleep(min(2 ** attempt, 8))

    count = (size + CHUNK - 1) // CHUNK
    started = time.monotonic()
    completed = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(get_chunk, index) for index in range(count)]
        for future in as_completed(futures):
            completed += future.result().stat().st_size
            print(f"{completed / size:6.1%} verified ranges ({completed / 1e6:.1f}/{size / 1e6:.1f} MB), {time.monotonic() - started:.0f}s", flush=True)
    assembled = destination.with_suffix(".assembling")
    digest = hashlib.sha256()
    with assembled.open("wb") as handle:
        for index in range(count):
            block = (folder / f"{index:04d}.bin").read_bytes()
            handle.write(block)
            digest.update(block)
        handle.flush()
        os.fsync(handle.fileno())
    if assembled.stat().st_size != size:
        raise ValueError("Assembled size mismatch")
    with assembled.open("rb") as handle:
        if handle.read(8) != magic:
            raise ValueError("Wrong SPICE kernel file type")
    old = Path(str(destination) + ".part")
    if old.exists():
        with assembled.open("rb") as handle:
            if handle.read(old.stat().st_size) != old.read_bytes():
                raise ValueError("Original download prefix differs; investigate before use")
    assembled.replace(destination)
    metadata.update(sha256=digest.hexdigest(), verified_at_utc=datetime.now(timezone.utc).isoformat(),
                    verification="HTTP ranges, complete byte count, kernel magic, original prefix if present; no publisher digest supplied",
                    kernel_magic=magic.decode("ascii"), workers=workers,
                    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    manifest.write_text(json.dumps(metadata, indent=2) + "\n")
    print(f"COMPLETE {destination}\nSHA256 {digest.hexdigest()}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--attitude-month", choices=("1501", "1502"))
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    if args.attitude_month:
        name = f"msgr_{args.attitude_month}_v01.bc"
        url = URL.rsplit("/spk/", 1)[0] + "/ck/" + name
        download(url, DEST.parent / name, ROOT / f"data/index/messenger_attitude_{args.attitude_month}_download.json",
                 b"DAF/CK  ", args.workers)
    else:
        download(URL, DEST, ROOT / "data/index/messenger_kernel_download.json", workers=args.workers)


if __name__ == "__main__":
    main()
