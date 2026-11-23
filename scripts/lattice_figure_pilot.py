"""Acquire three small published figure tables, preserving publisher checksums."""
import csv
import datetime
import hashlib
import io
import json
from pathlib import Path
import urllib.request


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/raw/gme-observable-audit-v1/lattice-record.json'
    metadata = json.loads(source.read_text())
    out = root/'data/raw/lattice-figure-pilot-v1'
    out.mkdir(exist_ok=False)
    rows = []
    for f in metadata['files']:
        if f['key'] not in ('Data Fig 3a.csv', 'Data Fig 3b.csv', 'Data Fig 3d.csv'):
            continue
        url = f['links']['self']
        row = dict(name=f['key'], url=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                payload = response.read(20_001)
                assert len(payload) <= 20_000 and len(payload) == f['size']
                assert 'md5:'+hashlib.md5(payload).hexdigest() == f['checksum']
                parsed = list(csv.reader(io.StringIO(payload.decode('utf-8-sig'))))
                row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest(),
                           publisher_checksum=f['checksum'], status=response.status,
                           row_count=len(parsed), preview=parsed[:4])
                (out/f['key']).write_bytes(payload)
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
    receipt = dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                   runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), files=rows)
    (out/'receipts.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt))


if __name__ == '__main__':
    main()
