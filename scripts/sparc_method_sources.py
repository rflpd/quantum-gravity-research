"""Retain versioned primary SPARC method text with checksums."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/sparc-method-sources-v1'
    out.mkdir(exist_ok=False)
    rows = []
    for name, url in [('rar.html', 'https://arxiv.org/html/1610.08981v2'),
                      ('master.html', 'https://arxiv.org/html/1606.09251v1')]:
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(8*1024**2+1)
                row['status'] = response.status
            if len(data) > 8*1024**2 or b'latexml' not in data.lower():
                raise ValueError('Invalid or oversized article HTML')
            (out / name).write_bytes(data)
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
