"""Small versioned source capsule; downloaded Python is read, never executed."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/gw-prior-v1'


def main():
    if RAW.exists():
        raise RuntimeError('Immutable source capsule exists')
    if shutil.disk_usage(ROOT).free < 100*1024**3+1024**2:
        raise RuntimeError('Disk floor')
    RAW.mkdir(parents=True)
    rows = []
    for name, path in [('gw_prior.py','gw/prior.py'), ('cosmology.py','gw/cosmology.py'),
                       ('analytical.py','core/prior/analytical.py')]:
        url = 'https://raw.githubusercontent.com/bilby-dev/bilby/v2.6.0/bilby/'+path
        limit = 1024**2-sum(r['bytes'] for r in rows)
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(limit+1)
            resolved = response.url
        if len(data)>limit:
            raise RuntimeError('Source cap exceeded')
        (RAW/name).write_bytes(data)
        rows.append(dict(file=name,url=url,resolved_url=resolved,bytes=len(data),
            sha256=hashlib.sha256(data).hexdigest(),utc=datetime.now(timezone.utc).isoformat()))
        (RAW/'receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(name,len(data),flush=True)


if __name__=='__main__':
    main()
