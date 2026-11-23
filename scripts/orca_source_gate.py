"""Bounded ORCA release inventory; no event fit or upstream code execution."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/orca-source-gate-v1')
    out.mkdir(exist_ok=False)
    sources = [
        ('dataset.json', 'https://opendata.km3net.de/api/datasets/:persistentId/?persistentId=doi:10.5072/FK2/Y0UXVW', 3_000_000),
        ('software.json', 'https://zenodo.org/api/records/15715220', 2_000_000),
        ('readme.md', 'https://raw.githubusercontent.com/KM3NeT/KM3OpenOsc.jl/main/README.md', 300_000),
        ('addendum.pdf', 'https://inspirehep.net/files/0e089d936b2bc815dc4b2f03de81e46c', 3_000_000),
    ]
    rows = []
    for name, url, cap in sources:
        row = dict(name=name, url=url, cap_bytes=cap,
                   utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                payload = response.read(cap + 1)
                if len(payload) > cap:
                    raise ValueError('Source exceeds cap')
                if name.endswith('.json'):
                    json.loads(payload)
                if name.endswith('.pdf') and not payload.startswith(b'%PDF-'):
                    raise ValueError('Not a PDF')
                (out / name).write_bytes(payload)
                row.update(status=response.status, resolved_url=response.url,
                           bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
            if name.endswith('.pdf'):
                target = out / (name + '.txt')
                subprocess.run(['pdftotext', '-layout', str(out / name), str(target)], check=True)
                row['text_sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        print(json.dumps(row), flush=True)
        (out / 'receipts.json').write_text(json.dumps(dict(sources=rows,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2) + '\n')


if __name__ == '__main__':
    main()
