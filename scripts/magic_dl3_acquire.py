"""Acquire one pinned MAGIC release, verify it, and inspect without extraction."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile


def main():
    out = Path('data/raw/magic-dl3-v03-v1')
    out.mkdir(exist_ok=False)
    url = 'https://zenodo.org/api/records/13898269'
    with urlopen(url, timeout=45) as response:
        payload = response.read(1_000_001)
    assert len(payload) <= 1_000_000
    record = json.loads(payload)
    (out / 'record.json').write_bytes(payload)
    assert record['id'] == 13898269
    entry = next(f for f in record['files'] if f['key'] == 'magic_dl3_pdr1.zip')
    assert entry['size'] < 50_000_000
    receipt = dict(utc=datetime.now(timezone.utc).isoformat(), metadata_url=url,
                   metadata_sha256=hashlib.sha256(payload).hexdigest(),
                   license=record['metadata'].get('license'),
                   url=entry['links']['self'], expected_bytes=entry['size'],
                   expected_checksum=entry['checksum'])
    (out / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    target = out / 'magic_dl3_pdr1.zip'
    md5, sha = hashlib.md5(), hashlib.sha256()
    size = 0
    with urlopen(receipt['url'], timeout=60) as response, target.open('xb') as stream:
        while chunk := response.read(1024 * 1024):
            size += len(chunk)
            if size > 50_000_000:
                raise ValueError('Archive exceeds cap')
            stream.write(chunk)
            md5.update(chunk)
            sha.update(chunk)
    assert size == entry['size']
    assert 'md5:'+md5.hexdigest() == entry['checksum']
    receipt.update(bytes=size, sha256=sha.hexdigest(), checksum_verified=True)
    with ZipFile(target) as archive:
        assert sum(i.file_size for i in archive.infolist()) < 250_000_000
        assert archive.testzip() is None
        receipt['members'] = [dict(name=i.filename, bytes=i.file_size)
                              for i in archive.infolist()]
        for item in archive.infolist():
            if Path(item.filename).name.lower() in ('readme.md', 'license', 'license.txt'):
                assert item.file_size < 100_000
                print(item.filename, archive.read(item).decode(), flush=True)
    (out / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({k: v for k, v in receipt.items() if k != 'members'}, indent=2))


if __name__ == '__main__':
    main()
