#!/usr/bin/env python3
"""Bounded acquisition and static archive inventory; no author execution."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import tarfile
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/pulsar-sep-analysis-v1'
OUT = ROOT/'data/derived/pulsar-sep-analysis-v1'
META = ROOT/'data/raw/pulsar-sep-v1/record.json'


def selected(name, size):
    p = PurePosixPath(name)
    return size <= 65536 and (p.suffix.lower() in ('.md', '.par', '.sh') or
                              'parfile' in p.name.lower() or p.name.lower().startswith('readme'))


def main():
    if RAW.exists() or OUT.exists():
        raise FileExistsError('Preserve existing files; inspect receipt before recovery')
    source = next(f for f in json.loads(META.read_text())['files'] if f['key'] == 'Analysis.tar.bz2')
    if source['size'] > 256*1024**2 or shutil.disk_usage(ROOT).free-source['size'] < 100*1024**3:
        raise RuntimeError('Resource gate failed')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    sha, md5 = hashlib.sha256(), hashlib.md5()
    count, start = 0, time.monotonic()
    partial = RAW/'Analysis.tar.bz2.partial'
    receipt = {'source': source, 'started_utc': datetime.now(timezone.utc).isoformat(),
               'status': 'STARTED', 'author_code_executed': False}
    try:
        with urlopen(source['links']['self'], timeout=30) as response, partial.open('xb') as stream:
            receipt['final_url'] = response.url
            while chunk := response.read(1024**2):
                if count+len(chunk) > source['size'] or time.monotonic()-start > 600:
                    raise RuntimeError('Download budget exceeded')
                stream.write(chunk)
                sha.update(chunk)
                md5.update(chunk)
                count += len(chunk)
            stream.flush()
            os.fsync(stream.fileno())
        if count != source['size'] or 'md5:'+md5.hexdigest() != source['checksum']:
            raise ValueError('Publisher size/checksum mismatch')
        os.link(partial, RAW/'Analysis.tar.bz2')
        partial.unlink()
        receipt['status'] = 'VERIFIED'
    except Exception as exc:
        receipt['status'] = 'FAILED'
        receipt['error'] = repr(exc)
        raise
    finally:
        receipt.update(bytes=count, sha256=sha.hexdigest(), md5=md5.hexdigest(),
                       elapsed_seconds=time.monotonic()-start)
        receipt['hashes'] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                             for p in (META, Path(__file__), ROOT/'docs/pulsar_sep_analysis_scope_20260924.md')}
        with (OUT/'acquisition.json').open('x') as stream:
            json.dump(receipt, stream, indent=2)
            stream.write('\n')
    print('Download verified:', count, 'bytes', flush=True)
    entries, total, kept = [], 0, 0
    (OUT/'text').mkdir()
    with tarfile.open(RAW/'Analysis.tar.bz2', 'r|bz2') as archive:
        for member in archive:
            total += member.size
            if total > 8*1024**3 or len(entries) >= 100000:
                raise RuntimeError('Expanded inventory budget exceeded')
            item = {'name': member.name, 'bytes': member.size,
                    'kind': 'file' if member.isfile() else 'directory' if member.isdir() else 'other'}
            if member.issym() or member.islnk():
                item['link_target_not_followed'] = member.linkname
            if member.isfile() and selected(member.name, member.size):
                if kept+member.size > 10*1024**2:
                    raise RuntimeError('Selected text budget exceeded')
                data = archive.extractfile(member).read()
                data.decode('utf-8')
                target = OUT/'text'/f'{len(entries):05d}.txt'
                with target.open('xb') as stream:
                    stream.write(data)
                item['text_copy'] = str(target.relative_to(ROOT))
                item['sha256'] = hashlib.sha256(data).hexdigest()
                kept += len(data)
            entries.append(item)
    result = {'members': entries, 'expanded_bytes': total, 'text_copy_bytes': kept,
              'archive_sha256': sha.hexdigest(), 'author_code_executed': False}
    with (OUT/'inventory.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print('Inventory:', len(entries), 'members;', total, 'expanded bytes;', kept, 'text-copy bytes')


if __name__ == '__main__':
    main()
