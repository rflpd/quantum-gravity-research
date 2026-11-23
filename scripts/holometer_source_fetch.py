"""Acquire bounded primary sources; do not fit or reinterpret spectra."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

OUT = Path('data/raw/holometer-source-v1')
SOURCES = {
    'index.html': 'https://holometer.fnal.gov/',
    'holo_data_PRL2016.csv': 'https://holometer.fnal.gov/data/holo_data_PRL2016.csv',
    'measurement_1512.01216v2.pdf': 'https://arxiv.org/pdf/1512.01216v2',
    'correlation_article.html': 'https://www.nature.com/articles/s41467-025-67313-3',
}


def main(out=OUT, sources=SOURCES):
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in sources.items():
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urlopen(url, timeout=45) as response:
                payload = response.read(8_000_001)
                row.update(final_url=response.url, content_type=response.headers.get('Content-Type'))
            if len(payload) > 8_000_000:
                raise ValueError('Source exceeds 8 MB cap')
            if name.endswith('.pdf') and not payload.startswith(b'%PDF'):
                raise ValueError('Not a PDF')
            (out / name).write_bytes(payload)
            row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
