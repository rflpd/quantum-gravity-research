"""Fetch the official 2022 ER release, not the nonpublic 2026 collapse inputs."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import urllib.request
import zipfile


def main():
    out = Path('data/raw/xenon-er-release-v1')
    out.mkdir(exist_ok=False)
    rows = []

    def fetch(name, url, limit):
        with urllib.request.urlopen(url, timeout=40) as response:
            data = response.read(limit+1)
            final_url = response.url
        assert len(data) <= limit
        (out/name).write_bytes(data)
        rows.append(dict(name=name, url=url, final_url=final_url,
                         bytes=len(data), sha256=hashlib.sha256(data).hexdigest()))
        (out/'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
        return data

    metadata = json.loads(fetch('metadata.json', 'https://zenodo.org/api/records/7992017', 1000000))
    assert metadata['metadata']['access_right'] == 'open'
    entry, = metadata['files']
    assert entry['key'] == 'zenodo.zip' and entry['size'] < 1000000
    data = fetch('zenodo.zip', entry['links']['self'], 1000000)
    assert len(data) == entry['size']
    assert 'md5:'+hashlib.md5(data).hexdigest() == entry['checksum']
    inventory = []
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        assert sum(item.file_size for item in archive.infolist()) < 5000000
        for item in archive.infolist():
            path = PurePosixPath(item.filename)
            assert not path.is_absolute() and '..' not in path.parts
            if item.is_dir():
                continue
            payload = archive.read(item)
            target = out/'extracted'/path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            inventory.append(dict(name=item.filename, bytes=len(payload),
                                  sha256=hashlib.sha256(payload).hexdigest()))
    (out/'inventory.json').write_text(json.dumps(dict(files=inventory,
        publisher_md5_verified=True,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
    pdf = fetch('published2026.pdf', 'https://publikationen.bibliothek.kit.edu/1000191643/177588474', 8000000)
    assert pdf.startswith(b'%PDF-')
    subprocess.run(['pdftotext', '-layout', str(out/'published2026.pdf'),
                    str(out/'published2026.pdf.txt')], check=True, timeout=30)
    print(json.dumps(inventory, indent=2))


if __name__ == '__main__':
    main()
