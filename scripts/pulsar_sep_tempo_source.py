#!/usr/bin/env python3
"""Acquire and verify a complete pinned Tempo2 tree without extracting it."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
COMMIT = 'f9fd985de1bf923afe2f98fd9207a291abf4f5e2'
RAW = ROOT/'data/raw/pulsar-sep-tempo-source-v1'
OUT = ROOT/'data/derived/pulsar-sep-tempo-source-v1'
CAP = 256*1024**2


def main():
    if RAW.exists() or OUT.exists():
        raise FileExistsError('Preserve existing acquisition')
    if shutil.disk_usage(ROOT).free < 102*1024**3:
        raise RuntimeError('Disk reserve/build allowance')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    records = []
    try:
        for name, url in (
            ('tree.json', f'https://api.github.com/repos/ipta/tempo2/git/trees/{COMMIT}?recursive=1'),
            ('source.tar.gz', f'https://codeload.github.com/ipta/tempo2/tar.gz/{COMMIT}')):
            path = RAW/name
            sha, count, start = hashlib.sha256(), 0, time.monotonic()
            record = {'path': str(path.relative_to(ROOT)), 'url': url, 'status': 'STARTED',
                      'started_utc': datetime.now(timezone.utc).isoformat()}
            records.append(record)
            try:
                with urlopen(url, timeout=30) as response, path.open('xb') as stream:
                    while chunk := response.read(1024**2):
                        if sum(r.get('bytes', 0) for r in records[:-1])+count+len(chunk) > CAP or time.monotonic()-start > 600:
                            raise RuntimeError('Acquisition budget')
                        stream.write(chunk)
                        sha.update(chunk)
                        count += len(chunk)
                record['status'] = 'RECEIVED'
            finally:
                record.update(bytes=count, sha256=sha.hexdigest(), elapsed_seconds=time.monotonic()-start)
    finally:
        with (OUT/'acquisition.json').open('x') as stream:
            json.dump({'commit': COMMIT, 'records': records}, stream, indent=2)
            stream.write('\n')
    metadata = json.loads((RAW/'tree.json').read_text())
    if metadata.get('truncated'):
        raise ValueError('Truncated git tree')
    expected = {x['path']: x for x in metadata['tree'] if x['type'] == 'blob'}
    verified, total = {}, 0
    prefix = f'tempo2-{COMMIT}/'
    with tarfile.open(RAW/'source.tar.gz', 'r|gz') as archive:
        for member in archive:
            if member.isdir():
                continue
            if not member.name.startswith(prefix):
                raise ValueError('Unexpected source root')
            name = member.name[len(prefix):]
            if name not in expected or name in verified:
                raise ValueError('Unknown/duplicate source member')
            if member.issym():
                blob = member.linkname.encode()
            elif member.isfile():
                total += member.size
                if total > CAP or member.size > CAP:
                    raise RuntimeError('Expanded budget')
                blob = archive.extractfile(member).read()
            else:
                raise ValueError('Unsupported archive entry')
            git = hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()
            if git != expected[name]['sha'] or len(blob) != expected[name]['size']:
                raise ValueError('Git content mismatch: '+name)
            verified[name] = {'bytes': len(blob), 'git_blob_sha1': git,
                              'mode': expected[name]['mode'], 'symlink': member.issym()}
    if set(verified) != set(expected):
        raise ValueError('Missing source blobs')
    result = {'commit': COMMIT, 'all_blob_contents_verified': True, 'members': verified,
              'retained_source_bytes': sum(r['bytes'] for r in records), 'extracted_or_executed': False,
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (Path(__file__), ROOT/'docs/pulsar_sep_build_scope_20260924.md')}}
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print('Verified', len(verified), 'blobs;', result['retained_source_bytes'], 'retained bytes')


if __name__ == '__main__':
    main()
