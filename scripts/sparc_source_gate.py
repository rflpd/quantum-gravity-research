"""Acquire small author-hosted SPARC products for qualification, not fitting."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile
import io


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/raw/sparc-source-gate-v1'
    out.mkdir(exist_ok=False)
    rows = []
    for name in ('SPARC_Lelli2016c.mrt', 'Rotmod_LTG.zip', 'RARbins.mrt', 'RAR.mrt'):
        url = 'https://astroweb.case.edu/SPARC/' + name
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(4*1024**2+1)
                row.update(status=response.status, final_url=response.url)
            if len(data) > 4*1024**2:
                raise ValueError('Size cap exceeded')
            if name.endswith('.zip'):
                with zipfile.ZipFile(io.BytesIO(data)) as archive:
                    if sum(i.file_size for i in archive.infolist()) > 16*1024**2:
                        raise ValueError('Expansion cap exceeded')
                    if archive.testzip() is not None:
                        raise ValueError('CRC failure')
                    row['members'] = len(archive.infolist())
            elif b'<html' in data[:1024].lower():
                raise ValueError('Unexpected HTML')
            (out / name).write_bytes(data)
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
