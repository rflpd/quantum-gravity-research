"""Pin Neurthino source and small tests without executing upstream code."""
import base64
import datetime
import hashlib
import json
from pathlib import Path
import urllib.request


def fetch(url, cap=500000):
    with urllib.request.urlopen(url, timeout=30) as response:
        payload = response.read(cap + 1)
    assert len(payload) <= cap
    return payload


def main():
    out = Path('data/raw/orca-propagation-sources-v1')
    out.mkdir(exist_ok=False)
    root = 'https://api.github.com/repos/KM3NeT/Neurthino.jl/git/'
    tree = fetch(root + 'trees/5b832cbff77fa510f1ba8ea05beafad77c7e5fa4?recursive=1')
    (out / 'tree.json').write_bytes(tree)
    d = json.loads(tree)
    assert not d.get('truncated')
    assert d['sha'] == '5b832cbff77fa510f1ba8ea05beafad77c7e5fa4'
    rows = []
    for entry in d['tree']:
        name = entry['path']
        if entry['type'] != 'blob' or not (name.startswith(('src/', 'test/')) or name in ['Project.toml', 'LICENSE', 'README.md']):
            continue
        if entry['size'] > 100000:
            continue
        assert not Path(name).is_absolute() and '..' not in Path(name).parts
        url = root + 'blobs/' + entry['sha']
        metadata = json.loads(fetch(url))
        assert metadata['encoding'] == 'base64'
        payload = base64.b64decode(metadata['content'])
        assert len(payload) == entry['size']
        assert hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest() == entry['sha']
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        rows.append(dict(path=name, url=url, bytes=len(payload), git_blob=entry['sha'],
                         sha256=hashlib.sha256(payload).hexdigest()))
    report = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), sources=rows,
                  tree_sha256=hashlib.sha256(tree).hexdigest(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  excluded='14.56MB reference HDF5 not acquired in this source-contract batch')
    (out / 'receipts.json').write_text(json.dumps(report, indent=2) + '\n')
    print('Verified', len(rows), 'source files;', sum(r['bytes'] for r in rows), 'bytes')


if __name__ == '__main__':
    main()
