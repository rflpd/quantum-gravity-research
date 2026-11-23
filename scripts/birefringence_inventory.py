"""Bounded acquisition and non-executing inventory of the LVK SSB release."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import tarfile
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/gw-birefringence-v1'
URL = 'https://dcc.ligo.org/public/0206/P2600129/002/SSB.tar.gz'
CAP = 65 * 1024**2


def main():
    assert shutil.disk_usage(ROOT).free > 100*1024**3 + CAP
    OUT.mkdir(exist_ok=True)
    path = OUT / 'SSB.tar.gz'
    if not path.exists():
        partial = OUT / 'SSB.tar.gz.partial'
        start = time.monotonic()
        size = 0
        with urlopen(URL, timeout=30) as response, partial.open('xb') as output:
            for chunk in iter(lambda: response.read(1024**2), b''):
                size += len(chunk)
                assert size <= CAP and time.monotonic()-start < 300
                output.write(chunk)
        partial.rename(path)
    assert path.stat().st_size <= CAP
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    members = []
    readmes = {}
    total = 0
    with tarfile.open(path, 'r:gz') as archive:
        for member in archive:
            p = PurePosixPath(member.name)
            assert not p.is_absolute() and '..' not in p.parts
            assert member.isfile() or member.isdir()
            total += member.size
            assert total <= 512*1024**2 and len(members) < 5000
            members.append(dict(name=member.name, size=member.size))
            if member.isfile() and p.name.lower().startswith('readme'):
                assert member.size < 128*1024
                readmes[member.name] = archive.extractfile(member).read().decode('utf-8')
    receipt = dict(url=URL, bytes=path.stat().st_size, sha256=digest,
                   cumulative_source_bytes=4290866493+path.stat().st_size,
                   expanded_bytes=total, members=members, readmes=readmes,
                   scope='Inventory only; no author code executed or posterior inference',
                   integrity='Local SHA256 replay; no publisher checksum verified')
    destination = OUT / 'inventory.json'
    encoded = json.dumps(receipt, indent=2)+'\n'
    if destination.exists():
        assert destination.read_text() == encoded
        print('Offline archive inventory replay PASS')
    else:
        destination.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
