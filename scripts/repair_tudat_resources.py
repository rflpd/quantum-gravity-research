#!/usr/bin/env python3
"""Recover baseline resources from a pinned upstream tree with blob checks."""

import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
TREE = "26fd13d24eb67815b616c5bbafa4ea36245f3993"
API = "https://api.github.com/repos/tudat-team/tudat-resources/git/trees/" + TREE + "?recursive=1"
RAW = "https://raw.githubusercontent.com/tudat-team/tudat-resources/" + TREE + "/"


def blob_hash(payload):
    return hashlib.sha1(b"blob " + str(len(payload)).encode() + b"\0" + payload).hexdigest()


def main():
    response = requests.get(API, timeout=(10, 30))
    response.raise_for_status()
    tree = response.json()
    if tree.get("truncated") or tree["sha"] != TREE:
        raise ValueError("Incomplete or unexpected resource tree")
    blobs = [b for b in tree["tree"] if b["type"] == "blob" and b["path"].startswith("resource/")]
    required_large = {"resource/spice_kernels/tudat_merged_spk_kernel.bsp", "resource/gravity_models/Earth/GOCO05c.txt"}
    selected = [b for b in blobs if b["size"] < 20_000_000 or b["path"] in required_large]
    index = ROOT / "data/index/tudat_resource_repair.json"
    report = {"source_tree": TREE, "files": [], "excluded_large_files": [b["path"] for b in blobs if b not in selected]}

    def recover(blob):
        path = Path.home() / ".tudat" / blob["path"]
        if path.exists() and path.stat().st_size == blob["size"] and blob_hash(path.read_bytes()) == blob["sha"]:
            status = "existing_verified"
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            for attempt in range(4):
                try:
                    with requests.get(RAW + blob["path"], stream=True, timeout=(10, 30)) as reply:
                        reply.raise_for_status()
                        temporary = path.with_suffix(path.suffix + ".repair")
                        with temporary.open("wb") as handle:
                            for block in reply.iter_content(256 * 1024):
                                handle.write(block)
                    payload = temporary.read_bytes()
                    if len(payload) != blob["size"] or blob_hash(payload) != blob["sha"]:
                        raise ValueError("Resource blob checksum mismatch")
                    temporary.replace(path)
                    status = "downloaded_verified"
                    break
                except (requests.RequestException, ValueError):
                    if attempt == 3:
                        raise
                    time.sleep(2 ** attempt)
        return {"path": str(path), "url": RAW + blob["path"], "bytes": blob["size"],
                "git_blob_sha1": blob["sha"], "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "status": status}

    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(recover, blob) for blob in selected]
        for future in as_completed(futures):
            result = future.result()
            report["files"].append(result)
            index.write_text(json.dumps(report, indent=2) + "\n")
            print(f"{len(report['files'])}/{len(selected)} {Path(result['path']).name}: {result['status']}", flush=True)
    print("Baseline resources verified; excluded large models are not certified.", flush=True)


if __name__ == "__main__":
    main()
