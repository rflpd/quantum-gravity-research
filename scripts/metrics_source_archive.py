"""Inventory public arXiv source without extracting or executing its members."""
import argparse
import hashlib
import json
from pathlib import Path
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/metrics-source-archive-v1'
URL = 'https://arxiv.org/src/2510.05208v2'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    path = RAW / '2510.05208v2.tar'
    receipt_path = RAW / 'receipt.json'
    if not path.exists():
        assert not args.verify
        with urlopen(URL, timeout=60) as response:
            data = response.read(30_000_001)
            assert len(data) <= 30_000_000
            receipt = dict(url=URL, resolved_url=response.url, bytes=len(data),
                           sha256=hashlib.sha256(data).hexdigest(),
                           content_type=response.headers.get('Content-Type'))
        path.write_bytes(data)
        receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
    receipt = json.loads(receipt_path.read_text())
    data = path.read_bytes()
    assert len(data) == receipt['bytes']
    assert hashlib.sha256(data).hexdigest() == receipt['sha256']
    with tarfile.open(path, 'r:*') as archive:
        members = [dict(name=m.name, bytes=m.size, regular_file=m.isfile())
                   for m in archive.getmembers()]
    report = dict(receipt=receipt, members=members,
                  candidate_code=[m for m in members if m['name'].lower().endswith(
                      ('.nb', '.wl', '.m', '.py', '.c', '.cpp')) or 'anc/' in m['name']])
    target = RAW / 'inventory.json'
    if args.verify:
        assert json.loads(target.read_text()) == report
    else:
        target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(bytes=len(data), members=len(members),
                          candidate_code=report['candidate_code'], verified=args.verify)))


if __name__ == '__main__':
    main()
