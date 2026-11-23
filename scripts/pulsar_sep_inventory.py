#!/usr/bin/env python3
"""Acquire and inventory a small published timing dataset; never run author code."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import shutil
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/pulsar-sep-v1'
RESULT = ROOT / 'data/derived/pulsar-sep-v1/inventory.json'
URL = 'https://zenodo.org/api/records/13899771'
CAP = 2*1024**2


def digest(blob, algorithm='sha256'):
    return hashlib.new(algorithm, blob).hexdigest()


def members(blob):
    result = []
    total = 0
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:bz2') as archive:
        for member in archive:
            path = PurePosixPath(member.name)
            if path.is_absolute() or '..' in path.parts or not (member.isfile() or member.isdir()):
                raise ValueError('Unsafe archive member')
            total += member.size
            if total > 20*1024**2 or len(result) >= 1000:
                raise ValueError('Archive inventory budget exceeded')
            entry = {'name': member.name, 'bytes': member.size,
                     'kind': 'file' if member.isfile() else 'directory'}
            if member.isfile():
                content = archive.extractfile(member).read()
                entry['sha256'] = digest(content)
                entry['lines'] = len(content.splitlines())
            result.append(entry)
    return result


def main():
    if RESULT.exists() or OUT.exists():
        raise FileExistsError('Preserve existing acquisition; inspect/replay offline')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('100GiB reserve required')
    OUT.mkdir(parents=True)
    acquired = []

    def fetch(url, name, checksum=None):
        remaining = CAP-sum(x['bytes'] for x in acquired)
        with urlopen(url, timeout=30) as response:
            blob = response.read(remaining+1)
            final_url = response.url
        if len(blob) > remaining:
            raise RuntimeError('Acquisition byte cap exceeded')
        if checksum:
            algorithm, expected = checksum.split(':', 1)
            if digest(blob, algorithm) != expected:
                raise ValueError('Publisher checksum mismatch')
        path = OUT/name
        with path.open('xb') as stream:
            stream.write(blob)
        acquired.append({'path': str(path.relative_to(ROOT)), 'url': url,
                         'final_url': final_url, 'bytes': len(blob),
                         'sha256': digest(blob), 'publisher_checksum': checksum,
                         'retrieved_utc': datetime.now(timezone.utc).isoformat()})
        return blob

    metadata = json.loads(fetch(URL, 'record.json'))
    records = {item['key']: item for item in metadata['files']}
    for name in ('Readme.md', 'Data.tar.bz2'):
        record = records[name]
        if record['size'] > CAP-sum(x['bytes'] for x in acquired):
            raise RuntimeError('Declared source exceeds budget')
        fetch(record['links']['self'], name, record['checksum'])
    inventory = members((OUT/'Data.tar.bz2').read_bytes())
    result = {'record_id': metadata['id'], 'doi': metadata['doi'],
              'acquired': acquired, 'retained_source_bytes': sum(x['bytes'] for x in acquired),
              'members': inventory, 'source_sha256': digest(Path(__file__).read_bytes()),
              'scope_sha256': digest((ROOT/'docs/pulsar_sep_selection_scope_20260924.md').read_bytes()),
              'model_reproduced': False, 'discovery': False}
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    with RESULT.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
