"""Acquire bounded metadata only; never import or execute downloaded code."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/gw-input-audit-v1'
INDEX = ROOT/'data/index/gw_input_audit_sources_v1.json'
CAP = 8*1024**2


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fetch(name, url, limit=1024**2, checksum=None, expected_size=None):
    if Path(name).name != name:
        raise ValueError('Invalid local filename')
    RAW.mkdir(parents=True, exist_ok=True)
    index = json.loads(INDEX.read_text()) if INDEX.exists() else {'sources': []}
    for row in index['sources']:
        if row['file'] == name:
            data = (RAW/name).read_bytes()
            if row['url'] != url or sha(data) != row['sha256']:
                raise ValueError('Cache identity mismatch')
            return data
    if (RAW/name).exists():
        raise RuntimeError('Unreceipted file: inspect before resuming')
    used = sum(row['bytes'] for row in index['sources'])
    limit = min(limit, CAP-used)
    if limit <= 0 or shutil.disk_usage(ROOT).free < 100*1024**3+limit:
        raise RuntimeError('Budget/disk floor')
    request = urllib.request.Request(url, headers={'User-Agent': 'local-research-audit/1'})
    with urllib.request.urlopen(request, timeout=45) as response:
        data = response.read(limit+1)
        resolved = response.url
    if len(data) > limit:
        raise RuntimeError('Source too large; no automatic retry')
    if expected_size is not None and len(data) != expected_size:
        raise ValueError('Publisher size mismatch')
    if checksum:
        algo, value = checksum.split(':', 1)
        if hashlib.new(algo, data).hexdigest() != value:
            raise ValueError('Publisher checksum mismatch')
    (RAW/name).write_bytes(data)
    index['sources'].append(dict(file=name, url=url, resolved_url=resolved,
        bytes=len(data), sha256=sha(data), publisher_checksum=checksum,
        retrieved_utc=datetime.now(timezone.utc).isoformat()))
    index['new_source_bytes'] = used+len(data)
    index['cumulative_source_bytes'] = 2317505607+index['new_source_bytes']
    temp = INDEX.with_suffix('.tmp')
    temp.write_text(json.dumps(index, indent=2)+'\n')
    temp.replace(INDEX)
    print(name, len(data), flush=True)
    return data


def release_files():
    record = json.loads((ROOT/'data/raw/target-selection-v1/cosmology_release.json').read_text())
    selected = ['README.md', 'result_path.py', 'H0_summarydata.json',
                'GWTC5_235_CBC_NO_GW170817_IFAR4-Stable_Release-6.json',
                'GWTC5_236_IFAR4-Stable_Release-6.json', 'md5sums.txt']
    rows = {row['key']: row for row in record['files']}
    for name in selected:
        if name not in rows:
            print('ABSENT_FROM_CACHED_METADATA', name, flush=True)
            continue
        row = rows[name]
        fetch(name, row['links']['self'], checksum=row['checksum'], expected_size=row['size'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--release', action='store_true')
    parser.add_argument('--name')
    parser.add_argument('--url')
    args = parser.parse_args()
    if args.release:
        release_files()
    elif args.name and args.url:
        fetch(args.name, args.url)
    else:
        parser.error('Use --release or --name and --url')
