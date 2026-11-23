"""Retain a bounded primary-paper copy for the figure cross-check."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def main():
    cap = 5 * 1024**2
    assert shutil.disk_usage(ROOT).free - cap > 100 * 1024**3
    out = ROOT / 'data/raw/gw170817-paper-v1'
    out.mkdir(parents=True, exist_ok=False)
    url = 'https://arxiv.org/pdf/1804.04179v2'
    record = dict(url=url, retrieved_utc=datetime.now(timezone.utc).isoformat(),
                  status='STARTED', byte_cap=cap)
    data = b''
    try:
        with urlopen(url, timeout=60) as response:
            data = response.read(cap + 1)
        assert len(data) <= cap and data.startswith(b'%PDF-')
        (out / 'paper.pdf').write_bytes(data)
        record['status'] = 'RETAINED_LOCAL_HASH_ONLY'
    finally:
        record.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                      cumulative_retained_source_bytes=3742515030+len(data))
        (out / 'receipt.json').write_text(json.dumps(record, indent=2)+'\n')
        print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()
