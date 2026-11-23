"""Acquire the ancillary code's CDS input and verify the preselected DDO154 curve."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
import zipfile
import numpy as np
from astropy.table import Table


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/raw/sparc-cds-identity-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name in ('ReadMe','table2.dat'):
        url = 'https://cdsarc.cds.unistra.fr/ftp/J/AJ/152/157/'+name
        row = dict(name=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                payload = response.read(2*1024**2+1)
                row.update(status=response.status,final_url=response.url)
            if len(payload)>2*1024**2:
                raise ValueError('2MiB cap exceeded')
            (out/name).write_bytes(payload)
            row.update(bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = repr(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
        print(json.dumps(row),flush=True)
    if any('error' in r for r in receipts):
        return
    table = Table.read(out/'table2.dat',format='ascii.cds',readme=str(out/'ReadMe'))
    selected = table[table['Name']=='DDO154']
    cols = ['Rad','Vobs','e_Vobs','Vgas','Vdisk','Vbulge']
    actual = np.column_stack([selected[c] for c in cols])
    archive_path = root/'data/raw/sparc-source-gate-v1/Rotmod_LTG.zip'
    with zipfile.ZipFile(archive_path) as archive:
        original = np.loadtxt(io.BytesIO(archive.read('DDO154_rotmod.dat')))
    passed = actual.shape == original[:,:6].shape and np.array_equal(actual,original[:,:6])
    result = dict(galaxy='DDO154',points=len(actual),columns=cols,exact_match=bool(passed),
        archive_sha256=hashlib.sha256(archive_path.read_bytes()).hexdigest(),
        data=original.tolist(),selection='Full curve; no RAR point cuts',
        max_difference=float(np.max(np.abs(actual-original[:,:6]))) if actual.shape==original[:,:6].shape else None)
    (out/'identity.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='data'}))


if __name__=='__main__':
    main()
