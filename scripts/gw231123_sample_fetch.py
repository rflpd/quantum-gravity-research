"""Bounded, resumable acquisition of two pinned author release files."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw231123-sample-v1'
META = ROOT / 'data/raw/gw231123-release-inventory-v1/record.json'
NAMES = ('offset-12.0_modes-220_210.nc', '231123_plots_datarelease.ipynb')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    record = json.loads(META.read_text())
    files = {f['key']: f for f in record['files']}
    assert sum(files[n]['size'] for n in NAMES) < 120_000_000
    RAW.mkdir(parents=True, exist_ok=True)
    receipt = []
    for name in NAMES:
        item = files[name]
        target = RAW / name
        if not target.exists():
            assert not args.verify, name
            partial = RAW / (name + '.part')
            subprocess.run(['curl', '--fail', '--location', '--retry', '2',
                            '--retry-delay', '10', '--connect-timeout', '30',
                            '--max-time', '240', '--max-filesize', str(item['size']),
                            '--continue-at', '-', '--output', str(partial),
                            item['links']['self']], check=True)
            data = partial.read_bytes()
            assert len(data) == item['size']
            assert 'md5:' + hashlib.md5(data).hexdigest() == item['checksum']
            partial.rename(target)
        data = target.read_bytes()
        assert len(data) == item['size']
        assert 'md5:' + hashlib.md5(data).hexdigest() == item['checksum']
        receipt.append(dict(name=name, url=item['links']['self'], bytes=len(data),
                            publisher_checksum=item['checksum'],
                            sha256=hashlib.sha256(data).hexdigest()))
    path = RAW / 'receipt.json'
    if args.verify:
        assert json.loads(path.read_text()) == receipt
    else:
        path.write_text(json.dumps(receipt, indent=2) + '\n')
    notebook = json.loads((RAW / NAMES[1]).read_text())
    cells = [dict(index=i, source=''.join(c['source']))
             for i, c in enumerate(notebook['cells']) if c['cell_type'] == 'code']
    target = RAW / 'notebook_code.json'
    if args.verify:
        assert json.loads(target.read_text()) == cells
    else:
        target.write_text(json.dumps(cells, indent=2) + '\n')
    print(json.dumps(dict(bytes=sum(r['bytes'] for r in receipt), code_cells=len(cells),
                          verified=args.verify)))


if __name__ == '__main__':
    main()
