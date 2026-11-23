"""Fetch the public data archive explicitly linked by arXiv:1907.10731."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
import zipfile


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/s02-author-archive-v1'
    out.mkdir(exist_ok=False)
    row = dict(url='https://www.astro.ucla.edu/~ghezgroup/gc/gr/data.zip',
               linked_from='https://arxiv.org/abs/1907.10731v1',
               utc=datetime.now(timezone.utc).isoformat(), cap_bytes=50*1024**2)
    try:
        with urllib.request.urlopen(row['url'], timeout=35) as response:
            row.update(status=response.status, final_url=response.url)
            data = response.read(row['cap_bytes']+1)
        if len(data) > row['cap_bytes']:
            raise ValueError('Archive exceeds cap; not retained')
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            row['members'] = [dict(name=x.filename, bytes=x.file_size) for x in archive.infolist()]
        (out / 'data.zip').write_bytes(data)
        row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), retained=True)
    except Exception as error:
        row['error'] = str(error)
    (out / 'receipt.json').write_text(json.dumps(row, indent=2)+'\n')
    print(json.dumps(row, indent=2))


if __name__ == '__main__':
    main()
