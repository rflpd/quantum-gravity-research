#!/usr/bin/env python3
"""Check SPK coverage and state evaluation across both pilot tracking arcs."""

import hashlib
import json
from pathlib import Path

import numpy as np
import spiceypy as spice
from astropy.time import Time

ROOT = Path(__file__).resolve().parents[1]


def main():
    kernel = ROOT / "data/raw/messenger-kernels/msgr_140501_150429_recon_gsfc_1.bsp"
    manifest = json.loads((ROOT / "data/index/messenger_kernel_download.json").read_text())
    if hashlib.sha256(kernel.read_bytes()).hexdigest() != manifest["sha256"]:
        raise ValueError("Kernel hash differs from completed download")
    products = json.loads((ROOT / "data/index/messenger_tracking_pilot_manifest.json").read_text())["products"]
    coverage = spice.spkcov(str(kernel), -236)
    spice.furnsh(str(kernel))
    results = []
    try:
        for product in products:
            bounds = [(Time(product[key], scale="utc").tdb - Time(2451545.0, format="jd", scale="tdb")).to_value("sec")
                      for key in ("start", "stop")]
            buffered = [bounds[0] - 3600, bounds[1] + 3600]
            if not spice.wnincd(*buffered, coverage):
                raise ValueError("Gap in kernel coverage of a buffered pilot arc")
            epochs = np.linspace(*buffered, int((buffered[1] - buffered[0]) / 60) + 2)
            states = np.array([spice.spkezr("-236", t, "J2000", "NONE", "199")[0] for t in epochs])
            if not np.all(np.isfinite(states)):
                raise ValueError("Non-finite SPK states")
            results.append({"product": product["lid"], "coverage_with_one_hour_buffer": True,
                            "state_evaluations": len(epochs), "frame": "J2000", "origin": "Mercury center",
                            "aberration": "NONE", "min_radius_km": float(np.linalg.norm(states[:, :3], axis=1).min()),
                            "max_radius_km": float(np.linalg.norm(states[:, :3], axis=1).max())})
    finally:
        spice.kclear()
    report = {"spiceypy_version": spice.__version__, "kernel_sha256": manifest["sha256"],
              "objects": [-236], "coverage_interval_count": spice.wncard(coverage), "arcs": results,
              "interpretation": "Reference trajectory coverage/readability verified; this is a fitted model, not an independent gravity test."}
    out = ROOT / "data/index/messenger_kernel_verification.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
