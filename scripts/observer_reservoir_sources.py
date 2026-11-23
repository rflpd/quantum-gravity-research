"""Retain versioned sources for the observer/environment contract."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def main():
    out = ROOT / 'data/raw/observer-reservoir-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in [
        ('detector.html', 'https://arxiv.org/html/2006.12514v3'),
        ('gravity.pdf', 'https://arxiv.org/pdf/1305.5231v3'),
    ]:
        item = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                data = response.read(8 * 1024**2 + 1)
                item.update(status=response.status, final_url=response.url)
            if len(data) > 8 * 1024**2:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF-'):
                raise ValueError('Not a PDF')
            if name.endswith('.html') and b'Broken covariance' not in data:
                raise ValueError('Expected source title absent')
            (out / name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
