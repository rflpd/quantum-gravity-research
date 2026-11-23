#!/usr/bin/env python3
"""Verify pilot attitude coverage and antenna clock semantics, without corrections."""

import hashlib
import json
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import spiceypy as spice
from pds4_tools import pds4_read

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/messenger-kernels"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    files = [Path.home() / ".tudat/resource/spice_kernels/naif0012.tls"]
    files += [RAW / name for name in ("msgr_v231.tf", "msgr_rs_v110.ti", "messenger_2548.tsc")]
    for month in ("1501", "1502"):
        path = RAW / f"msgr_{month}_v01.bc"
        manifest = json.loads((ROOT / f"data/index/messenger_attitude_{month}_download.json").read_text())
        if digest(path) != manifest["sha256"]:
            raise ValueError("CK differs from verified download")
        files.append(path)
    products = json.loads((ROOT / "data/index/messenger_tracking_pilot_manifest.json").read_text())["products"]
    antenna_file = ROOT / "data/raw/messenger-tracking-pilot/calib/ant/mess_rs_ant.xml"
    structures = pds4_read(str(antenna_file), quiet=True)
    antenna = next(s.data for s in structures if s.is_table())
    report = {"spiceypy_version": spice.__version__, "files_sha256": {str(p): digest(p) for p in files},
              "arcs": [], "antenna_modes": {}}
    try:
        for path in files:
            spice.furnsh(str(path))
        modes = spice.gipool("INS-236100_OPERATING_MODES", 0, 100).reshape(-1, 2)
        for mode, instrument in modes:
            key = f"INS{instrument}"
            units = spice.gcpool(key + "_OFFSET_UNITS", 0, 1)[0]
            frame = spice.gcpool(key + "_OFFSET_FRAME", 0, 1)[0]
            if units != "METERS" or frame != "MSGR_SPACECRAFT":
                raise ValueError("Unreviewed antenna units or frame")
            report["antenna_modes"][str(mode)] = {"instrument_id": int(instrument), "units": units,
                "frame": frame, "offset": spice.gdpool(key + "_OFFSET", 0, 3).tolist()}
        events = []
        for row in antenna:
            if int(row["YEAR"]) != 2015:
                continue
            ert = datetime(2015, 1, 1) + timedelta(days=int(row["DOY"]) - 1,
                hours=int(row["Hour"]), minutes=int(row["Minute"]), seconds=float(row["Second"]))
            met = str(row["MET"]).strip()
            tdb = float(spice.scs2e(-236, met))
            events.append({"ert_utc": ert.isoformat(), "met": met, "spacecraft_tdb_j2000": tdb,
                "spacecraft_utc": spice.et2utc(tdb, "ISOC", 6),
                "ert_minus_spacecraft_seconds": float(spice.str2et(ert.isoformat()) - tdb),
                "downlink_mode": int(row["Downlink Antenna"]), "uplink_mode": int(row["Uplink Antenna"])})
        events.sort(key=lambda item: item["spacecraft_tdb_j2000"])
        for product in products:
            start, stop = [float(spice.str2et(product[key])) for key in ("start", "stop")]
            buffered = (start - 3600, stop + 3600)
            month = "1501" if "15006" in product["lid"] else "1502"
            coverage = spice.ckcov(str(RAW / f"msgr_{month}_v01.bc"), -236000, False, "INTERVAL", 0., "TDB")
            covered = bool(spice.wnincd(*buffered, coverage))
            epochs = np.linspace(*buffered, int((buffered[1] - buffered[0]) / 60) + 2)
            rotations = []
            missing = []
            for epoch in epochs:
                try:
                    rotations.append(spice.pxform("MSGR_SPACECRAFT", "J2000", epoch))
                except spice.utils.exceptions.SpiceNOFRAMECONNECT:
                    missing.append(float(epoch))
            matrix = np.asarray(rotations)
            if not len(matrix) or not np.all(np.isfinite(matrix)):
                raise ValueError("No finite attitude samples")
            errors = np.max(np.abs(matrix @ np.transpose(matrix, (0, 2, 1)) - np.eye(3)))
            determinant_error = np.max(np.abs(np.linalg.det(matrix) - 1))
            if errors > 1e-12 or determinant_error > 1e-12:
                raise ValueError("Invalid attitude rotation")
            previous = [event for event in events if event["spacecraft_tdb_j2000"] <= buffered[0]]
            selected = previous[-1:] + [event for event in events if buffered[0] < event["spacecraft_tdb_j2000"] <= buffered[1]]
            report["arcs"].append({"product": product["lid"], "continuous_coverage_with_one_hour_buffer": covered,
                "coverage_intervals_in_month": spice.wncard(coverage), "sampled_rotations": len(rotations),
                "missing_sample_epochs_tdb": missing, "max_orthogonality_error": float(errors),
                "max_determinant_error": float(determinant_error), "antenna_events_scet_selected": selected})
    finally:
        spice.kclear()
    report["limitations"] = ["Attitude and clock audit only; no phase-center correction applied",
        "ERT is Earth reception time, not the spacecraft switch epoch; use SCLK-converted MET",
        "FK documents two mechanical origins separated by 0.89662 m along Z; SPICE frame rotation alone does not translate origins",
        "Need antenna-origin to trajectory-center-of-mass mapping before physical offsets are applied",
        "Sample checks supplement continuous CK interval coverage, not a validation of telemetry accuracy",
        "Download hashes ensure local reproducibility; no publisher CK digest was supplied"]
    report["script_sha256"] = digest(Path(__file__))
    out = ROOT / "data/index/messenger_attitude_verification.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
