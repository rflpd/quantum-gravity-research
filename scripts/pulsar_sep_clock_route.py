#!/usr/bin/env python3
"""Retain the endpoint-compatible Tempo2 GPS link separately from generic GPS."""
from datetime import datetime, timezone
import hashlib
import json
from urllib.request import urlopen

import pulsar_sep_clocks as source


def main():
    name = 'gps2utc_tempo2.clk'
    url = f'https://raw.githubusercontent.com/ipta/pulsar-clock-corrections/{source.CURRENT}/T2runtime/clock/{name}'
    path = source.OUT/f'current-{name}'
    if path.exists():
        raise FileExistsError('Preserve existing input')
    with urlopen(url, timeout=30) as response:
        blob = response.read(443772)
    git = hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()
    if len(blob) != 443771 or git != 'fb0c1db6a1ca15efd18b540ce3fdd431cf5bb5f0':
        raise ValueError('Pinned input mismatch')
    with path.open('xb') as stream:
        stream.write(blob)
    receipt = {'path': str(path.relative_to(source.ROOT)), 'url': url,
               'bytes': len(blob), 'git_blob_sha1': git,
               'sha256': hashlib.sha256(blob).hexdigest(),
               'retrieved_utc': datetime.now(timezone.utc).isoformat(),
               'reason': 'Generic gps2utc.clk ends at UTC(USNO); this candidate explicitly ends at UTC.',
               'script_sha256': hashlib.sha256((source.ROOT/'scripts/pulsar_sep_clock_route.py').read_bytes()).hexdigest()}
    with (source.RESULT.parent/'route-acquisition.json').open('x') as stream:
        json.dump(receipt, stream, indent=2)
        stream.write('\n')
    print('Verified', len(blob), 'additional bytes')


if __name__ == '__main__':
    main()
