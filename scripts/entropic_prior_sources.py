"""Retain the bounded composition-prior-art reading set."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ('reservoir.html', 'https://arxiv.org/html/1611.02736v2'),
    ('composition.html', 'https://arxiv.org/html/1205.3447v2'),
    ('dirac.pdf', 'https://arxiv.org/pdf/2307.00170'),
]


def main():
    out = ROOT/'data/raw/entropic-prior-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in SOURCES:
        item = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                data = response.read(12*1024**2+1)
                item.update(status=response.status, final_url=response.url)
            if len(data) > 12*1024**2:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF-'):
                raise ValueError('Not a PDF')
            (out/name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out/'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
