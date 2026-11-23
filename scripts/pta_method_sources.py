"""Retain fixed Ceffyl evaluator sources and the versioned method paper."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/pta-method-sources-v1'
    out.mkdir(exist_ok=False)
    commit = '0cd2b3ad6f1100d6b3b287bd28718663672262af'
    base = 'https://raw.githubusercontent.com/astrolamb/ceffyl/' + commit + '/'
    rows = []
    for name, url in [('method.pdf', 'https://arxiv.org/pdf/2303.15442v3'),
                      ('ceffyl.py', base+'ceffyl/ceffyl.py'),
                      ('models.py', base+'ceffyl/models.py')]:
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                data = response.read(8*1024**2+1)
                row['status'] = response.status
            if len(data) > 8*1024**2:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF-'):
                raise ValueError('Not a PDF')
            (out / name).write_bytes(data)
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
