"""Acquire and inspect the corrected NG15 KDE release without extracting code."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
import zipfile

import numpy as np


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/raw/pta-kde-source-v1'
    out.mkdir(exist_ok=False)
    receipt = dict(utc=datetime.now(timezone.utc).isoformat(),
                   url='https://zenodo.org/records/21844115/files/ceffyl_data.zip?download=1',
                   expected_md5='b18bfd6fcfa310b7b9f9f0b4293eaefe')
    try:
        with urllib.request.urlopen(receipt['url'], timeout=40) as response:
            data = response.read(10*1024**2+1)
            receipt['status'] = response.status
        if len(data) > 10*1024**2:
            raise ValueError('Download cap exceeded')
        receipt.update(bytes=len(data), md5=hashlib.md5(data).hexdigest(),
                       sha256=hashlib.sha256(data).hexdigest())
        if receipt['md5'] != receipt['expected_md5']:
            raise ValueError('Publisher checksum mismatch')
        (out / 'ceffyl_data.zip').write_bytes(data)
        rows = []
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            if sum(x.file_size for x in archive.infolist()) > 100*1024**2:
                raise ValueError('Uncompressed inspection cap exceeded')
            for item in archive.infolist():
                row = dict(name=item.filename, bytes=item.file_size)
                if item.filename.endswith('.npy') and not item.filename.startswith('__MACOSX/'):
                    try:
                        a = np.load(io.BytesIO(archive.read(item)), allow_pickle=False)
                        row.update(shape=list(a.shape), dtype=str(a.dtype))
                        if np.issubdtype(a.dtype, np.number):
                            row.update(finite=int(np.isfinite(a).sum()), elements=a.size,
                                       minimum=float(np.nanmin(a)), maximum=float(np.nanmax(a)))
                    except ValueError as error:
                        row['inspection_error'] = str(error)
                rows.append(row)
        (out / 'inventory.json').write_text(json.dumps(rows, indent=2)+'\n')
        receipt['retained'] = True
    except Exception as error:
        receipt['error'] = str(error)
    (out / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
