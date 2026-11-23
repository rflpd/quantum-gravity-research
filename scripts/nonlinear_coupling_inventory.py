"""Acquire pinned coupling tables and inspect pickle opcodes without loading."""
import hashlib
import io
import json
import pickletools
from pathlib import Path
from urllib.request import urlopen

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
COMMIT = '93f98891ab2eb3431dcff3727116eca8eb5dc1a2'
OUT = ROOT / 'data/raw/nonlinear-coupling-v1'


def main():
    tree = json.loads((ROOT / 'data/raw/nonlinear-ringdown-source-v1/plugin/tree.json').read_text())
    selected = [r for r in tree['tree'] if r['path'].startswith('tgr/data/spin_') and r['path'].endswith('.npy')]
    assert len(selected) == 15 and sum(r['size'] for r in selected) < 32*1024
    OUT.mkdir(exist_ok=True)
    rows = []
    for row in selected:
        name = Path(row['path']).name
        path = OUT / name
        url = f'https://raw.githubusercontent.com/yi-fan-wang/TestingGR_with_Gravwaves/{COMMIT}/{row["path"]}'
        if path.exists():
            raw = path.read_bytes()
        else:
            with urlopen(url, timeout=30) as response:
                raw = response.read(row['size']+1)
            assert len(raw) == row['size']
            assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == row['sha']
            path.write_bytes(raw)
        assert len(raw) == row['size']
        assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == row['sha']
        stream = io.BytesIO(raw)
        version = np.lib.format.read_magic(stream)
        assert version == (1, 0)
        shape, fortran, dtype = np.lib.format.read_array_header_1_0(stream)
        assert dtype.hasobject
        ops = list(pickletools.genops(stream.read()))
        globals_ = [arg for op, arg, pos in ops if op.name == 'GLOBAL']
        stack_globals = sum(op.name == 'STACK_GLOBAL' for op, arg, pos in ops)
        rows.append(dict(path=name, url=url, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                         git_blob_sha1=row['sha'], object_array=True, shape=list(shape),
                         explicit_globals=globals_, stack_global_count=stack_globals,
                         deserialized=False))
    report = dict(commit=COMMIT, files=rows, retained_bytes=sum(r['bytes'] for r in rows),
                  scope='Opcode inventory only; not a pickle safety certificate or numerical validation')
    report['cumulative_retained_source_bytes'] = 4185785468+report['retained_bytes']
    target = OUT / 'receipt.json'
    encoded = json.dumps(report, indent=2)+'\n'
    if target.exists():
        assert target.read_text() == encoded
        print('Exact coupling inventory replay PASS')
    else:
        target.write_text(encoded)
    print('Tables', len(rows), 'bytes', report['retained_bytes'], 'cumulative', report['cumulative_retained_source_bytes'])


if __name__ == '__main__':
    main()
