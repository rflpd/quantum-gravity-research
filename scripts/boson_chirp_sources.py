"""Retain primary sources and a pinned wheel for inspection, not installation."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def main():
    out = ROOT / 'data/raw/boson-chirp-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []

    def fetch(name, url, expected=None):
        with urllib.request.urlopen(url, timeout=45) as response:
            data = response.read(20 * 1024**2 + 1)
            final_url = response.url
        if len(data) > 20 * 1024**2:
            raise ValueError('Source exceeds size cap')
        digest = hashlib.sha256(data).hexdigest()
        if expected is not None and digest != expected:
            raise ValueError('Publisher checksum mismatch')
        (out / name).write_bytes(data)
        receipts.append(dict(name=name, url=url, final_url=final_url,
                             bytes=len(data), sha256=digest,
                             utc=datetime.now(timezone.utc).isoformat()))
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        print(json.dumps(receipts[-1]), flush=True)
        return data

    fetch('directed.html', 'https://arxiv.org/html/2608.11620v1')
    fetch('self_gravity.html', 'https://arxiv.org/html/2410.21442v2')
    meta = json.loads(fetch('pypi.json', 'https://pypi.org/pypi/superrad/0.3.0/json'))
    wheels = [item for item in meta['urls'] if item['packagetype'] == 'bdist_wheel']
    if len(wheels) != 1:
        raise ValueError('Expected one portable wheel')
    wheel = wheels[0]
    fetch(wheel['filename'], wheel['url'], wheel['digests']['sha256'])


if __name__ == '__main__':
    main()
