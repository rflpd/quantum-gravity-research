#!/usr/bin/env python3
"""Audit the released Tudat ionosphere boundary warning without changing data."""

import argparse
import hashlib
import json
from datetime import datetime, timedelta
from pathlib import Path
import re
from urllib.request import urlopen

from astropy.time import Time
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCE_COMMIT = "2300d7fe3d7db4db9a78dd4a9a4a713f614da22d"
SOURCE_BLOB = "3f8989209021ffb4a29598c1724fc773c9246276"
SOURCE_URL = (f"https://raw.githubusercontent.com/tudat-team/tudatpy/{SOURCE_COMMIT}/"
              "src/tudat/astro/observation_models/corrections/atmosphereCorrection.cpp")
EPOCH = datetime(2000, 1, 1, 12)
INTERVAL = re.compile(r"FROM\(([^)]+)\)TO\(([^)]+)\)DSN\(([^)]+)\)SCID\((\d+)\)")
WARNING = re.compile(r"selected time \(([\d.]+)\) is over end time \(([\d.]+)\)")


def parse_dsn_date(value):
    for format_ in ("%y/%m/%d,%H:%M:%S.%f", "%y/%m/%d,%H:%M:%S", "%y/%m/%d,%H:%M"):
        try:
            return datetime.strptime(value, format_)
        except ValueError:
            pass
    raise ValueError(f"Unsupported DSN timestamp: {value}")


def ion_intervals(text):
    # Parse only interval metadata, not polynomial coefficients or other TRK-2-23 commands.
    result = []
    for number, line in enumerate(text.splitlines(), 1):
        code = line.split("#", 1)[0].strip()
        if not code.startswith("FROM("):
            continue
        match = INTERVAL.match(code)
        if not match or code[match.end():].strip() != ".":
            raise ValueError(f"Unsupported ionosphere interval on line {number}")
        start, stop, station, spacecraft = match.groups()
        start, stop = parse_dsn_date(start), parse_dsn_date(stop)
        if stop < start:
            raise ValueError("Reversed ionosphere interval")
        result.append({"start": start, "stop": stop, "station": station,
                       "spacecraft": int(spacecraft), "line": number})
    if not result:
        raise ValueError("No ionosphere intervals found")
    return result


def git_blob_hash(payload):
    return hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()


def diagnostic_extended_interval(text):
    original = "FROM(15/02/04,08:58:00.001)TO(15/02/04,10:48)DSN(C60)SCID(236)."
    extended = "FROM(15/02/04,08:58:00.001)TO(15/02/04,10:48:00.001)DSN(C60)SCID(236)."
    if text.count(original) != 1:
        raise ValueError("Expected diagnostic interval not unique")
    return text.replace(original, extended)


def compare_arrays(before, after):
    if len(before) != len(after) or not len(before):
        raise ValueError("Different or empty observation collections")
    for field in ("tdb_seconds_j2000", "observed_hz", "link_id"):
        if not np.array_equal(before[field], after[field]):
            raise ValueError(f"Diagnostic changed observation identity: {field}")
    if not np.all(np.isfinite(before["residual_hz"])) or not np.all(np.isfinite(after["residual_hz"])):
        raise ValueError("Nonfinite residuals in diagnostic")
    return after["residual_hz"] - before["residual_hz"]


def compare_runs():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    directory = ROOT / "data/derived/messenger_reference_residuals"
    stem = "mess_rs_15035_035_odf_media_c1"
    before_file, after_file = directory / f"{stem}.csv", directory / f"{stem}_boundary_diagnostic.csv"
    before = np.genfromtxt(before_file, delimiter=",", names=True)
    after = np.genfromtxt(after_file, delimiter=",", names=True)
    delta = compare_arrays(before, after)
    changed = np.flatnonzero(np.abs(delta) > 1e-4)
    rows = []
    for index in changed:
        time = Time(2451545., float(before["tdb_seconds_j2000"][index]) / 86400, format="jd", scale="tdb")
        rows.append({"collection_index": int(index), "utc": time.utc.isot,
                     "before_residual_hz": float(before["residual_hz"][index]),
                     "diagnostic_residual_hz": float(after["residual_hz"][index]),
                     "change_hz": float(delta[index])})
    control_log = directory / "feb_media_c1.log"
    diagnostic_log = directory / "feb_boundary_diagnostic.log"
    report = {"identical_observations": len(before), "changed_more_than_0_1_millihertz": rows,
              "max_change_elsewhere_hz": float(np.max(np.abs(delta[np.abs(delta) <= 1e-4]))),
              "control_boundary_warning_count": len(WARNING.findall(control_log.read_text())),
              "diagnostic_boundary_warning_count": len(WARNING.findall(diagnostic_log.read_text())),
              "files_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (before_file, after_file, control_log, diagnostic_log)},
              "interpretation": "Controlled interval-extension diagnostic; no observations removed and no validated production correction.",
              "remaining_work": "Use full TDB-to-UTC conversion and an explicit supported boundary policy; do not promote this derived calibration to a science default."}
    (directory / "boundary_diagnostic_comparison.json").write_text(json.dumps(report, indent=2) + "\n")
    center = Time("2015-02-04T10:48:00", scale="utc").tdb
    center_seconds = ((center.jd1 - 2451545.) + center.jd2) * 86400
    x = before["tdb_seconds_j2000"] - center_seconds
    selected = np.abs(x) < 30
    fig, axis = plt.subplots(figsize=(9, 4.5), constrained_layout=True)
    axis.plot(x[selected], before["residual_hz"][selected], "o-", color="#b44937", label="Original calibration")
    axis.plot(x[selected], after["residual_hz"][selected], "s-", color="#177e89", label="1 ms interval-extension diagnostic")
    axis.set(xlabel="Seconds from 2015-02-04 10:48 UTC", ylabel="Doppler residual (Hz)",
             title="Calibration boundary produces a paired residual spike")
    axis.grid(alpha=.2)
    axis.legend()
    fig.savefig(directory / "boundary_diagnostic.png", dpi=160)
    plt.close(fig)
    print(json.dumps(report, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare", action="store_true", help="Also compare completed original and diagnostic runs")
    args = parser.parse_args()
    source = ROOT / "data/raw/tudat-reference/atmosphereCorrection_v1.0.0.cpp"
    if not source.exists():
        with urlopen(SOURCE_URL, timeout=30) as response:
            payload = response.read()
        if git_blob_hash(payload) != SOURCE_BLOB:
            raise ValueError("Upstream source blob mismatch")
        source.write_bytes(payload)
    if git_blob_hash(source.read_bytes()) != SOURCE_BLOB:
        raise ValueError("Cached upstream source blob mismatch")
    ion = ROOT / "data/raw/messenger-tracking-pilot/calib/ion/mess_rs_2015032_060_dp_ion.txt"
    intervals = ion_intervals(ion.read_text())
    log = ROOT / "data/derived/messenger_reference_residuals/feb_media.log"
    warnings = [(float(t), float(end)) for t, end in WARNING.findall(log.read_text())]
    if not warnings:
        raise ValueError("Expected boundary warning not present in reference run log")
    events = []
    for selected, end in sorted(set(warnings)):
        matches = [entry for entry in intervals if abs((entry["stop"] - EPOCH).total_seconds() - end) < 1e-6]
        if len(matches) != 1:
            raise ValueError("Warning does not uniquely identify a source interval")
        previous = matches[0]
        next_ = min((entry for entry in intervals
                     if entry["station"] == previous["station"]
                     and entry["spacecraft"] == previous["spacecraft"]
                     and entry["start"] > previous["stop"]), key=lambda entry: entry["start"])
        gap = (next_["start"] - previous["stop"]).total_seconds()
        # Astropy independently estimates the TDB-TT offset at the nominal UTC endpoint.
        delta = float(Time(previous["stop"], scale="utc").tt.delta_tdb_tt)
        overrun = selected - end
        events.append({"utc_endpoint": previous["stop"].isoformat(),
                       "station": previous["station"], "spacecraft": previous["spacecraft"],
                       "source_previous_line": previous["line"], "source_next_line": next_["line"],
                       "source_gap_seconds": gap, "warning_overrun_seconds": overrun,
                       "astropy_geocentric_tdb_minus_tt_seconds": delta,
                       "offset_agreement_seconds": abs(delta - overrun),
                       "selected_time_inside_gap": 0 < overrun < gap,
                       "warning_occurrences": warnings.count((selected, end)),
                       "selected_coordinate_datetime": (EPOCH + timedelta(seconds=selected)).isoformat()})
    report = {"events": events, "parsed_ionosphere_intervals": len(intervals),
              "source_url": SOURCE_URL, "source_commit": SOURCE_COMMIT, "source_git_blob": SOURCE_BLOB,
              "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "ion_file": str(ion.relative_to(ROOT)), "ion_sha256": hashlib.sha256(ion.read_bytes()).hexdigest(),
              "log_file": str(log.relative_to(ROOT)), "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "conclusion": "Released source converts station TDB with a TT-to-UTC routine; the independently calculated offset matches the warning inside a source-table gap.",
              "limitations": ["No upstream library patch applied", "No raw calibration modified",
                              "Geocentric offset check, not a complete station timing validation",
                              "Residual impact is recorded separately by --compare; a validated correction policy remains outstanding",
                              "No gravity inference"]}
    diagnostic = ROOT / "data/derived/messenger_reference_residuals/diagnostic_ionosphere_extended.txt"
    diagnostic.write_text(diagnostic_extended_interval(ion.read_text()))
    report["diagnostic_copy"] = {"path": str(diagnostic.relative_to(ROOT)),
                                 "sha256": hashlib.sha256(diagnostic.read_bytes()).hexdigest(),
                                 "change": "Extend preceding interval end by 1 ms without changing coefficients; diagnostic only. This also very slightly changes polynomial normalization throughout that interval.",
                                 "not_a_validated_scientific_correction": True}
    output = ROOT / "data/index/messenger_media_boundary_audit.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if args.compare:
        compare_runs()


if __name__ == "__main__":
    main()
