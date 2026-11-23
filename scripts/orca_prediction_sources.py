"""Acquire pinned ORCA reference code, flux and methods without executing code."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request
import zipfile


def main():
    out = Path('data/raw/orca-prediction-sources-v1')
    out.mkdir(exist_ok=False)
    sources = [
        ('code.zip', 'https://zenodo.org/api/records/15715220/files/KM3NeT/KM3OpenOsc.jl-v1.0.0.zip/content', 300_000),
        ('flux.d.gz', 'https://www-rccn.icrr.u-tokyo.ac.jp/mhonda/public/nflx2014/frj-ally-20-01-solmin.d.gz', 2_000_000),
        ('methods.pdf', 'https://arxiv.org/pdf/2408.07015v2', 8_000_000),
    ]
    rows = []
    for name, url, cap in sources:
        row = dict(name=name, url=url, cap_bytes=cap,
                   utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=45) as response:
                payload = response.read(cap + 1)
                assert len(payload) <= cap, 'Download exceeds cap'
                if name == 'code.zip':
                    assert len(payload) == 259186
                    assert hashlib.md5(payload).hexdigest() == 'afff83bea9f9a9f2968837097504755b'
                if name.endswith('.pdf'):
                    assert payload.startswith(b'%PDF-')
                if name.endswith('.gz'):
                    assert payload.startswith(b'\x1f\x8b')
                (out / name).write_bytes(payload)
                row.update(status=response.status, bytes=len(payload),
                           sha256=hashlib.sha256(payload).hexdigest())
            if name.endswith('.pdf'):
                subprocess.run(['pdftotext', '-layout', str(out / name), str(out / (name + '.txt'))], check=True)
            if name == 'code.zip':
                with zipfile.ZipFile(out / name) as archive:
                    assert sum(i.file_size for i in archive.infolist()) < 5_000_000
                    for item in archive.infolist():
                        path = Path(item.filename)
                        assert not path.is_absolute() and '..' not in path.parts
                    archive.extractall(out / 'code')
                    row['members'] = archive.namelist()
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        print(json.dumps({k: v for k, v in row.items() if k != 'members'}), flush=True)
        (out / 'receipts.json').write_text(json.dumps(dict(sources=rows,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2) + '\n')


if __name__ == '__main__':
    main()
