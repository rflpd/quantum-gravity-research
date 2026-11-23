"""Retain the EPTA methods paper and remote archive's small file list."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile
from scripts.epta_remote_inventory import RangeReader


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/raw/epta-methods-source-v1'
    out.mkdir(exist_ok=False)
    rows = []
    url = 'https://arxiv.org/pdf/2306.16214v1'
    row = dict(url=url, name='paper.pdf', utc=datetime.now(timezone.utc).isoformat())
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(12*1024**2 + 1)
            row['status'] = response.status
        if len(data) > 12*1024**2 or not data.startswith(b'%PDF-'):
            raise ValueError('Invalid PDF or size cap exceeded')
        (out / row['name']).write_bytes(data)
        row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    except Exception as error:
        row['error'] = str(error)
    rows.append(row)
    (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
    metadata = json.loads((root / 'data/raw/epta-release-gate-v1/metadata.json').read_text())
    entry, = metadata['files']
    reader = RangeReader(entry['links']['self'], entry['size'])
    row = dict(url=reader.url, name='file_list.txt', utc=datetime.now(timezone.utc).isoformat())
    try:
        with zipfile.ZipFile(reader) as archive:
            info = archive.getinfo('file_list.txt')
            if info.file_size > 65536:
                raise ValueError('Unexpected file list size')
            data = archive.read(info)
        (out / row['name']).write_bytes(data)
        row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), zip_crc_verified=True)
        print(data.decode())
    except Exception as error:
        row['error'] = str(error)
    row['requests'] = reader.requests
    rows.append(row)
    (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
