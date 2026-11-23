"""Bounded primary metadata and methods acquisition; no event fit."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/icecube-source-gate-v1')
    out.mkdir(exist_ok=False)
    rows = []
    sources = [
        ('dataset.json', 'https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/9WGYQN', 2_000_000),
        ('decoherence2023v1.pdf', 'https://arxiv.org/pdf/2308.00105v1', 5_000_000),
        ('sensitivity2025v1.pdf', 'https://arxiv.org/pdf/2507.12316v1', 3_000_000),
    ]
    for name, url, cap in sources:
        row = dict(name=name, url=url, cap_bytes=cap, utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                payload = response.read(cap+1)
                if len(payload)>cap:
                    raise ValueError('Source exceeds cap')
                if name.endswith('.pdf') and not payload.startswith(b'%PDF-'):
                    raise ValueError('Not a PDF')
                if name.endswith('.json'):
                    json.loads(payload)
                (out/name).write_bytes(payload)
                row.update(status=response.status, bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
            if name.endswith('.pdf'):
                target = out/(name+'.txt')
                subprocess.run(['pdftotext', '-layout', str(out/name), str(target)], check=True)
                row['text_sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        print(json.dumps(row), flush=True)
    (out/'receipts.json').write_text(json.dumps(dict(sources=rows,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')


if __name__ == '__main__':
    main()
