#!/usr/bin/env python3
"""Pin clock inputs and inspect policy/coverage; do not install them."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/raw/pulsar-sep-clock-v1'
RESULT = ROOT/'data/derived/pulsar-sep-clock-v1/acquisition.json'
CURRENT = '52f68d9545fff367a9ceac525ee3c73482d2f0f7'
OLD = 'f9fd985de1bf923afe2f98fd9207a291abf4f5e2'
SOURCES = [
    ('current', 'ncyobs2obspm.clk', 555227, 'b126c9a939051ed874cc7993b770c834b5654e55'),
    ('current', 'obspm2gps.clk', 233465, '0690c4f9329b231948fd50021642f0652bc7865e'),
    ('current', 'gps2utc.clk', 340905, 'd85a1c41b2ed4b76d8cac5b52591f74ea68ebb31'),
    ('current', 'utc2tai.clk', 3089, '9d0ad566e0d39a210f9ec0a65ab7303a4484bb48'),
    ('current', 'tai2tt_bipm2019.clk', 36459, '75c59d3202a22910e01534de92450d55ba2ae528'),
    ('historical', 'ncyobs2obspm.clk', 565000, '886cd915a8544cc461bb97d0770ce85aa1cd73d2'),
    ('historical', 'obspm2gps.clk', 178854, '8365931d37003d791ff22f98cde0b1cb8a363bea'),
]


def main():
    total = sum(s[2] for s in SOURCES)
    if total > 5*1024**2 or shutil.disk_usage(ROOT).free-total < 100*1024**3:
        raise RuntimeError('Resource budget')
    if OUT.exists() or RESULT.exists():
        raise FileExistsError('Preserve existing acquisition')
    OUT.mkdir(parents=True)
    records = []
    try:
        for generation, name, size, expected in SOURCES:
            repo, commit = ('pulsar-clock-corrections', CURRENT) if generation == 'current' else ('tempo2', OLD)
            url = f'https://raw.githubusercontent.com/ipta/{repo}/{commit}/T2runtime/clock/{name}'
            with urlopen(url, timeout=30) as response:
                blob = response.read(size+1)
            git = hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()
            if len(blob) != size or git != expected:
                raise ValueError('Source size/git checksum failed')
            path = OUT/f'{generation}-{name}'
            with path.open('xb') as stream:
                stream.write(blob)
            records.append({'path': str(path.relative_to(ROOT)), 'url': url,
                            'bytes': len(blob), 'git_blob_sha1': git,
                            'sha256': hashlib.sha256(blob).hexdigest(),
                            'retrieved_utc': datetime.now(timezone.utc).isoformat()})
    finally:
        RESULT.parent.mkdir(parents=True, exist_ok=True)
        result = {'records': records, 'complete': len(records) == len(SOURCES),
                  'retained_source_bytes': sum(r['bytes'] for r in records),
                  'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                             for p in (Path(__file__), ROOT/'docs/pulsar_sep_clock_scope_20260924.md')}}
        with RESULT.open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print('Verified', result['retained_source_bytes'], 'bytes in', len(records), 'files')


if __name__ == '__main__':
    main()
