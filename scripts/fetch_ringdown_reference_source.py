#!/usr/bin/env python3
"""Archive a bounded, commit-pinned source subset for review, never installation."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "dee4418be70f4b1d644486b1a791fd0d991238ac"
FILES = ("ringdown/model.py", "ringdown/data.py", "ringdown/fit.py",
         "ringdown/qnms.py", "requirements.txt", "pyproject.toml", "LICENSE")


def main():
    directory = ROOT / "data/raw/physics-bridge-references/ringdown-source-dee4418"
    directory.mkdir(exist_ok=True)
    manifest = directory / "source_manifest.json"
    if manifest.exists():
        report = json.loads(manifest.read_text())
        for item in report["products"]:
            if hashlib.sha256((ROOT / item["path"]).read_bytes()).hexdigest() != item["sha256"]:
                raise ValueError("Cached source integrity mismatch")
        print(json.dumps(report, indent=2))
        return
    if shutil.disk_usage(ROOT).free < 107374182400 + 2_000_000:
        raise ValueError("Free disk reserve would be exceeded")
    report = {"commit": COMMIT, "created_utc": datetime.now(timezone.utc).isoformat(),
              "http_concurrency": 1, "products": [], "status": "source_for_review_not_executed",
              "limitations": "Source pin is not a reconstruction of all original runtime dependencies"}
    targets = [("commit.json", f"https://api.github.com/repos/maxisi/ringdown/commits/{COMMIT}")]
    targets += [(name, f"https://raw.githubusercontent.com/maxisi/ringdown/{COMMIT}/{name}") for name in FILES]
    for name, url in targets:
        with urlopen(url, timeout=30) as response:
            payload = response.read(250_001)
        if len(payload) > 250_000:
            raise ValueError("Source exceeds bounded download")
        if name == "commit.json" and json.loads(payload)["sha"] != COMMIT:
            raise ValueError("Commit mismatch")
        path = directory / name
        path.parent.mkdir(exist_ok=True)
        if path.exists() and path.read_bytes() != payload:
            raise ValueError("Existing source differs; never overwrite")
        path.write_bytes(payload)
        report["products"].append({"url": url, "path": str(path.relative_to(ROOT)),
            "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()})
    report["bytes"] = sum(item["bytes"] for item in report["products"])
    manifest.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
