"""Inspect a remote ZIP directory through bounded, verified HTTP ranges."""
import io
import json
from pathlib import Path
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class RangeReader(io.RawIOBase):
    def __init__(self, url, size, budget=16*1024**2):
        self.url, self.size, self.position = url, size, 0
        self.budget = budget
        self.transferred = 0
        self.requests = []

    def seekable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        pos = offset + (0 if whence == 0 else self.position if whence == 1 else self.size)
        if pos < 0 or whence not in (0, 1, 2):
            raise ValueError('Invalid seek')
        self.position = pos
        return pos

    def read(self, size=-1):
        n = max(0, self.size - self.position) if size < 0 else min(size, max(0, self.size - self.position))
        if n == 0:
            return b''
        if self.transferred + n > self.budget:
            raise ValueError('Range budget exceeded')
        if n > 2*1024**2:
            chunks = []
            remaining = n
            while remaining:
                chunk = self.read(min(remaining, 2*1024**2))
                chunks.append(chunk)
                remaining -= len(chunk)
            return b''.join(chunks)
        start, end = self.position, self.position + n - 1
        request = urllib.request.Request(self.url, headers={'Range': f'bytes={start}-{end}',
                                                           'Accept-Encoding': 'identity'})
        with urllib.request.urlopen(request, timeout=30) as response:
            record = dict(start=start, end=end, status=response.status,
                          content_range=response.headers.get('Content-Range'))
            self.requests.append(record)
            if response.status != 206 or record['content_range'] != f'bytes {start}-{end}/{self.size}':
                raise ValueError('Server did not honor exact range')
            data = response.read(n + 1)
        if len(data) != n:
            raise ValueError('Wrong range length')
        self.position += n
        self.transferred += n
        return data


def main():
    source = ROOT / 'data/raw/epta-release-gate-v1'
    metadata = json.loads((source / 'metadata.json').read_text())
    entry, = metadata['files']
    reader = RangeReader(entry['links']['self'], entry['size'])
    out = ROOT / 'data/raw/epta-remote-inventory-v1'
    out.mkdir(exist_ok=False)
    result = dict(url=reader.url, archive_bytes=reader.size,
                  archive_checksum_verified=False)
    try:
        with zipfile.ZipFile(reader) as archive:
            result['members'] = [dict(name=f.filename, bytes=f.file_size,
                                      compressed_bytes=f.compress_size, crc32=f.CRC)
                                 for f in archive.infolist()]
    except Exception as error:
        result['error'] = str(error)
    result.update(transferred_bytes=reader.transferred, requests=reader.requests)
    (out / 'inventory.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
