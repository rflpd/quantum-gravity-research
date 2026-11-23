#!/usr/bin/env python3
"""Fetch earlier-stage station-65 tracking for the February ODF audit."""

import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from fetch_messenger_tracking_pilot import NS, ROOT, fetch


def main():
    relative = "data-tnf/2015/150350725sc236dss65_tnf.xml"
    label_path, label_entry = fetch(relative)
    label = ET.parse(label_path).getroot()
    node = label.find("p:File_Area_Observational/p:File", NS)
    name = node.findtext("p:file_name", namespaces=NS)
    if Path(name).name != name:
        raise ValueError("Nonlocal filename in PDS label")
    path, entry = fetch(str(Path(relative).parent / name))
    expected_size = int(node.findtext("p:file_size", namespaces=NS))
    expected_md5 = node.findtext("p:md5_checksum", namespaces=NS)
    if path.stat().st_size != expected_size:
        raise ValueError("TNF size differs from publisher label")
    if hashlib.md5(path.read_bytes()).hexdigest() != expected_md5:
        raise ValueError("TNF MD5 differs from publisher label")
    entry.update(publisher_md5=expected_md5, publisher_verification="passed")
    tables = []
    for table in label.findall("p:File_Area_Observational/p:Table_Binary", NS):
        offset = int(table.findtext("p:offset", namespaces=NS))
        count = int(table.findtext("p:records", namespaces=NS))
        length = int(table.findtext("p:Record_Binary/p:record_length", namespaces=NS))
        if offset < 0 or count < 0 or length <= 0 or offset + count * length > expected_size:
            raise ValueError("TNF table extends outside verified file")
        tables.append({"name": table.findtext("p:name", namespaces=NS),
                       "records": count, "offset": offset, "record_bytes": length})
    report = {"files": [label_entry, entry], "tables": tables,
              "start": label.findtext("p:Observation_Area/p:Time_Coordinates/p:start_date_time", namespaces=NS),
              "stop": label.findtext("p:Observation_Area/p:Time_Coordinates/p:stop_date_time", namespaces=NS),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "interpretation": "Earlier-stage tracking from the same observing pass, not independent astronomical evidence."}
    output = ROOT / "data/index/messenger_tnf_pilot_manifest.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
