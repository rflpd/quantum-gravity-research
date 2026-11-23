#!/usr/bin/env python3
"""Read archived SPK provenance and bound a nominal attitude-offset component."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

import numpy as np
import spiceypy as spice

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    kernel = ROOT / "data/raw/messenger-kernels/msgr_140501_150429_recon_gsfc_1.bsp"
    expected = json.loads((ROOT / "data/index/messenger_kernel_verification.json").read_text())["kernel_sha256"]
    if digest(kernel) != expected:
        raise ValueError("Trajectory integrity mismatch")
    handle = spice.dafopr(str(kernel))
    try:
        count, comments, complete = spice.dafec(handle, 10000, 255)
        if not complete:
            raise ValueError("Comments exceed reviewed extraction bound")
        comments = "\n".join(comments[:count]) + "\n"
    finally:
        spice.dafcls(handle)
    out = ROOT / "data/derived/messenger_reference_residuals" / datetime.now(timezone.utc).strftime("geometry_%Y%m%dT%H%M%S%fZ")
    out.mkdir(exist_ok=False)
    comment_path = out / "trajectory_comments.txt"
    comment_path.write_text(comments)
    attitude_path = ROOT / "data/index/messenger_attitude_verification.json"
    attitude = json.loads(attitude_path.read_text())
    files = {Path(path): expected for path, expected in attitude["files_sha256"].items()}
    rows = []
    products = json.loads((ROOT / "data/index/messenger_tracking_pilot_manifest.json").read_text())["products"]
    try:
        for path, expected in files.items():
            if digest(path) != expected:
                raise ValueError("Attitude or clock input integrity mismatch")
            spice.furnsh(str(path))
        for product in products:
            start, stop = [float(spice.str2et(product[key])) for key in ("start", "stop")]
            epochs = np.linspace(start, stop, int((stop-start) / 60) + 2)
            derivatives = []
            offset = np.array([0., 0., .89662])
            for step in (1., .5, .25):
                velocities = np.array([(spice.pxform("MSGR_SPACECRAFT", "J2000", t+step) @ offset -
                                         spice.pxform("MSGR_SPACECRAFT", "J2000", t-step) @ offset) / (2*step)
                                        for t in epochs])
                derivatives.append(velocities)
            speeds = np.linalg.norm(derivatives[-1], axis=1)
            rows.append({"product": product["lid"], "sampled_epochs": len(epochs),
                "max_rotational_offset_speed_m_s": float(speeds.max()),
                "rms_rotational_offset_speed_m_s": float(np.sqrt(np.mean(speeds**2))),
                "illustrative_max_rotational_doppler_scale_hz": float(2 * 8.4e9 / 299792458. * speeds.max()),
                "max_derivative_change_1_to_half_s_m_s": float(np.linalg.norm(derivatives[1]-derivatives[0], axis=1).max()),
                "max_derivative_change_half_to_quarter_s_m_s": float(np.linalg.norm(derivatives[2]-derivatives[1], axis=1).max())})
    finally:
        spice.kclear()
    report = {"created_utc": datetime.now(timezone.utc).isoformat(), "spiceypy_version": spice.__version__,
        "trajectory_sha256": digest(kernel), "comments_sha256": digest(comment_path),
        "comment_lines": count, "attitude_manifest_sha256": digest(attitude_path),
        "comments_mention_center_of_mass": "center of mass" in comments.lower(),
        "comments_mention_offset_089662": "0.89662" in comments,
        "nominal_origin_translation_m": .89662, "arcs": rows,
        "phase_center_applied": False, "full_dynamical_fit_performed": False,
        "decision": "Keep Mercury as calibration/weak-field benchmark; no demonstrated new-force reach yet",
        "limitations": ["Nominal translation magnitude only; sign and exact 2015 trajectory mass center still unresolved",
            "Finite differences test numerical stability of interpolated attitude, not telemetry accuracy",
            "Speed norm bounds only rotational projection at sampled epochs, not a continuous maximum or complete range-rate effect",
            "Doppler scale uses an illustrative constant 8.4 GHz downlink and instantaneous reciprocal path",
            "No line-of-sight geometry, changing sightline, light-time iteration, ramp integration, switching, station or force-model fit",
            "Cannot compare this upper component scale directly to residual RMS to infer an actual correction or gravity constraint",
            "SPK explicitly derives from fitted DSN/MLA measurements and is not independent validation data"],
        "script_sha256": digest(Path(__file__))}
    (out / "geometry_reach.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"output": str(out), **report}, indent=2))


if __name__ == "__main__":
    main()
