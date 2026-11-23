"""Acquire official Boost 1.55 archive and extract verified header files only."""
import json
from html.parser import HTMLParser
from pathlib import PurePosixPath
import shutil
import tarfile
import time
from urllib.request import urlopen
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/raw/pulsar-sep-boost155-v1'
HEADERS = ROOT / '.tools/boost-1.55-headers-v1'
PAGE = 'https://www.boost.org/releases/1.55.0/'
URL = 'https://archives.boost.io/release/1.55.0/source/boost_1_55_0.tar.bz2'
SHA = 'fff00023dd79486d444c8e29922f4072e1d451fc5a4d2b6075852ead7f2b7b52'


class Checksums(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'input' and attrs.get('aria-label') == 'SHA256 checksum for boost_1_55_0.tar.bz2':
            self.values.append(attrs.get('value'))


def main():
    if OUT.exists() or HEADERS.exists():
        raise FileExistsError('Preserve source')
    if shutil.disk_usage(ROOT).free < 102 * 1024**3:
        raise RuntimeError('Disk reserve')
    OUT.mkdir()
    result = dict(status='STARTED', url=URL, page=PAGE, expected_sha256=SHA)
    start = time.monotonic()
    try:
        with urlopen(PAGE, timeout=30) as response:
            page = response.read(2000001)
        parser = Checksums()
        parser.feed(page.decode())
        if len(page) > 2000000 or parser.values != [SHA]:
            raise ValueError('Publisher checksum missing or changed')
        (OUT / 'release.html').write_bytes(page)
        archive = OUT / 'boost_1_55_0.tar.bz2'
        with urlopen(URL, timeout=30) as response, archive.open('xb') as stream:
            result['response_headers'] = dict(response.headers)
            size = 0
            while True:
                block = response.read(1024**2)
                if not block:
                    break
                size += len(block)
                if size > 100 * 1024**2 or time.monotonic()-start > 300:
                    raise RuntimeError('Download budget')
                stream.write(block)
        if digest(archive) != SHA:
            raise ValueError('Archive checksum mismatch')
        HEADERS.mkdir()
        hashes = {}
        total = 0
        with tarfile.open(archive) as source:
            for member in source:
                if not member.name.startswith('boost_1_55_0/boost/') or member.isdir():
                    continue
                relative = PurePosixPath(member.name).relative_to('boost_1_55_0')
                if not member.isfile() or relative.is_absolute() or '..' in relative.parts:
                    raise ValueError('Unsafe header member')
                total += member.size
                if total > 512 * 1024**2 or len(hashes) > 50000:
                    raise RuntimeError('Extraction budget')
                target = HEADERS / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('xb') as stream:
                    shutil.copyfileobj(source.extractfile(member), stream)
                hashes[str(relative)] = digest(target)
        api = HEADERS / 'boost/numeric/odeint/stepper/bulirsch_stoer_dense_out.hpp'
        if digest(api) != '5b85b3cde7bdd1bf013e6625d1a9c079fbaef8f69cf5d42966056e1ac9a96850':
            raise ValueError('Release and historical Git header differ')
        result.update(status='VERIFIED', archive_bytes=size, extracted_bytes=total,
                      header_count=len(hashes), header_hashes=hashes,
                      release_page_sha256=digest(OUT / 'release.html'))
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['elapsed_seconds'] = time.monotonic()-start
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(result['status'], result['header_count'], result['archive_bytes'])


if __name__ == '__main__':
    main()
