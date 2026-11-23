"""Acquire the pinned author release; inspect ZIP without executing code."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile


def main():
    record_path = Path('data/raw/direct-wave-gate-v1/record.json')
    record = json.loads(record_path.read_text())
    assert record['id'] == 20017347
    entry, = record['files']
    assert entry['key'] == 'GW250114_horizon_signatures.zip'
    assert entry['size'] < 60_000_000
    out = Path('data/raw/direct-wave-author-release-v1')
    out.mkdir(exist_ok=False)
    receipt = dict(utc=datetime.now(timezone.utc).isoformat(),
                   record_path=str(record_path),
                   record_sha256=hashlib.sha256(record_path.read_bytes()).hexdigest(),
                   url=entry['links']['self'], expected_bytes=entry['size'],
                   expected_checksum=entry['checksum'])
    (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    target = out/entry['key']
    md5, sha, size = hashlib.md5(), hashlib.sha256(), 0
    with urlopen(receipt['url'], timeout=60) as response, target.open('xb') as stream:
        receipt['final_url'] = response.url
        while chunk := response.read(1024*1024):
            size += len(chunk)
            if size > 60_000_000:
                raise ValueError('Archive exceeds cap')
            stream.write(chunk)
            md5.update(chunk)
            sha.update(chunk)
    assert size == entry['size']
    assert 'md5:'+md5.hexdigest() == entry['checksum']
    receipt.update(bytes=size, sha256=sha.hexdigest(), checksum_verified=True)
    with ZipFile(target) as archive:
        assert sum(i.file_size for i in archive.infolist()) < 300_000_000
        assert archive.testzip() is None
        receipt['members'] = [dict(name=i.filename, bytes=i.file_size)
                              for i in archive.infolist()]
    (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
