"""Fetch only author analysis scripts; inspect, never execute them."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw231123-release-inventory-v1'
URL = 'https://zenodo.org/api/records/17518871'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    receipt_path = RAW / 'receipt.json'
    receipts = json.loads(receipt_path.read_text()) if receipt_path.exists() else {}

    def fetch(name, url, size=None, checksum=None):
        path = RAW / name
        if path.exists():
            data = path.read_bytes()
            assert receipts[name]['url'] == url
            assert receipts[name]['sha256'] == hashlib.sha256(data).hexdigest()
            assert receipts[name]['bytes'] == len(data)
        else:
            assert not args.verify, name
            with urlopen(url, timeout=40) as response:
                data = response.read(1_000_001)
            assert len(data) <= 1_000_000
            if size is not None:
                assert len(data) == size
                assert checksum == 'md5:' + hashlib.md5(data).hexdigest()
            receipts[name] = dict(url=url, bytes=len(data),
                                  sha256=hashlib.sha256(data).hexdigest())
            path.write_bytes(data)
            receipt_path.write_text(json.dumps(receipts, indent=2) + '\n')
        if size is not None:
            assert len(data) == size
            assert checksum == 'md5:' + hashlib.md5(data).hexdigest()
        return data

    record = json.loads(fetch('record.json', URL))
    assert record['id'] == 17518871
    selected = []
    contracts = {}
    for item in record['files']:
        if item['key'].endswith('.py'):
            source = fetch(item['key'], item['links']['self'], item['size'], item['checksum'])
            tree = ast.parse(source)
            calls = []
            for node in ast.walk(tree):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                    if isinstance(node.func.value, ast.Name) and node.func.value.id == 'fit':
                        calls.append(dict(method=node.func.attr,
                                          keywords={k.arg: ast.unparse(k.value) for k in node.keywords}))
            contracts[item['key']] = calls
            selected.append(item['key'])
    inventory = dict(record=17518871, downloaded_scripts=sorted(selected),
                     static_fit_calls=contracts,
                     deferred=[dict(name=f['key'], bytes=f['size'], checksum=f['checksum'],
                                    url=f['links']['self']) for f in record['files']
                               if f['key'] not in selected],
                     total_downloaded_bytes=sum(r['bytes'] for r in receipts.values()))
    target = RAW / 'inventory.json'
    if args.verify:
        assert json.loads(target.read_text()) == inventory
    else:
        target.write_text(json.dumps(inventory, indent=2) + '\n')
    print(json.dumps(inventory, indent=2))


if __name__ == '__main__':
    main()
