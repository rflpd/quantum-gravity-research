"""Acquire the documented compiler revision through Ubuntu's signed index."""
from email.parser import Parser
import json
import lzma
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import time
from urllib.request import urlopen
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/raw/pulsar-sep-gcc94-v1'
TOOLCHAIN = ROOT / '.tools/pulsar-gcc94-v1'
BASE = 'https://archive.ubuntu.com/ubuntu/'
DIST = 'dists/focal-security/'
VERSION = '9.4.0-1ubuntu1~20.04.2'
PACKAGES = ('gcc-9-base', 'cpp-9', 'gcc-9', 'libgcc-9-dev', 'libstdc++-9-dev', 'g++-9')
KEYRING = Path('/usr/share/keyrings/ubuntu-archive-keyring.gpg')


def select_packages(data):
    selected = {}
    for paragraph in data.split('\n\n'):
        row = Parser().parsestr(paragraph)
        name = row.get('Package')
        if name not in PACKAGES:
            continue
        if name in selected or row['Version'] != VERSION or row['Architecture'] != 'amd64':
            raise ValueError('Unexpected package version/architecture/duplicate')
        selected[name] = dict(row.items())
    if set(selected) != set(PACKAGES):
        raise ValueError('Missing compiler package')
    return selected


def main():
    if OUT.exists() or TOOLCHAIN.exists():
        raise FileExistsError('Preserve acquisition')
    if shutil.disk_usage(ROOT).free < 102 * 1024**3:
        raise RuntimeError('Disk reserve')
    OUT.mkdir()
    result = dict(status='STARTED', base=BASE, distribution=DIST, version=VERSION,
                  keyring_sha256=digest(KEYRING), downloads={}, packages={})
    start = time.monotonic()

    def fetch(relative, name, limit):
        path = OUT / name
        size = 0
        with urlopen(BASE + relative, timeout=30) as response, path.open('xb') as stream:
            headers = dict(response.headers)
            while True:
                block = response.read(1024**2)
                if not block:
                    break
                size += len(block)
                if size > limit or time.monotonic()-start > 300:
                    raise RuntimeError('Acquisition budget')
                stream.write(block)
        result['downloads'][name] = dict(url=BASE+relative, bytes=size, sha256=digest(path), headers=headers)
        return path

    try:
        signed = fetch(DIST + 'InRelease', 'InRelease', 2*1024**2)
        with (OUT / 'gpgv.log').open('xb') as log:
            subprocess.run(['gpgv', '--keyring', str(KEYRING), '--output', str(OUT / 'Release'), str(signed)],
                           stdout=log, stderr=subprocess.STDOUT, check=True, timeout=30)
        release = Parser().parsestr((OUT / 'Release').read_text())
        checksums = {}
        for line in release['SHA256'].splitlines():
            if line.strip():
                sha, size, path = line.split()
                checksums[path] = (sha, int(size))
        index_name = 'main/binary-amd64/Packages.xz'
        index = fetch(DIST + index_name, 'Packages.xz', 20*1024**2)
        if (digest(index), index.stat().st_size) != checksums[index_name]:
            raise ValueError('Signed index checksum mismatch')
        decoded = lzma.decompress(index.read_bytes())
        if len(decoded) > 100*1024**2:
            raise RuntimeError('Index expansion budget')
        selected = select_packages(decoded.decode())
        TOOLCHAIN.mkdir()
        for name in PACKAGES:
            row = selected[name]
            relative = PurePosixPath(row['Filename'])
            if relative.is_absolute() or '..' in relative.parts or relative.parts[:2] != ('pool', 'main'):
                raise ValueError('Unsafe package path')
            package = fetch(str(relative), relative.name, 32*1024**2)
            if digest(package) != row['SHA256'] or package.stat().st_size != int(row['Size']):
                raise ValueError('Package checksum mismatch')
            subprocess.run(['dpkg-deb', '-x', str(package), str(TOOLCHAIN)], check=True, timeout=60)
            result['packages'][name] = row
        compiler = TOOLCHAIN / 'usr/bin/g++-9'
        proc = subprocess.run([str(compiler), '--version'], capture_output=True, text=True, check=True, timeout=30)
        if VERSION not in proc.stdout:
            raise ValueError('Extracted compiler identity differs')
        result.update(status='VERIFIED_EXTRACTED', compiler_version=proc.stdout,
                      compiler_sha256=digest(compiler), release_date=release['Date'],
                      full_historical_environment=False)
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['elapsed_seconds'] = time.monotonic()-start
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(result['status'], result['compiler_version'])


if __name__ == '__main__':
    main()
