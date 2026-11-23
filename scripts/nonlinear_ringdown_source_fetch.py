"""Retain pinned source text for review, without importing author code."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/nonlinear-ringdown-source-v1'
SOURCES = [
    ('plugin', 'yi-fan-wang/TestingGR_with_Gravwaves', '93f98891ab2eb3431dcff3727116eca8eb5dc1a2',
     ['setup.py', 'tgr/nrsurqnm.py', 'tests/test_nrsurqnm_parent_fit_draw.py']),
    ('pycbc', 'yi-fan-wang/pycbc', 'b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae',
     ['pycbc/inference/models/hierarchical.py', 'pycbc/inference/models/gated_gaussian_noise.py']),
]


def main():
    if OUT.exists():
        receipt = json.loads((OUT / 'receipt.json').read_text())
        assert receipt['status'] == 'COMPLETE'
        for row in receipt['files']:
            raw = (OUT / row['path']).read_bytes()
            assert len(raw) == row['bytes']
            assert hashlib.sha256(raw).hexdigest() == row['sha256']
            if row['git_blob_sha1']:
                assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == row['git_blob_sha1']
        print('Pinned source offline replay PASS')
        return
    assert shutil.disk_usage(ROOT).free-4*1024**2 > 100*1024**3
    OUT.mkdir()
    receipt = dict(status='STARTED', retrieved_utc=datetime.now(timezone.utc).isoformat(), files=[])
    total = 0

    def fetch(url, path, expected=None):
        nonlocal total
        with urlopen(url, timeout=30) as response:
            raw = response.read(2*1024**2+1)
        assert len(raw) <= 2*1024**2
        total += len(raw)
        assert total <= 4*1024**2
        if expected:
            assert len(raw) == expected['size']
            assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == expected['sha']
        dest = OUT / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        receipt['files'].append(dict(url=url, path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                                    git_blob_sha1=expected['sha'] if expected else None))
        receipt.update(retained_bytes=total, cumulative_retained_source_bytes=4036698322+total)
        (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        return raw

    for label, repo, commit, files in SOURCES:
        tree = json.loads(fetch(f'https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1', f'{label}/tree.json'))
        assert not tree['truncated']
        entries = {r['path']: r for r in tree['tree']}
        for path in files:
            fetch(f'https://raw.githubusercontent.com/{repo}/{commit}/{path}', f'{label}/{path}', entries[path])
    receipt['status'] = 'COMPLETE'
    (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print('Retained bytes:', total, 'cumulative:', receipt['cumulative_retained_source_bytes'])


if __name__ == '__main__':
    main()
