#!/usr/bin/env python3
"""Check paired full-conversion runs without dropping any tracking observations."""

import hashlib
import json
from pathlib import Path

import numpy as np
from astropy.time import Time
from audit_messenger_media_boundary import compare_arrays, WARNING

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "data/derived/messenger_reference_residuals"


def main():
    reports = []
    for product, compression, month in (("mess_rs_15006_006_odf", 12, "jan"), ("mess_rs_15035_035_odf", 1, "feb")):
        stem = f"{product}_media_c{compression}"
        paths = [DIRECTORY / f"{stem}{suffix}.csv" for suffix in ("", "_precise_time")]
        before, after = [np.genfromtxt(path, delimiter=",", names=True) for path in paths]
        delta = compare_arrays(before, after)
        metadata = json.loads((DIRECTORY / f"{stem}_precise_time.json").read_text())
        for name, expected in metadata["ionosphere_inputs_sha256"].items():
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
                raise ValueError("Calibration input changed since run")
        changed = np.flatnonzero(np.abs(delta) > 1e-4)
        rows = []
        for i in changed:
            utc = Time(2451545., float(before["tdb_seconds_j2000"][i]) / 86400, format="jd", scale="tdb").utc.isot
            rows.append({"index": int(i), "utc": utc, "before_hz": float(before["residual_hz"][i]),
                         "precise_hz": float(after["residual_hz"][i])})
        elsewhere = np.abs(delta) <= 1e-4
        log = DIRECTORY / f"{month}_precise_time.log"
        reports.append({"product": product, "compression_ratio": compression, "identical_observations": len(before),
            "changes_larger_than_0_1_millihertz": rows,
            "max_other_change_hz": float(np.max(np.abs(delta[elsewhere]))) if np.any(elsewhere) else None,
            "precise_rms_hz": metadata["rms_hz"], "precise_median_absolute_hz": metadata["median_absolute_hz"],
            "boundary_warning_count": len(WARNING.findall(log.read_text())),
            "adapter_statistics": metadata["time_adapter_statistics"],
            "files_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths + [log]}})
    result = {"runs": reports, "interpretation": "Original coefficients and observations preserved; pilot timing correction, not an orbit fit or gravity test.",
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (DIRECTORY / "precise_time_comparison.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
