"""Bounded public-archive availability pilot; no scientific inference."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import urllib.request
import urllib.error
import zipfile

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/raw/quantum-wep-source-pilot-v1'
FILES=[('README.md','https://datadryad.org/downloads/file_stream/4864746',64*1024),
       ('data_for_aeh0529.zip','https://datadryad.org/downloads/file_stream/4864690',3*1024**2)]


def main():
    if OUT.exists():raise FileExistsError('Preserve pilot')
    OUT.mkdir()
    receipt=dict(status='STARTED',dataset_doi='10.5061/dryad.4xgxd25rg',
        scope='Two linked public files once each; <=4MiB total response payload; no extraction/execution/fitting',
        scientific_qualification=False,records=[],members=[])
    for name,url,limit in FILES:
        record=dict(name=name,url=url,time_utc=datetime.now(timezone.utc).isoformat(),limit_bytes=limit)
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                record.update(status_code=response.status,final_url=response.url,headers=dict(response.headers))
                payload=response.read(limit+1)
            if len(payload)>limit:raise ValueError('Payload cap exceeded')
            if name.endswith('.zip'):
                with zipfile.ZipFile(io.BytesIO(payload)) as archive:
                    members=archive.infolist()
                    if len(members)>200 or sum(m.file_size for m in members)>32*1024**2:
                        raise ValueError('Archive expansion cap')
                    for m in members:
                        path=PurePosixPath(m.filename)
                        if path.is_absolute() or '..' in path.parts:raise ValueError('Unsafe member')
                    bad=archive.testzip()
                    if bad:raise ValueError('CRC failed: '+bad)
                    receipt['members']=[dict(name=m.filename,bytes=m.file_size,crc32=m.CRC) for m in members]
            elif b'<html' in payload[:1000].lower() or b'<!doctype' in payload[:1000].lower():
                raise ValueError('HTML instead of README')
            (OUT/name).write_bytes(payload)
            record.update(status='RETRIEVED',bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest(),publisher_checksum_verified=False)
        except urllib.error.HTTPError as exc:
            record.update(status='HTTP_FAILURE',status_code=exc.code,error=str(exc))
        except Exception as exc:
            record.update(status='FAILED',error=repr(exc))
        receipt['records'].append(record)
    receipt['status']='RETRIEVED_UNQUALIFIED' if all(r['status']=='RETRIEVED' for r in receipt['records']) else 'INCOMPLETE'
    receipt['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (OUT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':main()
