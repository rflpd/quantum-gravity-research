"""Acquire the five unrestricted files in the locally pinned ORCA release."""
import datetime
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    source = Path('data/raw/orca-source-gate-v1/dataset.json')
    metadata = source.read_bytes()
    assert hashlib.sha256(metadata).hexdigest() == '24630f0aac62279a5c1a512b1b4709ccf2cfa27eb316988152de1b5eccfdf3ed'
    version = json.loads(metadata)['data']['latestVersion']
    files = version['files']
    assert len(files) == 5
    assert sum(f['dataFile']['filesize'] for f in files) < 15_000_000
    out = Path('data/raw/orca-release-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for entry in files:
        f = entry['dataFile']
        assert not entry['restricted']
        assert Path(f['filename']).name == f['filename']
        assert f['checksum']['type'] == 'MD5'
        url = f"https://opendata.km3net.de/api/access/datafile/{f['id']}"
        row = dict(name=f['filename'], url=url, expected_bytes=f['filesize'],
                   expected_md5=f['checksum']['value'],
                   utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                payload = response.read(f['filesize'] + 1)
                assert len(payload) == f['filesize'], 'Size mismatch'
                assert hashlib.md5(payload).hexdigest() == f['checksum']['value'], 'Checksum mismatch'
                (out / f['filename']).write_bytes(payload)
                row.update(status=response.status, bytes=len(payload),
                           sha256=hashlib.sha256(payload).hexdigest(), verified=True)
        except Exception as error:
            row.update(verified=False, error=str(error))
        rows.append(row)
        print(json.dumps(row), flush=True)
        (out / 'receipts.json').write_text(json.dumps(dict(dataset_version='2.3',
            source_sha256=hashlib.sha256(metadata).hexdigest(), sources=rows,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2) + '\n')
    assert all(row['verified'] for row in rows), 'Incomplete acquisition'


if __name__ == '__main__':
    main()
