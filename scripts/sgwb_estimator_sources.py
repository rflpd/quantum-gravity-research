"""Retain estimator documentation for a bounded source audit, without execution."""
from datetime import datetime, timezone
from html.parser import HTMLParser
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ('o4a_v1.html', 'https://arxiv.org/html/2508.20721v1'),
    ('updated_v1.html', 'https://arxiv.org/html/2608.23477v1'),
    ('baseline.html', 'https://pygwb.docs.ligo.org/pygwb/_modules/pygwb/baseline.html'),
    ('postprocessing.html', 'https://pygwb.docs.ligo.org/pygwb/_modules/pygwb/postprocessing.html'),
]


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def main():
    out = ROOT / 'data/raw/sgwb-estimator-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in SOURCES:
        item = {'url': url, 'name': name, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(4*1024**2+1)
                item['status'] = response.status
            if len(data) > 4*1024**2:
                raise ValueError('Size cap exceeded')
            (out / name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            text = Text()
            text.feed(data.decode('utf-8'))
            (out / (name + '.txt')).write_text(''.join(text.parts))
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
