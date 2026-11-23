"""Snapshot EPTA results metadata before choosing bounded numerical inputs."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/epta-release-gate-v1'
    out.mkdir(exist_ok=False)
    url = 'https://zenodo.org/api/records/8091567'
    row = dict(url=url, utc=datetime.now(timezone.utc).isoformat())
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(4 * 1024**2 + 1)
            row['status'] = response.status
        if len(data) > 4 * 1024**2:
            raise ValueError('Metadata cap exceeded')
        metadata = json.loads(data)
        (out / 'metadata.json').write_bytes(data)
        row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        print(metadata['metadata']['title'])
        print(metadata['metadata']['description'])
        print(json.dumps(metadata['files'], indent=2))
    except Exception as error:
        row['error'] = str(error)
    (out / 'receipt.json').write_text(json.dumps(row, indent=2) + '\n')
    print(json.dumps(row))


if __name__ == '__main__':
    main()
