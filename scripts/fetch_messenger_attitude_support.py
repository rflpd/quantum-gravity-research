#!/usr/bin/env python3
"""Fetch small NAIF geometry/clock products with transport and local provenance."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import time

import requests

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://naif.jpl.nasa.gov/pub/naif/pds/data/mess-e_v_h-spice-6-v1.0/messsp_1000/data/"
FILES = ["fk/msgr_v231.tf", "fk/msgr_v231.lbl", "ik/msgr_rs_v110.ti", "ik/msgr_rs_v110.lbl",
         "sclk/messenger_2548.tsc", "sclk/messenger_2548.lbl", "ck/msgr_1501_v01.lbl", "ck/msgr_1502_v01.lbl"]


def main():
    files = []
    for relative in FILES:
        path = ROOT / "data/raw/messenger-kernels" / Path(relative).name
        headers = {}
        if not path.exists():
            for attempt in range(4):
                try:
                    with requests.get(BASE + relative, timeout=(10, 30), headers={"Accept-Encoding": "identity"}) as response:
                        response.raise_for_status()
                        payload = response.content
                        headers = dict(response.headers)
                    if not payload or ("Content-Length" in headers and len(payload) != int(headers["Content-Length"])):
                        raise ValueError("Empty or incomplete response")
                    temporary = path.with_suffix(path.suffix + ".part")
                    temporary.write_bytes(payload)
                    temporary.replace(path)
                    break
                except (requests.RequestException, ValueError):
                    if attempt == 3:
                        raise
                    time.sleep(2**attempt)
        payload = path.read_bytes()
        if path.suffix in (".tf", ".ti", ".tsc") and not payload.startswith(b"KPL/"):
            raise ValueError("Not a SPICE text kernel")
        files.append({"url": BASE + relative, "path": str(path.relative_to(ROOT)), "bytes": len(payload),
                      "sha256": hashlib.sha256(payload).hexdigest(), "last_modified": headers.get("Last-Modified"),
                      "publisher_digest": "not supplied in retrieved PDS3 label; local hash is not publisher authentication"})
        report = {"files": files, "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
                  "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  "status": "Acquisition only; geometry and clock semantics require SPICE validation"}
        (ROOT / "data/index/messenger_attitude_support_manifest.json").write_text(json.dumps(report, indent=2) + "\n")
        print(relative, len(payload), "bytes", flush=True)


if __name__ == "__main__":
    main()
