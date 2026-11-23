"""Acquire disjoint supplementary windows; inspect mask only, not spectra."""
import hashlib
import io
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INTERVALS = ((222000,232000),(270000,288000),(754000,765000))


def main():
    source = ROOT/'data/raw/cavity-source-pilot-v1/record.json'
    metadata = json.loads(source.read_text())
    out = ROOT/'data/raw/cavity-holdout-v1'
    out.mkdir(exist_ok=False)
    receipt = {'started_utc': datetime.now(timezone.utc).isoformat(),
               'source_metadata_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'status': 'incomplete', 'files': [],
               'scope': 'integrity and mask only; no amplitude or spectral analysis'}
    try:
        for start,end in INTERVALS:
            key = f'{start}_s_{end}_s_data_for_supp_fig_1.txt'
            entry, = [v for v in metadata['files'] if v['key'] == key]
            url = entry['links']['self']
            if not url.startswith('https://zenodo.org/api/records/5717954/files/'):
                raise ValueError('Unexpected source URL')
            with urlopen(url,timeout=30) as response:
                body = response.read(512*1024+1)
            if len(body)>512*1024 or len(body)!=entry['size']:
                raise ValueError('Size mismatch or limit exceeded')
            if 'md5:'+hashlib.md5(body).hexdigest()!=entry['checksum']:
                raise ValueError('Checksum mismatch')
            values = np.loadtxt(io.BytesIO(body))
            if values.shape!=(end-start+1,) or not np.isfinite(values).all():
                raise ValueError('Unexpected layout')
            if not end<833000:
                raise ValueError('Overlap with existing segment')
            (out/key).write_bytes(body)
            receipt['files'].append({'key':key,'url':url,'bytes':len(body),
                                     'repository_checksum':entry['checksum'],
                                     'sha256':hashlib.sha256(body).hexdigest(),
                                     'start_s':start,'end_s_inclusive':end,
                                     'samples':len(values),'valid_nonzero':int(np.count_nonzero(values))})
        receipt['status']='acquired_integrity_checked_holdout_not_fitted'
    except Exception as error:
        receipt['error']=f'{type(error).__name__}: {error}'
        raise
    finally:
        receipt['finished_utc']=datetime.now(timezone.utc).isoformat()
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
        print(json.dumps(receipt,indent=2))


if __name__=='__main__':
    main()
