"""Bounded acquisition of current radiation-collapse papers and public metadata."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/radiation-frontier-v1')
    out.mkdir(exist_ok=False)
    sources = [
        ('xenon2026v2.pdf', 'https://arxiv.org/pdf/2506.05507v2'),
        ('atomic2026v1.pdf', 'https://arxiv.org/pdf/2608.07205v1'),
        ('atomic_code_metadata.json', 'https://api.github.com/repos/simonemanti/collapse'),
        ('atomic_data_metadata.json', 'https://zenodo.org/api/records/21234978'),
    ]
    rows = []
    for name, url in sources:
        row = dict(name=name, url=url, checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                payload = response.read(8000001)
                row.update(status=response.status, final_url=response.url)
            assert len(payload) <= 8000000
            if name.endswith('.pdf'):
                assert payload.startswith(b'%PDF-')
            else:
                json.loads(payload)
            (out/name).write_bytes(payload)
            row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
            if name.endswith('.pdf'):
                target = out/(name+'.txt')
                subprocess.run(['pdftotext', '-layout', str(out/name), str(target)], check=True, timeout=30)
                row['text_sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(sources=rows,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
