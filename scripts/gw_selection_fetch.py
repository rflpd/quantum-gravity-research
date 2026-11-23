"""One bounded full injection download, never parse before publisher checksum."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import time
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw/gw-selection-v1'
OUT=ROOT/'data/derived/gw-selection-v1'


def main():
    if RAW.exists() or OUT.exists():
        raise RuntimeError('Existing attempt: inspect before resume, no silent retry')
    source=json.loads((ROOT/'data/derived/gw-input-audit-v1/manifest.json').read_text())['injection_candidate']
    if source['size']>1.2*1024**3 or shutil.disk_usage(ROOT).free<100*1024**3+2*source['size']:
        raise RuntimeError('Resource gate')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    partial=RAW/(source['key']+'.partial')
    receipt=dict(source=source,status='STARTED',bytes=0,utc=datetime.now(timezone.utc).isoformat())
    md5,sha=hashlib.md5(),hashlib.sha256()
    start=time.monotonic()
    def save():
        receipt['cumulative_source_bytes']=2448679495+receipt['bytes']
        (OUT/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    save()
    try:
        req=urllib.request.Request(source['links']['self'],headers={'Accept-Encoding':'identity'})
        with urllib.request.urlopen(req,timeout=60) as response:
            receipt['headers']=dict(response.headers.items())
            if response.status!=200:
                raise ValueError('Expected full response')
            with partial.open('xb') as stream:
                while receipt['bytes']<=source['size']:
                    chunk=response.read(min(1024**2,source['size']+1-receipt['bytes']))
                    if not chunk:
                        break
                    stream.write(chunk)
                    md5.update(chunk); sha.update(chunk)
                    receipt['bytes']+=len(chunk)
                    if receipt['bytes']%(64*1024**2)==0:
                        save()
                        print('received',receipt['bytes'],flush=True)
                    if time.monotonic()-start>1800:
                        raise TimeoutError('Thirty-minute batch download cap')
        if receipt['bytes']!=source['size'] or 'md5:'+md5.hexdigest()!=source['checksum']:
            raise ValueError('Size/publisher checksum mismatch')
        partial.rename(RAW/source['key'])
        receipt.update(status='VERIFIED',md5=md5.hexdigest(),sha256=sha.hexdigest())
    except Exception as e:
        receipt.update(status='STOPPED',error=f'{type(e).__name__}: {e}')
    receipt['elapsed_seconds']=time.monotonic()-start
    save()
    print(json.dumps({k:v for k,v in receipt.items() if k not in ('headers','source')},indent=2))


if __name__=='__main__':
    main()
