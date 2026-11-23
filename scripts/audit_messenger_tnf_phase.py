#!/usr/bin/env python3
"""Trace the pilot ODF outlier to archived receiver phase and noise metadata."""

import csv
import hashlib
import json
import struct
from datetime import datetime, timedelta
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
from pds4_tools import pds4_read

from fetch_messenger_tracking_pilot import DEST, NS, ROOT

PRODUCT = "150350725sc236dss65_tnf"
ODF = "mess_rs_15035_035_odf"
FORMATS = {"UnsignedMSB4": ">I", "SignedMSB4": ">i", "UnsignedMSB2": ">H",
           "UnsignedByte": ">B", "IEEE754MSBDouble": ">d", "IEEE754MSBSingle": ">f"}


def column(table, name):
    matches = [key for key in table.dtype.names if key == name or key.endswith(", " + name)]
    if len(matches) != 1:
        raise ValueError(f"Field {name} missing or ambiguous")
    return table[matches[0]].reshape(-1)


def phase_difference(before, after):
    """Difference in cycles without rounding full 64-bit phases to doubles."""
    for value in (*before, *after):
        if not 0 <= int(value) < 2**32 or int(value) != value:
            raise ValueError("Phase components must be unsigned 32-bit integers")
    a_hi, a_lo, a_frac = map(int, before)
    b_hi, b_lo, b_frac = map(int, after)
    return (b_hi - a_hi) * 2**32 + (b_lo - a_lo) + (b_frac - a_frac) / 2**32


def field_layout(node, wanted, offset=0):
    result = []
    for field in node.findall("p:Field_Binary", NS):
        if field.findtext("p:name", namespaces=NS) == wanted:
            result.append((offset + int(field.findtext("p:field_location", namespaces=NS)) - 1,
                           field.findtext("p:data_type", namespaces=NS)))
    for group in node.findall("p:Group_Field_Binary", NS):
        if int(group.findtext("p:repetitions", namespaces=NS)) != 1:
            raise ValueError("Repeated group needs explicit index")
        result.extend(field_layout(group, wanted, offset + int(group.findtext("p:group_location", namespaces=NS)) - 1))
    return result


def verify_product(label_path):
    label = ET.parse(label_path).getroot()
    node = label.find("p:File_Area_Observational/p:File", NS)
    name = node.findtext("p:file_name", namespaces=NS)
    if Path(name).name != name:
        raise ValueError("Nonlocal data file")
    payload = (label_path.parent / name).read_bytes()
    if len(payload) != int(node.findtext("p:file_size", namespaces=NS)) or hashlib.md5(payload).hexdigest() != node.findtext("p:md5_checksum", namespaces=NS):
        raise ValueError("Publisher verification failed")
    return label, payload


def integration_seconds(label, payload, index):
    table = next(t for t in label.findall("p:File_Area_Observational/p:Table_Binary", NS)
                 if t.findtext("p:name", namespaces=NS) == "ODF Orbit Data Group Data")
    record = table.find("p:Record_Binary", NS)
    record_offset = int(table.findtext("p:offset", namespaces=NS)) + index * int(record.findtext("p:record_length", namespaces=NS))
    for field in record.findall("p:Field_Binary", NS):
        for bit in field.findall("p:Packed_Data_Fields/p:Field_Bit", NS):
            if bit.findtext("p:name", namespaces=NS) == "Item 21":
                size = int(field.findtext("p:field_length", namespaces=NS))
                offset = record_offset + int(field.findtext("p:field_location", namespaces=NS)) - 1
                start = int(bit.findtext("p:start_bit_location", namespaces=NS))
                stop = int(bit.findtext("p:stop_bit_location", namespaces=NS))
                word = int.from_bytes(payload[offset:offset+size], "big")
                return ((word >> (8 * size - stop)) & ((1 << (stop - start + 1)) - 1)) * .01
    raise ValueError("ODF integration field missing")


def main():
    label_path = DEST / f"data-tnf/2015/{PRODUCT}.xml"
    label, payload = verify_product(label_path)
    name = "Downlink Carrier Phase            (Data Type 01)"
    definition = next(t for t in label.findall("p:File_Area_Observational/p:Table_Binary", NS)
                      if t.findtext("p:name", namespaces=NS) == name)
    data = pds4_read(str(label_path), quiet=True, lazy_load=True)[" ".join(name.split())].data
    sec = column(data, "sec")
    if not np.all(column(data, "year") == 2015) or not np.all(column(data, "doy") == 35):
        raise ValueError("Unexpected TNF day")
    if not np.all(column(data, "dl_dss_id") == 65) or not np.all(column(data, "scft_id") == 236):
        raise ValueError("Unexpected observing link")
    if np.any(np.diff(sec) <= 0):
        raise ValueError("TNF times are not strictly increasing")
    odf_label, odf_payload = verify_product(DEST / f"data-odf/2015/{ODF}.xml")
    with (ROOT / f"data/index/{ODF}_decoded.csv").open() as handle:
        odf_rows = list(csv.DictReader(handle))
    target = odf_rows[4218]
    if int(target["data_type_id"]) != 12 or int(target["receiving_station"]) != 65:
        raise ValueError("Unexpected suspect ODF link/type")
    epoch = datetime(1950, 1, 1)
    day = datetime(2015, 2, 4)
    center = (epoch + timedelta(seconds=float(target["seconds_from_file_reference"])) - day).total_seconds()
    duration = integration_seconds(odf_label, odf_payload, 4218)
    if duration <= 0:
        raise ValueError("Nonpositive count interval")
    endpoints = []
    for time in (center - duration / 2, center + duration / 2):
        matches = np.flatnonzero(sec == time)
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous TNF phase endpoint")
        endpoints.append(int(matches[0]))
    fields = ["year", "doy", "sec", "rec_seq_num", "dl_dss_id", "dl_chan_num", "carr_lock_stat",
              "fts_vld_flag", "time_tag_corr_flag", "type_time_corr_flag", "dop_noise", "dl_freq",
              "dop_resid", "slipped_cycles", "phs_hi_0", "phs_lo_0", "phs_frac_0"]
    selected = np.flatnonzero(np.abs(sec - center) <= 60)
    offset = int(definition.findtext("p:offset", namespaces=NS))
    record = definition.find("p:Record_Binary", NS)
    length = int(record.findtext("p:record_length", namespaces=NS))
    layouts = {name: field_layout(record, name) for name in fields}
    if any(len(value) != 1 for value in layouts.values()):
        raise ValueError("Ambiguous independent binary decode")
    window = []
    for index in selected:
        row = {"tnf_record_index": int(index), "byte_offset": offset + int(index) * length}
        for field in fields:
            location, type_ = layouts[field][0]
            decoded = struct.unpack_from(FORMATS[type_], payload, row["byte_offset"] + location)[0]
            value = column(data, field)[index].item()
            if decoded != value:
                raise ValueError(f"PDS4/struct disagreement at {index}, {field}")
            row[field] = value
        window.append(row)
    def phase(index):
        return tuple(column(data, field)[index] for field in ("phs_hi_0", "phs_lo_0", "phs_frac_0"))
    first, last = endpoints
    actual_cycles = phase_difference(phase(first), phase(last))
    predicted_cycles = duration * float(column(data, "dl_freq")[first] + column(data, "dl_freq")[last]) / 2
    deficit = predicted_cycles - actual_cycles
    # The endpoint-frequency trapezoid is diagnostic, not a complete TNF-to-ODF conversion.
    reference = np.genfromtxt(ROOT / f"data/derived/messenger_reference_residuals/{ODF}_media_c1.csv", delimiter=",", names=True)
    matching = np.flatnonzero(np.abs(reference["observed_hz"] - float(target["observable"])) < 1e-6)
    if len(matching) != 1:
        raise ValueError("Suspect ODF observation not unique in uncompressed results")
    residual = float(reference["residual_hz"][matching[0]])
    noise = column(data, "dop_noise")
    bad_noise = np.flatnonzero((noise < 0) | (noise > 1000) | ~np.isfinite(noise))
    flags = []
    for index in bad_noise:
        overlapping = []
        for row in odf_rows:
            if int(row["receiving_station"]) != 65 or int(row["data_type_id"]) not in (11, 12, 13):
                continue
            count = integration_seconds(odf_label, odf_payload, int(row["record_index"]))
            mid = (epoch + timedelta(seconds=float(row["seconds_from_file_reference"])) - day).total_seconds()
            if mid - count/2 <= sec[index] + .9 and mid + count/2 >= sec[index]:
                overlapping.append(int(row["record_index"]))
        flags.append({"tnf_record_index": int(index), "utc": (day + timedelta(seconds=float(sec[index]))).isoformat(),
                      "dop_noise_hz": float(noise[index]), "overlapping_odf_records": overlapping})
    gaps = [{"following_record_index": int(i+1), "from_seconds_of_day": float(sec[i]),
             "to_seconds_of_day": float(sec[i+1]), "elapsed_seconds": float(sec[i+1]-sec[i])}
            for i in np.flatnonzero(np.diff(sec) != 1)]
    checks = {"noise_flag_overlaps_suspect_odf": any(4218 in flag["overlapping_odf_records"] for flag in flags),
              "time_gap_within_count_interval": bool(np.any(np.diff(sec[first:last+1]) > 1)),
              "phase_deficit_matches_residual_within_one_hz": abs(residual-deficit/duration) < 1.0}
    if not all(checks.values()):
        raise ValueError(f"Previously established artifact does not reproduce: {checks}")
    report = {"tnf_product": PRODUCT, "tnf_sha256": hashlib.sha256(payload).hexdigest(),
              "tnf_label_sha256": hashlib.sha256(label_path.read_bytes()).hexdigest(),
              "odf_product": ODF, "odf_sha256": hashlib.sha256(odf_payload).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "odf_record_index": 4218, "odf_utc": (day + timedelta(seconds=center)).isoformat(),
              "odf_count_interval_seconds": duration, "tnf_endpoint_indices": endpoints,
              "phase_accumulation_cycles": actual_cycles, "endpoint_frequency_trapezoid_cycles": predicted_cycles,
              "phase_deficit_cycles": deficit, "phase_deficit_per_count_interval_hz": deficit/duration,
              "uncompressed_reference_residual_hz": residual,
              "residual_minus_phase_deficit_per_interval_hz": residual-deficit/duration,
              "independent_decode_records": len(window), "independent_decode_fields_per_record": len(fields),
              "downlink_records": len(data), "median_reported_dop_noise_hz": float(np.median(noise)),
              "noise_outside_label_range": flags, "non_one_second_intervals": gaps,
              "reproduction_checks": checks,
              "interpretation": "Coincident time/phase discontinuity and out-of-range receiver noise account for the ODF spike to the accuracy of a local trapezoid check; tracking/processing failure is strongly supported, not a GR anomaly.",
              "limitations": ["Same observing pass, not independent astronomical confirmation",
                              "No complete TNF-to-ODF reduction or hardware root cause",
                              "Noise flagging is retrospective QC, not a blinded selection rule",
                              "No raw data corrected or deleted; no science sample automatically filtered"]}
    output = ROOT / "data/derived/messenger_reference_residuals"
    with (output / "tnf_phase_outlier_window.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(window[0]))
        writer.writeheader()
        writer.writerows(window)
    (output / "tnf_phase_audit.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
