"""Fetch bounded, listed metadata only; distinguish legacy and reprocessed data."""
from datetime import datetime, timezone
import gzip
import hashlib
import io
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ('legacy_index.html', 'https://sideshow.jpl.nasa.gov/pub/JPL_IGS_Products/IGS14/2300/'),
    ('week2300_IGS14.sum.gz', 'https://sideshow.jpl.nasa.gov/pub/JPL_IGS_Products/IGS14/2300/jpl23007.sum.gz'),
    ('2024-02-04_native.meta.gz', 'https://sideshow.jpl.nasa.gov/pub/JPL_GNSS_Products/Final/2024/2024-02-04.meta.gz'),
]


def main():
    out = ROOT / 'data/raw/gps-metadata-gate-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in SOURCES:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(1024**2 + 1)
            status, final = response.status, response.url
        if status != 200 or len(data) > 1024**2:
            raise ValueError('Status/size gate')
        item = {'url': url, 'final_url': final, 'status': status,
                'utc': datetime.now(timezone.utc).isoformat(), 'name': name,
                'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
        (out / name).write_bytes(data)
        if name.endswith('.gz'):
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
                expanded = stream.read(4 * 1024**2 + 1)
            if len(expanded) > 4 * 1024**2:
                raise ValueError('Decompression cap')
            expanded.decode('ascii')
            (out / name.removesuffix('.gz')).write_bytes(expanded)
            item.update(expanded_bytes=len(expanded),
                        expanded_sha256=hashlib.sha256(expanded).hexdigest())
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
