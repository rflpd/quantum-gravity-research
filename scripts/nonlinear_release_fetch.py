"""Acquire one frozen early-time amplitude-test HDF for metadata inspection."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/nonlinear-release-v1'
COMMIT = '74aca485e28cd5a46de595bb55e211f2ebfc3d02'
NAME = 'posterior/H1L1-INFERENCE_TGR4.hdf'


def main():
    tree = json.loads((ROOT / 'data/raw/nonlinear-ringdown-inventory-v1/tree.json').read_text())
    row, = [r for r in tree['tree'] if r['path'] == NAME]
    assert row['size'] == 90664168 and row['size'] < 100*1024**2
    assert shutil.disk_usage(ROOT).free-row['size'] > 100*1024**3
    OUT.mkdir(exist_ok=True)
    path = OUT / Path(NAME).name
    url = f'https://raw.githubusercontent.com/yi-fan-wang/nonlinear-ringdown-GW250114/{COMMIT}/{NAME}'
    if not path.exists():
        partial = path.with_suffix('.hdf.partial')
        n = 0
        start = time.monotonic()
        with urlopen(url, timeout=30) as response, partial.open('xb') as f:
            for chunk in iter(lambda: response.read(1024**2), b''):
                n += len(chunk)
                assert n <= row['size'] and time.monotonic()-start < 600
                f.write(chunk)
        assert n == row['size']
        path_to_verify = partial
    else:
        path_to_verify = path
    assert path_to_verify.stat().st_size == row['size']
    sha1 = hashlib.sha1(b'blob '+str(row['size']).encode()+b'\0')
    sha256 = hashlib.sha256()
    with path_to_verify.open('rb') as f:
        for chunk in iter(lambda: f.read(1024**2), b''):
            sha1.update(chunk)
            sha256.update(chunk)
    assert sha1.hexdigest() == row['sha']
    if path_to_verify != path:
        path_to_verify.rename(path)
    receipt = dict(commit=COMMIT, url=url, bytes=row['size'], git_blob_sha1=row['sha'],
                   sha256=sha256.hexdigest(), cumulative_retained_source_bytes=4200170213+row['size'])
    dest = OUT / 'receipt.json'
    if dest.exists():
        previous = json.loads(dest.read_text())
        assert all(previous[k] == v for k, v in receipt.items())
        print('Offline release integrity replay PASS')
    else:
        receipt['retrieved_utc'] = datetime.now(timezone.utc).isoformat()
        dest.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
