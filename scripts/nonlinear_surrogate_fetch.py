"""Fetch two bounded, checksummed LAL surrogate data assets."""
import hashlib
import json
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/nonlinear-surrogate-v1'
FILES = [('NRSur7dq4_v1.0.h5', 17489768, 'ec4a0a9c6af39ad14dc91d42957144e9'),
         ('NRSur7dq4Remnant_v1.0.h5', 130964640, '150c9b577bf7c3bdbe94eeeea3646ef7')]


def main():
    assert shutil.disk_usage(ROOT).free-160*1024**2 > 100*1024**3
    OUT.mkdir(exist_ok=True)
    receipt_path = OUT / 'receipt.json'
    receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else dict(
        source='https://zenodo.org/records/14999310', license='CC-BY-4.0',
        retrieved_utc=datetime.now(timezone.utc).isoformat(), files=[])
    for name, size, md5 in FILES:
        dest = OUT / name
        url = f'https://zenodo.org/api/records/14999310/files/{name}/content'
        if not dest.exists():
            start = time.monotonic()
            partial = OUT / (name+'.partial')
            count = 0
            with urlopen(url, timeout=30) as response, partial.open('xb') as f:
                for chunk in iter(lambda: response.read(1024**2), b''):
                    count += len(chunk)
                    assert count <= size and time.monotonic()-start < 600
                    f.write(chunk)
            assert count == size
            with partial.open('rb') as f:
                assert hashlib.file_digest(f, 'md5').hexdigest() == md5
            partial.rename(dest)
        assert dest.stat().st_size == size
        with dest.open('rb') as f:
            assert hashlib.file_digest(f, 'md5').hexdigest() == md5
        with dest.open('rb') as f:
            sha = hashlib.file_digest(f, 'sha256').hexdigest()
        row = dict(path=name, bytes=size, md5=md5, sha256=sha, url=url)
        previous = [r for r in receipt['files'] if r['path'] == name]
        if previous:
            assert previous == [row]
        else:
            receipt['files'].append(row)
        receipt['retained_bytes'] = sum(r['bytes'] for r in receipt['files'])
        receipt['cumulative_retained_source_bytes'] = 4037331060+receipt['retained_bytes']
        receipt['status'] = 'COMPLETE' if len(receipt['files']) == 2 else 'PARTIAL'
        receipt_path.write_text(json.dumps(receipt, indent=2)+'\n')
        print('Verified', name, size, flush=True)
    print(receipt['cumulative_retained_source_bytes'], flush=True)


if __name__ == '__main__':
    main()
