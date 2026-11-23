#!/usr/bin/env python3
"""Retain timing source for static inspection, never import or execute it."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

from pulsar_sep_inventory import members

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/raw/pulsar-sep-model-v1'
RESULT = ROOT/'data/derived/pulsar-sep-model-v1/inventory.json'
META = ROOT/'data/raw/pulsar-sep-v1/record.json'


def main():
    source = next(f for f in json.loads(META.read_text())['files'] if f['key'] == 'nutimo.tar.bz2')
    if OUT.exists() or RESULT.exists():
        raise FileExistsError('Preserve acquisition; inspect offline')
    if source['size'] > 2*1024**2 or shutil.disk_usage(ROOT).free-source['size'] < 100*1024**3:
        raise RuntimeError('Resource gate failed')
    with urlopen(source['links']['self'], timeout=30) as response:
        blob = response.read(source['size']+1)
        final_url = response.url
    algorithm, expected = source['checksum'].split(':')
    if len(blob) != source['size'] or hashlib.new(algorithm, blob).hexdigest() != expected:
        raise ValueError('Publisher integrity failed')
    OUT.mkdir(parents=True)
    with (OUT/source['key']).open('xb') as stream:
        stream.write(blob)
    result = {'source': source, 'final_url': final_url,
              'retrieved_utc': datetime.now(timezone.utc).isoformat(),
              'sha256': hashlib.sha256(blob).hexdigest(), 'retained_source_bytes': len(blob),
              'members': members(blob), 'author_code_executed': False,
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (META, Path(__file__), ROOT/'scripts/pulsar_sep_inventory.py',
                                   ROOT/'docs/pulsar_sep_model_scope_20260924.md')}}
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    with RESULT.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print('Verified', len(blob), 'bytes;', len(result['members']), 'members')


if __name__ == '__main__':
    main()
