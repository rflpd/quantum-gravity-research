"""Pin small public configuration inputs; never run upstream code."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
COMMIT = '74aca485e28cd5a46de595bb55e211f2ebfc3d02'
REPO = 'yi-fan-wang/nonlinear-ringdown-GW250114'
OUT = ROOT / 'data/raw/nonlinear-ringdown-inventory-v1'
FILES = ['README.md', 'config/inference-all4.ini',
         'config/inference-removeq4.ini', 'config/inference-test-amplitude4.ini',
         'requirements.txt']


def main():
    if OUT.exists():
        receipt = json.loads((OUT / 'receipt.json').read_text())
        assert receipt.get('status') == 'METADATA_AND_CONFIG_ONLY', 'Incomplete acquisition; inspect receipt'
        assert receipt['commit'] == COMMIT
        assert {r['path'] for r in receipt['files']} == set(FILES) | {'tree.json'}
        for row in receipt['files']:
            data = (OUT / row['path']).read_bytes()
            assert len(data) == row['bytes']
            assert hashlib.sha256(data).hexdigest() == row['sha256']
            if row['git_blob_sha1']:
                assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == row['git_blob_sha1']
        print('Offline integrity replay PASS')
        return
    assert shutil.disk_usage(ROOT).free - 4*1024**2 > 100*1024**3
    OUT.mkdir()
    receipt = dict(commit=COMMIT, retrieved_utc=datetime.now(timezone.utc).isoformat(), files=[])
    total = 0

    def fetch(url, name, expected=None):
        nonlocal total
        with urlopen(url, timeout=30) as response:
            data = response.read(1024**2 + 1)
        assert len(data) <= 1024**2
        total += len(data)
        assert total <= 4*1024**2
        if expected:
            assert len(data) == expected['size']
            assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == expected['sha']
        dest = OUT / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        receipt['files'].append(dict(path=name, url=url, bytes=len(data),
                                    sha256=hashlib.sha256(data).hexdigest(),
                                    git_blob_sha1=expected['sha'] if expected else None))
        (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        return data

    tree = json.loads(fetch(f'https://api.github.com/repos/{REPO}/git/trees/{COMMIT}?recursive=1', 'tree.json'))
    assert not tree['truncated']
    entries = {r['path']: r for r in tree['tree']}
    for name in FILES:
        fetch(f'https://raw.githubusercontent.com/{REPO}/{COMMIT}/{name}', name, entries[name])
    receipt.update(retained_bytes=total, cumulative_retained_source_bytes=4036657091+total,
                   status='METADATA_AND_CONFIG_ONLY')
    (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({k: v for k, v in receipt.items() if k != 'files'}, indent=2))


if __name__ == '__main__':
    main()
