"""Fetch the missing focal compiler dependency through signed metadata."""
from email.parser import Parser
import json
import lzma
from pathlib import PurePosixPath
import subprocess
from urllib.request import urlopen
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_gcc94_source import BASE, KEYRING

OUT = ROOT / 'data/raw/pulsar-sep-gcc94-isl-v1'
TARGET = ROOT / '.tools/pulsar-gcc94-isl-v1'


def main():
    if OUT.exists() or TARGET.exists():
        raise FileExistsError('Preserve dependency acquisition')
    OUT.mkdir()
    result = dict(status='STARTED', downloads={}, keyring_sha256=digest(KEYRING))

    def fetch(relative, name, limit):
        with urlopen(BASE + relative, timeout=30) as response:
            data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError('Download budget')
        path = OUT / name
        with path.open('xb') as stream:
            stream.write(data)
        result['downloads'][name] = dict(url=BASE+relative, sha256=digest(path), bytes=len(data))
        return path

    try:
        signed = fetch('dists/focal/InRelease', 'InRelease', 2*1024**2)
        with (OUT / 'gpgv.log').open('xb') as log:
            subprocess.run(['gpgv', '--keyring', str(KEYRING), '--output', str(OUT / 'Release'), str(signed)],
                           stdout=log, stderr=subprocess.STDOUT, check=True, timeout=30)
        release = Parser().parsestr((OUT / 'Release').read_text())
        checks = {p: (h, int(s)) for line in release['SHA256'].splitlines() if line.strip() for h, s, p in [line.split()]}
        name = 'main/binary-amd64/Packages.xz'
        index = fetch('dists/focal/' + name, 'Packages.xz', 20*1024**2)
        if (digest(index), index.stat().st_size) != checks[name]:
            raise ValueError('Index checksum mismatch')
        rows = [Parser().parsestr(p) for p in lzma.decompress(index.read_bytes()).decode().split('\n\n')]
        rows = [r for r in rows if r['Package'] == 'libisl22' and r['Architecture'] == 'amd64']
        if len(rows) != 1:
            raise ValueError('Ambiguous dependency')
        row = rows[0]
        relative = PurePosixPath(row['Filename'])
        if relative.is_absolute() or '..' in relative.parts or relative.parts[:2] != ('pool', 'main'):
            raise ValueError('Unsafe package path')
        package = fetch(str(relative), relative.name, 16*1024**2)
        if (digest(package), package.stat().st_size) != (row['SHA256'], int(row['Size'])):
            raise ValueError('Package checksum mismatch')
        TARGET.mkdir()
        subprocess.run(['dpkg-deb', '-x', str(package), str(TARGET)], check=True, timeout=60)
        result.update(status='VERIFIED_EXTRACTED', package=dict(row.items()))
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(result['status'], row['Version'])


if __name__ == '__main__':
    main()
