#!/usr/bin/env python3
"""Summarize calibration gains and retain a traceable raw-record outlier."""

import csv
import hashlib
import json
import struct
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DERIVED = ROOT / "data/derived/messenger_reference_residuals"


def main():
    january = "mess_rs_15006_006_odf"
    before = np.genfromtxt(DERIVED / (january + "_no_media_c12.csv"), delimiter=",", names=True)
    after = np.genfromtxt(DERIVED / (january + "_media_c12.csv"), delimiter=",", names=True)
    if not np.array_equal(before["tdb_seconds_j2000"], after["tdb_seconds_j2000"]) or not np.array_equal(before["observed_hz"], after["observed_hz"]):
        raise ValueError("Correction comparison does not use identical observations")
    with (ROOT / "data/index/mess_rs_15035_035_odf_decoded.csv").open() as handle:
        raw = list(csv.DictReader(handle))
    item = raw[4218]
    path = ROOT / "data/raw/messenger-tracking-pilot/data-odf/2015/mess_rs_15035_035_odf.dat"
    payload = path.read_bytes()
    offset = 152028
    sec, packed, integer, fraction, flags = struct.unpack_from(">IIiiI", payload, offset)
    value = integer + fraction * 1e-9
    if int(item["record_index"]) != 4218 or abs(value - float(item["observable"])) > 1e-6 or (flags & 1) != 0:
        raise ValueError("Raw-record reproduction failed")
    rms_before = float(np.sqrt(np.mean(before["residual_hz"] ** 2)))
    rms_after = float(np.sqrt(np.mean(after["residual_hz"] ** 2)))
    report = {"january": {"identical_compressed_observations": len(before), "rms_before_hz": rms_before,
                          "rms_after_hz": rms_after, "improvement_factor": rms_before / rms_after},
              "february_record": {"record_index_zero_based": 4218, "byte_offset": offset,
                                  "record_hex": payload[offset:offset+36].hex(), "odf_sha256": hashlib.sha256(payload).hexdigest(),
                                  "observable_hz": value, "validity_flag": 0,
                                  "prior_observable_hz": float(raw[4217]["observable"]),
                                  "next_observable_hz": float(raw[4219]["observable"]),
                                  "utc": "2015-02-04T14:28:09.500Z",
                                  "status": "isolated extreme raw datum; cause not established"},
              "gate": "Baseline orbit fit remains incomplete; dilaton fitting not yet justified."}
    (DERIVED / "checks_summary.json").write_text(json.dumps(report, indent=2) + "\n")
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), constrained_layout=True)
    hours = (before["tdb_seconds_j2000"] - before["tdb_seconds_j2000"][0]) / 3600
    axes[0].plot(hours, before["residual_hz"] * 1000, label="Without atmosphere corrections", color="#ba4b34")
    axes[0].plot(hours, after["residual_hz"] * 1000, label="With atmosphere corrections", color="#177e89")
    axes[0].set(title="January 6: reference-trajectory Doppler check", xlabel="Hours from first compressed observation", ylabel="Residual (mHz)")
    axes[0].legend()
    neighborhood = raw[4213:4224]
    seconds = np.array([float(r["seconds_from_file_reference"]) - float(item["seconds_from_file_reference"]) for r in neighborhood])
    values = np.array([float(r["observable"]) for r in neighborhood])
    axes[1].plot(seconds, values, "o-", color="#754c93")
    axes[1].set_yscale("log")
    axes[1].set(title="February 4: isolated raw ODF outlier, archive validity flag = 0", xlabel="Seconds from 14:28:09.500 UTC", ylabel="Recorded Doppler (Hz, log scale)")
    for axis in axes:
        axis.grid(alpha=0.2)
    fig.savefig(DERIVED / "calibration_and_raw_outlier.png", dpi=160)
    plt.close(fig)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
