"""Archive a bounded public source inventory; never execute downloaded code."""
import argparse
import hashlib
import json
import re
import time
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/pyring-implementation-inventory-v1'
API = 'https://git.ligo.org/api/v4/projects/10295'
REFS = {
    'EFT_QNMs': 'a4b1cc7c1a2d8fbec0e88730081eddfac8c05b81',
    'EFT_QNMs_updated_coefficients': 'cc22a2a7e03d5b6a88572b31c107e4cee537fa71',
}
PATTERN = re.compile(r'2506\.14695|Chung|Yunes|Gauss|dilaton|Chern|quadratic|EFT', re.I)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    receipt_path = OUT / 'receipt.json'
    receipts = json.loads(receipt_path.read_text()) if receipt_path.exists() else {}

    def fetch(name, url):
        path = OUT / name
        if path.exists():
            data = path.read_bytes()
            old = receipts[name]
            assert old['url'] == url
            assert old['sha256'] == hashlib.sha256(data).hexdigest()
            assert old['bytes'] == len(data)
        else:
            if args.verify:
                raise RuntimeError('Missing cached input: ' + name)
            time.sleep(2)
            for attempt in range(3):
                try:
                    with urlopen(url, timeout=40) as response:
                        data = response.read(4_000_001)
                    break
                except HTTPError as error:
                    if error.code != 429 or attempt == 2:
                        raise
                    time.sleep(max(60, int(error.headers.get('Retry-After', '60'))))
            if len(data) > 4_000_000:
                raise RuntimeError('Per-file download cap exceeded')
            receipts[name] = dict(url=url, bytes=len(data),
                                  sha256=hashlib.sha256(data).hexdigest())
            path.write_bytes(data)
            receipt_path.write_text(json.dumps(receipts, indent=2) + '\n')
        return data

    fetch('project.json', API)
    fetch('branches.json', API + '/repository/branches?per_page=100')
    reports = {}
    for branch, ref in REFS.items():
        tree = []
        for page in range(1, 21):
            url = f'{API}/repository/tree?ref={ref}&recursive=true&per_page=100&page={page}'
            rows = json.loads(fetch(f'{branch}-tree-{page}.json', url))
            tree.extend(rows)
            if len(rows) < 100:
                break
        else:
            raise RuntimeError('Tree pagination cap exceeded')
        selected = [r for r in tree if r['type'] == 'blob' and (
            r['path'] in ('pyRing/waveform.pyx', 'pyRing/likelihood.pyx',
                          'pyRing/initialise.py', 'pyRing/utils.py', 'README.rst')
            or (re.search(r'EFT|Gauss|dilaton|Chern|quadratic', r['path'], re.I)
                and ('coefficients' not in r['path'] or 'ReadMe' in r['path'])))]
        hits = []
        for row in selected:
            path = row['path']
            url = f'{API}/repository/files/{quote(path, safe="")}/raw?ref={ref}'
            data = fetch(branch + '__' + path.replace('/', '__'), url)
            # Git blob identity is independent of the local SHA256 receipt.
            blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
            assert blob == row['id'], path
            for number, line in enumerate(data.decode('utf-8', errors='replace').splitlines(), 1):
                if PATTERN.search(line):
                    hits.append(dict(path=path, line=number, text=line[:600]))
        reports[branch] = dict(commit=ref, tree_entries=len(tree),
                               inspected_paths=[r['path'] for r in selected], hits=hits)
    lfs = []
    for name, receipt in receipts.items():
        data = (OUT / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == receipt['sha256']
        assert len(data) == receipt['bytes']
        if data.startswith(b'version https://git-lfs.github.com/spec/v1\n'):
            lfs.append(name)
    report = dict(scope='Selected source files, not exhaustive repository or history audit',
                  lfs_pointers_not_numerical_payloads=sorted(lfs),
                  paper_implementation_link_established=False, branches=reports,
                  bytes=sum(r['bytes'] for r in receipts.values()))
    target = OUT / 'inventory.json'
    if args.verify:
        assert json.loads(target.read_text()) == report
    else:
        target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(bytes=report['bytes'], branches={
        k: dict(files=len(v['inspected_paths']), hits=len(v['hits']))
        for k, v in reports.items()}, verified=args.verify)))


if __name__ == '__main__':
    main()
