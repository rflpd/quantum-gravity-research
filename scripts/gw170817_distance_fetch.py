"""Acquire the frozen, non-distance-conditioned GW170817 capsule."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
COMMIT = 'fcb2a3d2100f784c8e1b0fba2bb2c102b012c048'
SOURCES = [
    ('README.md', 5867, '9637f2622d3297d5b06c23522b15e0cacd56bb0c'),
    ('gw_and_skyloc_posteriors.hdf', 33152024,
     '22b0f7e2ed3e9c18105daf4283b89924b9bd2b3d'),
]


def main():
    total = sum(s[1] for s in SOURCES)
    assert total < 40 * 1024**2
    assert 3709357139 + total < 10 * 1024**3
    assert shutil.disk_usage(ROOT).free - total > 100 * 1024**3
    out = ROOT / 'data/raw/gw170817-distance-v1'
    out.mkdir(parents=True, exist_ok=False)
    records = []
    for name, size, expected in SOURCES:
        url = ('https://raw.githubusercontent.com/sugwg/'
               f'gw170817-inclination-angle/{COMMIT}/{name}')
        record = dict(name=name, url=url, commit=COMMIT, expected_bytes=size,
                      expected_git_blob=expected, status='STARTED',
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        sha = hashlib.sha256()
        blob = hashlib.sha1(f'blob {size}\0'.encode())
        count = 0
        start = time.monotonic()
        partial = out / (name + '.partial')
        try:
            with urlopen(url, timeout=60) as response, partial.open('xb') as f:
                for chunk in iter(lambda: response.read(1024**2), b''):
                    if count + len(chunk) > size or time.monotonic()-start > 600:
                        raise RuntimeError('Acquisition limit exceeded')
                    f.write(chunk)
                    count += len(chunk)
                    sha.update(chunk)
                    blob.update(chunk)
            assert count == size and blob.hexdigest() == expected
            partial.rename(out / name)
            record['status'] = 'VERIFIED'
        finally:
            record.update(bytes=count, sha256=sha.hexdigest(), git_blob=blob.hexdigest())
            records.append(record)
            receipt = dict(files=records,
                           complete=len(records)==2 and all(r['status']=='VERIFIED' for r in records),
                           cumulative_retained_source_bytes=3709357139+sum(r['bytes'] for r in records))
            (out / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
            print(name, record['status'], count, flush=True)


if __name__ == '__main__':
    main()
