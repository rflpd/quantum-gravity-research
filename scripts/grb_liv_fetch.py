"""Acquire only pinned lag measurements and small author source files."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen


def main():
    root = Path('data/raw')
    commit = json.loads((root/'grb-liv-inventory-v1/commit.json').read_text())['sha']
    tree = json.loads((root/'grb-liv-tree-v1/tree.json').read_text())
    assert not tree['truncated']
    selected = [f for f in tree['tree'] if f['type'] == 'blob' and
                (f['path'].startswith('Data/lag_data/') or
                 f['path'] in ('README.md', 'LICENSE', 'Demos/single_burst_inference.py',
                               'Demos/hierarchical_inference.py'))]
    assert len(selected) >= 36 and sum(f['size'] for f in selected) < 200_000
    out = root/'grb-liv-inputs-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for f in selected:
        relative = Path(f['path'])
        assert not relative.is_absolute() and '..' not in relative.parts
        url = f'https://raw.githubusercontent.com/Shen-Shi/GRB_LIV_Hierarchical/{commit}/{relative.as_posix()}'
        row = dict(path=f['path'], url=url, expected_git_blob=f['sha'])
        try:
            with urlopen(url, timeout=30) as response:
                payload = response.read(f['size'] + 1)
            assert len(payload) == f['size']
            blob = hashlib.sha1(f'blob {len(payload)}\0'.encode() + payload).hexdigest()
            assert blob == f['sha']
            path = out/relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
            row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(commit=commit, files=receipts), indent=2)+'\n')
    print(json.dumps(dict(commit=commit, selected=len(selected),
                         acquired=sum('sha256' in r for r in receipts),
                         bytes=sum(r.get('bytes', 0) for r in receipts)), indent=2))


if __name__ == '__main__':
    main()
