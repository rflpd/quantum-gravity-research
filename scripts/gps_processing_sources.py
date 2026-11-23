"""Bounded acquisition of primary processing documentation with receipts."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ('gipsyx_paper.html', 'https://arxiv.org/html/2004.13124v1', 4 * 1024**2),
    ('apps_underhood.html', 'https://apps.jpl.nasa.gov/underhood', 1024**2),
    ('meta_format.html', 'https://sideshow.jpl.nasa.gov/pub/JPL_GNSS_Products/README/metaFileFormat.html', 1024**2),
    ('igs_2024.pdf', 'https://files.igs.org/pub/resource/technical_reports/2024_techreport.pdf', 32 * 1024**2),
]


def main():
    out = ROOT / 'data/raw/gps-processing-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url, cap in SOURCES:
        item = {'url': url, 'name': name, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(cap + 1)
                item.update(status=response.status, final_url=response.url)
            if len(data) > cap:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF'):
                raise ValueError('Not a PDF')
            (out / name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
