"""Pinned wheels from PyPI, bounded and hashed before offline installation."""
import hashlib
import json
from pathlib import Path
import shutil
import urllib.request
from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw/gw-prior-runtime-v1'
PINS={'bilby':'2.6.0','numpy':'2.2.6','bilby.cython':'0.5.3','dynesty':'2.1.5',
      'emcee':'3.1.6','corner':'2.2.3','dill':'0.3.9','pandas':'2.2.3',
      'pytz':'2025.2','tzdata':'2025.2','attrs':'25.3.0'}


def main():
    if RAW.exists():
        raise RuntimeError('Existing capsule: inspect instead of retry')
    RAW.mkdir(parents=True)
    rows=[]
    tags=list(sys_tags())
    def fetch(url,name,size=None,sha=None):
        used=sum(r['bytes'] for r in rows)
        limit=64*1024**2-used
        if size is not None and size>limit:
            raise RuntimeError('Budget gate')
        if shutil.disk_usage(ROOT).free<100*1024**3+3*64*1024**2:
            raise RuntimeError('Disk floor')
        with urllib.request.urlopen(url,timeout=60) as response:
            data=response.read((size if size is not None else min(limit,1024**2))+1)
        if len(data)>limit or (size is not None and len(data)!=size):
            raise RuntimeError('Payload size gate')
        actual=hashlib.sha256(data).hexdigest()
        if sha and actual!=sha:
            raise ValueError('Publisher SHA256 mismatch')
        (RAW/name).write_bytes(data)
        rows.append(dict(file=name,url=url,bytes=len(data),sha256=actual,publisher_sha256=sha))
        (RAW/'receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
        return data
    for package,version in PINS.items():
        data=fetch(f'https://pypi.org/pypi/{package}/{version}/json',f'{package}.json')
        meta=json.loads(data)
        choices=[]
        for f in meta['urls']:
            if f['packagetype']!='bdist_wheel' or f['yanked']:
                continue
            supported=parse_wheel_filename(f['filename'])[-1].intersection(tags)
            if supported:
                choices.append((min(tags.index(t) for t in supported),f))
        _,file=min(choices,key=lambda p:p[0])
        fetch(file['url'],file['filename'],file['size'],file['digests']['sha256'])
        print(package,version,file['size'],flush=True)
    print('TOTAL_BYTES',sum(r['bytes'] for r in rows),flush=True)


if __name__=='__main__':
    main()
