"""Acquire only pinned sampler plumbing, never execute upstream source."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/nonlinear-sampler-source-v1'
COMMIT = 'b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae'
FILES = ['bin/inference/pycbc_inference', 'pycbc/inference/sampler/dynesty.py',
         'pycbc/inference/sampler/base_cube.py',
         'pycbc/inference/models/base.py', 'pycbc/inference/models/gaussian_noise.py',
         'pycbc/waveform/generator.py']


def main():
    tree = json.loads((ROOT / 'data/raw/nonlinear-ringdown-source-v1/pycbc/tree.json').read_text())
    assert tree['sha'] == COMMIT and not tree['truncated']
    entries = {r['path']: r for r in tree['tree']}
    assert sum(entries[p]['size'] for p in FILES) < 4*1024**2
    replay = OUT.exists()
    if replay:
        receipt = json.loads((OUT / 'receipt.json').read_text())
        assert receipt['status'] == 'COMPLETE' and receipt['commit'] == COMMIT
    else:
        OUT.mkdir()
        receipt = dict(commit=COMMIT, status='STARTED', files=[],
                       retrieved_utc=datetime.now(timezone.utc).isoformat())
    for path in FILES:
        dest = OUT / path
        url = f'https://raw.githubusercontent.com/yi-fan-wang/pycbc/{COMMIT}/{path}'
        cached = replay and any(r['path'] == path for r in receipt['files'])
        if cached:
            raw = dest.read_bytes()
        else:
            with urlopen(url, timeout=30) as response:
                raw = response.read(entries[path]['size']+1)
        assert len(raw) == entries[path]['size']
        assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == entries[path]['sha']
        record = dict(path=path, url=url, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        if cached:
            assert record in receipt['files']
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
            receipt['files'].append(record)
            (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    if not replay or len(receipt['files']) == len(FILES):
        total = sum(r['bytes'] for r in receipt['files'])
        receipt.update(status='COMPLETE', retained_bytes=total,
                       cumulative_retained_source_bytes=4037147469+total)
        (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print('PASS', receipt['retained_bytes'], receipt['cumulative_retained_source_bytes'])


if __name__ == '__main__':
    main()
