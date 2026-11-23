"""Bounded HTTP range/HDF access probe; no inference, no remote code execution."""
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import urllib.request
from datetime import datetime, timezone

import h5py

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/gw-range-pilot-v1'
RAW = ROOT/'data/raw/gw-range-pilot-v1'
BLOCK = 128*1024
LIMIT = 32


def check_range(status, content_range, length, start, end, total):
    if status != 206:
        raise ValueError(f'Range request refused: HTTP {status}; body not read')
    match = re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)', content_range or '')
    if not match or tuple(map(int, match.groups())) != (start, end, total):
        raise ValueError('Content-Range identity mismatch')
    if length is not None and int(length) != end-start+1:
        raise ValueError('Content-Length mismatch')


class Remote(io.RawIOBase):
    def __init__(self, event):
        super().__init__()
        self.event, self.pos, self.etag = event, 0, None
        self.cache, self.receipts, self.attempts = {}, [], []

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        value = offset + (0 if whence==0 else self.pos if whence==1 else self.event['bytes'])
        if whence not in (0, 1, 2) or value < 0:
            raise ValueError('Invalid seek')
        self.pos = value
        return value

    def save(self):
        (OUT/'transport.json').write_text(json.dumps(dict(
            attempts=self.attempts, blocks=self.receipts, etag=self.etag,
            received_source_bytes=sum(r['bytes'] for r in self.receipts)), indent=2)+'\n')

    def block(self, start):
        if start in self.cache:
            return self.cache[start]
        if len(self.attempts) >= LIMIT:
            raise RuntimeError('Range request budget exhausted')
        if shutil.disk_usage(ROOT).free < 100*1024**3+BLOCK:
            raise RuntimeError('Disk floor')
        end = min(start+BLOCK, self.event['bytes'])-1
        headers = {'Range': f'bytes={start}-{end}', 'Accept-Encoding': 'identity'}
        if self.etag:
            headers['If-Match'] = self.etag
        attempt = dict(start=start, end=end, utc=datetime.now(timezone.utc).isoformat())
        self.attempts.append(attempt)
        self.save()
        with urllib.request.urlopen(urllib.request.Request(self.event['url'], headers=headers), timeout=30) as response:
            attempt.update(status=response.status, resolved_url=response.url,
                           headers=dict(response.headers.items()))
            self.save()
            check_range(response.status, response.headers.get('Content-Range'),
                        response.headers.get('Content-Length'), start, end, self.event['bytes'])
            tag = response.headers.get('ETag')
            if not tag or tag.startswith('W/') or (self.etag is not None and tag != self.etag):
                raise ValueError('Missing, weak or changed ETag')
            self.etag = tag
            data = response.read(end-start+1)
            name = f'{start:012d}.bin'
            (RAW/name).write_bytes(data)
            self.receipts.append(dict(file=name, start=start, bytes=len(data),
                sha256=hashlib.sha256(data).hexdigest()))
            self.save()
            if len(data) != end-start+1:
                raise ValueError('Truncated response')
        self.cache[start] = data
        return data

    def readinto(self, target):
        n = min(len(target), max(0, self.event['bytes']-self.pos))
        view = memoryview(target).cast('B')
        done = 0
        while done < n:
            start = self.pos//BLOCK*BLOCK
            block = self.block(start)
            offset = self.pos-start
            count = min(n-done, len(block)-offset)
            view[done:done+count] = block[offset:offset+count]
            done += count
            self.pos += count
        return n


def main():
    if OUT.exists() or RAW.exists():
        raise RuntimeError('Immutable pilot exists; inspect it instead of retrying')
    manifest = ROOT/'data/derived/gw-input-audit-v1/manifest.json'
    events = json.loads(manifest.read_text())['events']
    event = min((e for e in events if e['run']=='O4b'), key=lambda e:(e['bytes'],e['event']))
    OUT.mkdir(parents=True)
    RAW.mkdir(parents=True)
    result = dict(event=event, manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  status='STARTED', full_container_checksum_verified=False)
    remote = Remote(event)
    try:
        with h5py.File(remote, 'r') as hdf:
            result['root_keys'] = list(hdf.keys())
            group = hdf[event['samples_field']]
            result['waveform_keys'] = list(group.keys())
            if 'posterior_samples' in group:
                samples = group['posterior_samples']
                result['sample_node_type'] = type(samples).__name__
                if isinstance(samples, h5py.Dataset):
                    result['sample_shape'] = list(samples.shape)
                    result['sample_dtype'] = str(samples.dtype)
                    rows = samples[:16]
                    # Save native structured rows without pickle/object serialization.
                    import numpy as np
                    np.save(OUT/'sample_rows.npy', rows, allow_pickle=False)
                    result['rows_read'] = len(rows)
            result['status'] = 'HDF_INSPECTED_NOT_INFERENCE_READY'
    except Exception as error:
        result['status'] = 'STOPPED_ACCESS_GATE'
        result['error'] = f'{type(error).__name__}: {error}'
    finally:
        remote.save()
        remote.close()
        result['new_source_bytes'] = sum(r['bytes'] for r in remote.receipts)
        result['cumulative_source_bytes'] = 2318326869+result['new_source_bytes']
        (OUT/'result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
