"""One pinned, checksum-verified event acquisition and schema inventory."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request

import h5py

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/gw-single-event-v1'
OUT = ROOT/'data/derived/gw-single-event-v1'


def hashes(path):
    md5, sha = hashlib.md5(), hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024**2), b''):
            md5.update(chunk)
            sha.update(chunk)
    return dict(md5=md5.hexdigest(), sha256=sha.hexdigest())


def main():
    if RAW.exists() or OUT.exists():
        raise RuntimeError('Existing pilot: inspect/reverify; never silently retry')
    event = json.loads((ROOT/'data/derived/gw-range-pilot-v1/result.json').read_text())['event']
    if event['bytes'] > 100*1024**2 or shutil.disk_usage(ROOT).free < 100*1024**3+2*event['bytes']:
        raise RuntimeError('Resource gate')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    path = RAW/(event['file']+'.partial')
    receipt = dict(event=event, started_utc=datetime.now(timezone.utc).isoformat(),
                   status='STARTED', bytes=0, full_checksum_verified=False)
    try:
        request = urllib.request.Request(event['url'], headers={'Accept-Encoding':'identity'})
        with urllib.request.urlopen(request, timeout=60) as response:
            receipt.update(http_status=response.status, headers=dict(response.headers.items()),
                           resolved_url=response.url)
            if response.status != 200:
                raise ValueError('Expected full HTTP200 response')
            length = response.headers.get('Content-Length')
            if length is not None and int(length) != event['bytes']:
                raise ValueError('Unexpected Content-Length')
            with path.open('xb') as stream:
                remaining = event['bytes']+1
                while remaining:
                    chunk = response.read(min(1024**2, remaining))
                    if not chunk:
                        break
                    stream.write(chunk)
                    receipt['bytes'] += len(chunk)
                    remaining -= len(chunk)
        if receipt['bytes'] != event['bytes']:
            raise ValueError('File size mismatch')
        receipt.update(hashes(path))
        if 'md5:'+receipt['md5'] != event['checksum']:
            raise ValueError('Publisher checksum mismatch')
        final = RAW/event['file']
        path.rename(final)
        receipt.update(status='VERIFIED', full_checksum_verified=True)
        schema = []
        with h5py.File(final, 'r') as hdf:
            def visit(name, node):
                if isinstance(node, h5py.Dataset):
                    schema.append(dict(path=name, shape=list(node.shape), dtype=str(node.dtype),
                                       logical_bytes=int(node.size*node.dtype.itemsize)))
            hdf.visititems(visit)
            receipt['root_keys'] = list(hdf.keys())
            receipt['waveform_keys'] = list(hdf[event['samples_field']].keys())
        (OUT/'schema.json').write_text(json.dumps(schema, indent=2)+'\n')
    except Exception as error:
        receipt.update(status='STOPPED', error=f'{type(error).__name__}: {error}')
    finally:
        receipt['cumulative_source_bytes'] = 2318326869+receipt['bytes']
        (OUT/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
