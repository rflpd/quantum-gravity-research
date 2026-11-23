"""Retain the versioned NG15 production-prior paper."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/pta-production-source-v1'
    out.mkdir(exist_ok=False)
    url = 'https://arxiv.org/pdf/2306.16213v1'
    row = dict(url=url, utc=datetime.now(timezone.utc).isoformat())
    try:
        with urllib.request.urlopen(url, timeout=35) as response:
            payload = response.read(10 * 1024**2 + 1)
            row.update(status=response.status, final_url=response.url)
        if len(payload) > 10 * 1024**2 or not payload.startswith(b'%PDF-'):
            raise ValueError('Invalid or oversized PDF')
        (out / 'paper.pdf').write_bytes(payload)
        row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
    except Exception as error:
        row['error'] = str(error)
    (out / 'receipt.json').write_text(json.dumps(row, indent=2) + '\n')
    print(json.dumps(row))


if __name__ == '__main__':
    main()
