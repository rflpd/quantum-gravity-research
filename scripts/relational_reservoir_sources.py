"""Acquire version-pinned relational decoherence papers with receipts."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/raw/relational-reservoir-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, version in [('clocks', '2206.06397v1'), ('particle', '2409.12790v2')]:
        item = dict(name=name + '.pdf', url='https://arxiv.org/pdf/' + version,
                    utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(item['url'], timeout=35) as response:
                data = response.read(8 * 1024**2 + 1)
                item.update(status=response.status, final_url=response.url)
            if len(data) > 8 * 1024**2 or not data.startswith(b'%PDF-'):
                raise ValueError('Invalid or oversized PDF')
            (out / item['name']).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
