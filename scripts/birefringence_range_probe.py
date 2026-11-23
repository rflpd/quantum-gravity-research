"""Probe selective archive transport before any large acquisition."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import Request, urlopen

from gw_range_pilot import check_range

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://zenodo.org/records/21403342/files/SSB.zip'
TOTAL = 1242350333


def main():
    assert shutil.disk_usage(ROOT).free > 100*1024**3 + 128*1024**2
    destination = ROOT / 'data/derived/gw-birefringence-v1/range_probe.json'
    if destination.exists():
        print(destination.read_text())
        return
    start, end = TOTAL-22, TOTAL-1
    result = dict(url=URL, expected_total=TOTAL, start=start, end=end,
                  utc=datetime.now(timezone.utc).isoformat(), body_bytes_read=0)
    with urlopen(Request(URL, headers={'Range': f'bytes={start}-{end}',
                                      'Accept-Encoding': 'identity'}), timeout=30) as response:
        result.update(status=response.status,
                      headers={k: response.headers.get(k) for k in
                               ('Content-Length', 'Content-Range', 'ETag', 'Last-Modified')})
        try:
            check_range(response.status, response.headers.get('Content-Range'),
                        response.headers.get('Content-Length'), start, end, TOTAL)
        except ValueError as error:
            result.update(range_supported=False, reason=str(error))
        else:
            body = response.read(23)
            assert len(body) == 22
            raw = ROOT / 'data/raw/gw-birefringence-v1/zip_tail.bin'
            raw.write_bytes(body)
            result.update(range_supported=True, body_bytes_read=len(body),
                          sha256=hashlib.sha256(body).hexdigest(), hex=body.hex())
    result['cumulative_source_bytes'] = 4347808101 + result['body_bytes_read']
    destination.write_text(json.dumps(result, indent=2)+'\n')
    print(destination.read_text())


if __name__ == '__main__':
    main()
