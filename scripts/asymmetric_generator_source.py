"""Pin the PDF separately from HTML before checking displayed equations."""
import hashlib
import json
import datetime
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/asymmetric-generator-source-v1')
    out.mkdir(exist_ok=False)
    url = 'https://arxiv.org/pdf/2502.03489v2'
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read(4_000_001)
        assert len(data) <= 4_000_000 and data.startswith(b'%PDF-')
        (out/'proposal-v2.pdf').write_bytes(data)
        row = dict(url=url, status=response.status, bytes=len(data),
                   sha256=hashlib.sha256(data).hexdigest(),
                   utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                   runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    subprocess.run(['pdftotext', '-layout', str(out/'proposal-v2.pdf'), str(out/'proposal-v2.txt')], check=True)
    (out/'receipt.json').write_text(json.dumps(row, indent=2)+'\n')
    print(json.dumps(row))


if __name__ == '__main__':
    main()
