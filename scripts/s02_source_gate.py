"""Acquire the published S0-2 reduced tables and supplement, verifying archive MD5."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/s02-source-gate-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, expected in [
        ('aav8137_Data_S1.txt', 'ee8e77fe34375f7ecf7c6414a210b19b'),
        ('aav8137_Data_S2.txt', 'e7bce3378c7505990258e2233f6a9d16'),
        ('aav8137_Do_SM.pdf', 'c7e2ea6361c2bfa414752d94d8c4897a'),
    ]:
        url = 'https://authors.library.caltech.edu/records/sgk8r-c8d85/files/' + name + '?download=1'
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat(), expected_md5=expected)
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                data = response.read(5*1024**2+1)
                row['status'] = response.status
            if len(data) > 5*1024**2:
                raise ValueError('Size cap exceeded')
            row.update(bytes=len(data), md5=hashlib.md5(data).hexdigest(), sha256=hashlib.sha256(data).hexdigest())
            if row['md5'] != expected:
                raise ValueError('Archive checksum mismatch')
            (out / name).write_bytes(data)
            row['retained'] = True
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
