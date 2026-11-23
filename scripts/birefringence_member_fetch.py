"""Retrieve one alphabetically selected HDF ZIP member with range/CRC checks."""
import hashlib
import io
import json
from pathlib import Path
import shutil
import zipfile
from urllib.request import Request, urlopen

from gw_range_pilot import check_range
from birefringence_range_probe import URL, TOTAL

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/gw-birefringence-member-v1'
CAP = 128*1024**2


class Remote(io.RawIOBase):
    def __init__(self):
        self.pos = 0
        self.received = 0
        self.receipts = []

    def seek(self, offset, whence=0):
        assert whence in (0, 1, 2)
        self.pos = offset + (0 if whence == 0 else self.pos if whence == 1 else TOTAL)
        assert self.pos >= 0
        return self.pos

    def tell(self):
        return self.pos

    def seekable(self):
        return True

    def read(self, size=-1):
        size = min(TOTAL-self.pos, size if size >= 0 else TOTAL-self.pos)
        if size <= 0:
            return b''
        assert self.received + size <= CAP and len(self.receipts) < 20
        start, end = self.pos, self.pos+size-1
        with urlopen(Request(URL, headers={'Range': f'bytes={start}-{end}',
                                          'Accept-Encoding': 'identity'}), timeout=30) as response:
            check_range(response.status, response.headers.get('Content-Range'),
                        response.headers.get('Content-Length'), start, end, TOTAL)
            data = response.read(size+1)
            assert len(data) == size
        self.received += size
        self.pos += size
        filename = f'range_{start}_{end}.bin'
        path = OUT / filename
        if path.exists():
            assert path.read_bytes() == data
        else:
            path.write_bytes(data)
        self.receipts.append(dict(file=filename, bytes=size,
                                  sha256=hashlib.sha256(data).hexdigest()))
        (OUT / 'transport.json').write_text(json.dumps(self.receipts, indent=2)+'\n')
        return data


def main():
    assert shutil.disk_usage(ROOT).free > 100*1024**3 + 2*CAP
    OUT.mkdir(exist_ok=True)
    receipt_path = OUT / 'receipt.json'
    if receipt_path.exists():
        receipt = json.loads(receipt_path.read_text())
        for row in receipt['ranges']:
            data = (OUT / row['file']).read_bytes()
            assert len(data) == row['bytes'] and hashlib.sha256(data).hexdigest() == row['sha256']
        with (OUT / 'event.h5').open('rb') as stream:
            assert hashlib.file_digest(stream, 'sha256').hexdigest() == receipt['member_sha256']
        print('Offline range/member integrity PASS')
        print(json.dumps(receipt, indent=2))
        return
    remote = Remote()
    with zipfile.ZipFile(remote) as archive:
        names = sorted(n for n in archive.namelist() if n.endswith(('.h5', '.hdf5')))
        (OUT / 'members.json').write_text(json.dumps(names, indent=2)+'\n')
        assert names
        info = archive.getinfo(names[0])
        assert info.file_size < CAP and info.compress_size < CAP
        with archive.open(info) as member:
            payload = member.read(CAP+1)
        assert len(payload) == info.file_size
    (OUT / 'event.h5').write_bytes(payload)
    receipt = dict(url=URL, member=names[0], member_bytes=len(payload),
                   member_sha256=hashlib.sha256(payload).hexdigest(), crc32=info.CRC,
                   ranges=remote.receipts, transferred=remote.received,
                   cumulative_source_bytes=4347808123+sum(p.stat().st_size for p in OUT.glob('range_*.bin')),
                   caveats=['CRC and range lengths verified; no full archive MD5 validation',
                            'Server supplies no ETag; ranges lack a server version validator',
                            'Decompressed member is a derived copy excluded from acquisition count'])
    receipt_path.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
