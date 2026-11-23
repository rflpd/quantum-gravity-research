"""Capture the public author manuscript for the frozen gravimetry replay."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/raw/lattice-methods-arxiv-v1'
    out.mkdir(exist_ok=False)
    url = 'https://arxiv.org/pdf/2310.01344v1'
    row = dict(url=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
               runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            payload = response.read(8_000_001)
            assert len(payload) <= 8_000_000 and payload.startswith(b'%PDF-')
            pdf = out/'manuscript.pdf'
            pdf.write_bytes(payload)
            row.update(status=response.status, bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        subprocess.run(['pdftotext', '-layout', str(pdf), str(out/'manuscript.txt')], check=True)
        row['text_sha256'] = hashlib.sha256((out/'manuscript.txt').read_bytes()).hexdigest()
    except Exception as error:
        row['error'] = str(error)
    (out/'receipt.json').write_text(json.dumps(row, indent=2)+'\n')
    print(json.dumps(row))


if __name__ == '__main__':
    main()
