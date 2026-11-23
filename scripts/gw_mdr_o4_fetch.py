"""Bounded O4a MDR archive acquisition and metadata-only inventory."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
import time
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
URL='https://dcc.ligo.org/public/0206/P2600129/002/MDR.tar.gz'


def main():
    cap=200*1024**2
    assert shutil.disk_usage(ROOT).free-cap>100*1024**3
    assert 3838025885+cap<10*1024**3
    out=ROOT/'data/raw/gw-mdr-o4-v1'
    out.mkdir(parents=True,exist_ok=False)
    receipt=dict(url=URL,status='STARTED',retrieved_utc=datetime.now(timezone.utc).isoformat(),
                 publisher_checksum='Not supplied on inspected landing page')
    sha=hashlib.sha256(); n=0; start=time.monotonic()
    try:
        with urlopen(URL,timeout=30) as response, (out/'MDR.tar.gz.partial').open('xb') as f:
            receipt['headers']=dict(response.headers.items())
            expected=response.headers.get('Content-Length')
            if expected is not None:
                assert int(expected)<=cap
            for chunk in iter(lambda:response.read(1024**2),b''):
                if n+len(chunk)>cap or time.monotonic()-start>600:
                    raise RuntimeError('Acquisition limit exceeded')
                f.write(chunk);n+=len(chunk);sha.update(chunk)
            if expected is not None:
                assert n==int(expected)
        (out/'MDR.tar.gz.partial').rename(out/'MDR.tar.gz')
        receipt['status']='RETAINED_LOCAL_HASH_ONLY'
    finally:
        receipt.update(bytes=n,sha256=sha.hexdigest(),cumulative_retained_source_bytes=3838025885+n)
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
        print(json.dumps(receipt,indent=2),flush=True)
    inventory=[]; total=0
    with tarfile.open(out/'MDR.tar.gz','r|gz') as archive:
        for member in archive:
            total+=member.size
            assert total<2*1024**3 and len(inventory)<10000
            inventory.append(dict(name=member.name,bytes=member.size,
                                  regular=member.isfile()))
            if member.isfile() and 'readme' in member.name.lower():
                assert member.size<1024**2
                print('README:',member.name,archive.extractfile(member).read().decode(),flush=True)
    dest=ROOT/'data/derived/gw-mdr-o4-v1'
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
    print('Members',len(inventory),'declared expanded bytes',total)
    print('Names',[i['name'] for i in inventory[:25]])


if __name__=='__main__':
    main()
