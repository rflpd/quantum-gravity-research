#!/usr/bin/env python3
"""Fetch a fixed ODF pilot with publisher checksum and local provenance."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET


BASE = "https://pds-ppi.igpp.ucla.edu/data/mess-rs-raw/"
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data/raw/messenger-tracking-pilot"
NS = {"p": "http://pds.nasa.gov/pds4/pds/v1"}
PRODUCTS = ("mess_rs_15035_035_odf", "mess_rs_15006_006_odf")


def fetch(relative):
    path = DEST / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with urlopen(BASE + relative, timeout=45) as response:
            payload = response.read()
        temporary = path.with_suffix(path.suffix + ".part")
        temporary.write_bytes(payload)
        temporary.replace(path)
    payload = path.read_bytes()
    return path, {
        "url": BASE + relative,
        "path": str(path.relative_to(ROOT)),
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "verified_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def main():
    files, products = [], []
    for name in PRODUCTS:
        label_path, entry = fetch(f"data-odf/2015/{name}.xml")
        files.append(entry)
        label = ET.parse(label_path).getroot()
        file_node = label.find("p:File_Area_Observational/p:File", NS)
        filename = file_node.findtext("p:file_name", namespaces=NS)
        if Path(filename).name != filename:
            raise ValueError("Unexpected filename in label")
        path, entry = fetch(f"data-odf/2015/{filename}")
        expected_size = int(file_node.findtext("p:file_size", namespaces=NS))
        expected_md5 = file_node.findtext("p:md5_checksum", namespaces=NS)
        actual_md5 = hashlib.md5(path.read_bytes()).hexdigest()
        if path.stat().st_size != expected_size or actual_md5 != expected_md5:
            raise ValueError(f"Publisher verification failed: {path}")
        entry.update(publisher_md5=expected_md5, publisher_verification="passed")
        files.append(entry)
        tables = []
        for table in label.findall("p:File_Area_Observational/p:Table_Binary", NS):
            offset = int(table.findtext("p:offset", namespaces=NS))
            count = int(table.findtext("p:records", namespaces=NS))
            length = int(table.findtext("p:Record_Binary/p:record_length", namespaces=NS))
            if offset < 0 or count < 0 or length <= 0 or offset + count * length > expected_size:
                raise ValueError("Table extends outside verified file")
            tables.append({"name": table.findtext("p:name", namespaces=NS),
                           "records": count, "offset": offset, "record_bytes": length})
        products.append({
            "lid": label.findtext("p:Identification_Area/p:logical_identifier", namespaces=NS),
            "start": label.findtext("p:Observation_Area/p:Time_Coordinates/p:start_date_time", namespaces=NS),
            "stop": label.findtext("p:Observation_Area/p:Time_Coordinates/p:stop_date_time", namespaces=NS),
            "tables": tables,
        })
    for relative in ("document-rs/dsn_trk_2_18_odf_sis.pdf",
                     "document-rs/mess_rs_edr_sis.pdf",
                     "calib/collection_mess-rs-raw_calib.csv",
                     "calib/collection_mess-rs-raw_calib.xml"):
        _, entry = fetch(relative)
        files.append(entry)
    out = ROOT / "data/index/messenger_tracking_pilot_manifest.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"files": files, "products": products,
                              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                              "interpretation": "Raw tracking pilot; no orbit fit or gravity inference."}, indent=2) + "\n")
    print(f"Verified {len(products)} ODF products; {len(files)} files, {sum(f['bytes'] for f in files)} bytes")
    print(out)
    for product in products:
        print(product["lid"], product["start"], product["stop"])
        print([(t["name"], t["records"]) for t in product["tables"]])


if __name__ == "__main__":
    main()
