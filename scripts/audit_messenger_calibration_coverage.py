#!/usr/bin/env python3
"""Associate pilot arcs with antenna changes and published maneuver records."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from pds4_tools import pds4_read

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/messenger-tracking-pilot"


def table(relative):
    structures = pds4_read(str(RAW / relative), quiet=True)
    return next(s.data for s in structures if s.is_table())


def main():
    antenna = table("calib/ant/mess_rs_ant.xml")
    maneuvers = table("calib/mdm/mess_rs_mdm.xml")
    events = []
    for row in antenna:
        stamp = datetime(int(row["YEAR"]), 1, 1, tzinfo=timezone.utc) + timedelta(
            days=int(row["DOY"]) - 1, hours=int(row["Hour"]), minutes=int(row["Minute"]), seconds=float(row["Second"]))
        events.append((stamp, int(row["Downlink Antenna"]), int(row["Uplink Antenna"])))
    reversals = [{"previous_utc": events[i][0].isoformat(), "next_utc": events[i + 1][0].isoformat(),
                  "next_record_index_zero_based": i + 1}
                 for i in range(len(events) - 1) if events[i][0] > events[i + 1][0]]
    # The archive contains an out-of-order event; preserve it and sort for lookup.
    events.sort(key=lambda event: event[0])
    for left, right in zip(events, events[1:]):
        if left[0] == right[0] and left[1:] != right[1:]:
            raise ValueError("Conflicting antenna configurations at the same epoch")
    burns = []
    for row in maneuvers:
        start, stop = [datetime.strptime(str(row[key]).strip(), "%Y-%jT%H:%M:%S.%f").replace(tzinfo=timezone.utc)
                       for key in ("First Thruster Firing Time", "Last Thruster Firing Time")]
        burns.append((start, stop, str(row["Command ID"]).strip()))
    report = []
    products = json.loads((ROOT / "data/index/messenger_tracking_pilot_manifest.json").read_text())["products"]
    for product in products:
        start, stop = [datetime.fromisoformat(product[key].replace("Z", "+00:00")) for key in ("start", "stop")]
        previous = [event for event in events if event[0] <= start]
        if not previous:
            raise ValueError("No antenna configuration at arc start")
        selected = [previous[-1]] + [event for event in events if start < event[0] <= stop]
        overlaps = [b for b in burns if b[0] <= stop and b[1] >= start]
        nearest = min(burns, key=lambda b: min(abs((start - b[1]).total_seconds()), abs((stop - b[0]).total_seconds())))
        report.append({"product": product["lid"],
                       "antenna_configuration_events": [{"utc": event[0].isoformat(), "downlink_code": event[1], "uplink_code": event[2]} for event in selected],
                       "switches_during_arc": len(selected) - 1,
                       "maneuvers_overlapping_arc": [b[2] for b in overlaps],
                       "nearest_maneuver": {"id": nearest[2], "start": nearest[0].isoformat(), "stop": nearest[1].isoformat()}})
    out = ROOT / "data/index/messenger_calibration_coverage.json"
    out.write_text(json.dumps({"arcs": report, "antenna_source_time_reversals": reversals,
                              "limitation": "Event association only. Antenna phase-center geometry, attitude, propagation corrections and maneuver dynamics are not implemented."}, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
