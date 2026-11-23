#!/usr/bin/env python3
"""Acquire label-verified calibration products for the tracking pilot."""

import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from fetch_messenger_tracking_pilot import NS, ROOT, fetch


LABELS = [
    "calib/tro/mess_rs_2015001_2015032_tro.xml",
    "calib/tro/mess_rs_2015032_2015060_tro.xml",
    "calib/ion/mess_rs_2015001_032_dp_ion.xml",
    "calib/ion/mess_rs_2015032_060_dp_ion.xml",
    "calib/ant/mess_rs_ant.xml",
    "calib/mdm/mess_rs_mdm.xml",
    "calib/wea/mess_rs_2015001_130_10_wea.xml",
    "calib/wea/mess_rs_2015001_130_40_wea.xml",
    "calib/wea/mess_rs_2015001_130_60_wea.xml",
]


def main():
    products = []
    for relative in LABELS:
        path, label_entry = fetch(relative)
        label = ET.parse(path).getroot()
        entries = [label_entry]
        for file_node in label.findall(".//p:File", NS):
            name = file_node.findtext("p:file_name", namespaces=NS)
            if Path(name).name != name:
                raise ValueError("Nonlocal filename in PDS label")
            data_path, entry = fetch(str(Path(relative).parent / name))
            expected_md5 = file_node.findtext("p:md5_checksum", namespaces=NS)
            size = file_node.findtext("p:file_size", namespaces=NS)
            if size and data_path.stat().st_size != int(size):
                raise ValueError(f"Size mismatch: {name}")
            if expected_md5 and hashlib.md5(data_path.read_bytes()).hexdigest() != expected_md5:
                raise ValueError(f"MD5 mismatch: {name}")
            entry["publisher_md5_status"] = "passed" if expected_md5 else "not_supplied"
            entries.append(entry)
        products.append({"label": relative,
                         "start": label.findtext("p:Observation_Area/p:Time_Coordinates/p:start_date_time", namespaces=NS),
                         "stop": label.findtext("p:Observation_Area/p:Time_Coordinates/p:stop_date_time", namespaces=NS),
                         "files": entries})
        # Preserve verified progress even if a later archive request fails.
        (ROOT / "data/index/messenger_ancillary_manifest.json").write_text(json.dumps(products, indent=2) + "\n")
        print(relative, "verified", flush=True)


if __name__ == "__main__":
    main()
