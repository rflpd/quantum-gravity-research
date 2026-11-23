"""Bounded acquisition of published MDR density grids, no sample archive."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import time
from urllib.request import urlopen
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    out = ROOT/'data/raw/gw-mdr-v1'
    size = 94846535
    assert shutil.disk_usage(ROOT).free-size-1024**2 > 100*1024**3
    assert 3743173359+size+1024**2 < 10*1024**3
    out.mkdir(parents=True, exist_ok=False)
    meta_url = 'https://zenodo.org/api/records/18789951'
    with urlopen(meta_url, timeout=30) as response:
        meta = response.read(1024**2+1)
    assert len(meta) <= 1024**2
    release = json.loads(meta)
    source = next(f for f in release['files'] if f['key']=='pdf.zip')
    assert source['size']==size
    assert source['checksum']=='md5:8b61906fedd08ac0311fe686d8f6e857'
    (out/'release.json').write_bytes(meta)
    sha, md5 = hashlib.sha256(), hashlib.md5()
    n = 0
    receipt = dict(source=source, metadata_url=meta_url,
                   metadata_sha256=hashlib.sha256(meta).hexdigest(),
                   metadata_bytes=len(meta), status='STARTED',
                   retrieved_utc=datetime.now(timezone.utc).isoformat())
    started = time.monotonic()
    try:
        with urlopen(source['links']['self'], timeout=30) as response, (out/'pdf.zip.partial').open('xb') as f:
            for chunk in iter(lambda:response.read(1024**2), b''):
                if n+len(chunk)>size or time.monotonic()-started>600:
                    raise RuntimeError('Acquisition cap exceeded')
                f.write(chunk); n+=len(chunk); sha.update(chunk); md5.update(chunk)
        assert n==size and 'md5:'+md5.hexdigest()==source['checksum']
        (out/'pdf.zip.partial').rename(out/'pdf.zip')
        receipt['status']='VERIFIED'
    finally:
        receipt.update(bytes=n, sha256=sha.hexdigest(), md5=md5.hexdigest(),
                       cumulative_retained_source_bytes=3743173359+n+len(meta))
        (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
        print(json.dumps(receipt,indent=2),flush=True)
    with zipfile.ZipFile(out/'pdf.zip') as z:
        inventory = [dict(name=i.filename, bytes=i.file_size,
                          compressed_bytes=i.compress_size, crc32=i.CRC)
                     for i in z.infolist()]
    dest = ROOT/'data/derived/gw-mdr-v1'
    dest.mkdir(parents=True, exist_ok=True)
    (dest/'inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
    print('Members:',len(inventory),'Uncompressed bytes:',sum(i['bytes'] for i in inventory))
    print('Names:', [i['name'] for i in inventory[:20]])


if __name__=='__main__':
    main()
