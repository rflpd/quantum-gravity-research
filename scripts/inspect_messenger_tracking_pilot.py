#!/usr/bin/env python3
"""Decode pilot ODF fields with PDS4 Tools and label-defined packed bits."""

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

import numpy as np
from pds4_tools import pds4_read
from fetch_messenger_tracking_pilot import DEST, NS, PRODUCTS, ROOT


def unpack_unsigned(words, start, stop):
    if not 1 <= start <= stop <= 32:
        raise ValueError("Invalid 32-bit field extent")
    return (words >> (32 - stop)) & ((1 << (stop - start + 1)) - 1)


def main():
    summaries = []
    for name in PRODUCTS:
        label_path = DEST / f"data-odf/2015/{name}.xml"
        label = ET.parse(label_path).getroot()
        file_node = label.find("p:File_Area_Observational/p:File", NS)
        payload = label_path.with_suffix(".dat").read_bytes()
        if hashlib.md5(payload).hexdigest() != file_node.findtext("p:md5_checksum", namespaces=NS):
            raise ValueError("ODF checksum mismatch")
        structures = pds4_read(str(label_path), quiet=True)
        table = structures["ODF Orbit Data Group Data"].data
        definition = next(t for t in label.findall("p:File_Area_Observational/p:Table_Binary", NS)
                          if t.findtext("p:name", namespaces=NS) == "ODF Orbit Data Group Data")
        decoded = {}
        for field in definition.findall("p:Record_Binary/p:Field_Binary", NS):
            bits = field.findall("p:Packed_Data_Fields/p:Field_Bit", NS)
            if not bits or int(field.findtext("p:field_length", namespaces=NS)) != 4:
                continue
            words = table[field.findtext("p:name", namespaces=NS)].view(">u4")
            for bit in bits:
                if bit.findtext("p:data_type", namespaces=NS) != "UnsignedBitString":
                    raise ValueError("Unsupported signed packed field")
                decoded[bit.findtext("p:name", namespaces=NS)] = unpack_unsigned(
                    words, int(bit.findtext("p:start_bit_location", namespaces=NS)),
                    int(bit.findtext("p:stop_bit_location", namespaces=NS)))
        if not np.all(decoded["Format ID"] == 2):
            raise ValueError("Unsupported ODF format")
        fractional_ms = decoded["Record Time Tag, fractional part"]
        if np.any(fractional_ms >= 1000):
            raise ValueError("Invalid fractional milliseconds")
        types = decoded["Data Type ID"]
        units = {11: "Hz", 12: "Hz", 13: "Hz", 37: "RU", 41: "ns"}
        if any(int(t) not in units for t in types):
            raise ValueError("Observable type requires additional unit decoding")
        times = table["Record Time Tag, integer part"].astype(float) + fractional_ms / 1000
        values = table["Observable, integer part"].astype(float) + table["Observable, fractional part"] * 1e-9
        out = ROOT / f"data/index/{name}_decoded.csv"
        with out.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["record_index", "seconds_from_file_reference", "data_type_id",
                             "observable", "unit", "receiving_station", "transmitting_station", "validity_flag"])
            for i in range(len(table)):
                writer.writerow([i, f"{times[i]:.3f}", int(types[i]), f"{values[i]:.9f}", units[int(types[i])],
                                 int(decoded["Receiving Station ID"][i]),
                                 int(decoded["Transmitting Station ID"][i]),
                                 int(decoded["Data Validity Indicator"][i])])
        summaries.append({"product": name, "records": len(table),
                          "data_type_counts": dict(Counter(map(int, types))),
                          "receiving_stations": sorted(set(map(int, decoded["Receiving Station ID"]))),
                          "invalid_records": int(np.count_nonzero(decoded["Data Validity Indicator"])),
                          "time_reversals": int(np.count_nonzero(np.diff(times) < 0)),
                          "reference_group": str(structures["ODF File Label Group Data"].data),
                          "output_sha256": hashlib.sha256(out.read_bytes()).hexdigest()})
    report = {"reader": "pds4_tools 1.4", "products": summaries,
              "limitations": "No UTC/TDB conversion, range ambiguity resolution, orbit fit or residual inference. Raw validity flags retained."}
    (ROOT / "data/index/messenger_tracking_pilot_decode.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
