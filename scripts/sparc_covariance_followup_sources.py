"""Acquire versioned ancillary code and primary prior reference without execution."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/sparc-covariance-followup-v1'
    out.mkdir(exist_ok=False)
    rows = []
    sources = [('chase-abstract.html','https://arxiv.org/abs/2511.23106v2'),
               ('fit_nfw_iso.py','https://arxiv.org/src/2511.23106v2/anc/fit_nfw_iso.py'),
               ('chase.pdf','https://arxiv.org/pdf/2511.23106v2'),
               ('dutton.html','https://arxiv.org/html/1402.7073v2')]
    for name,url in sources:
        row = dict(name=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=45) as response:
                data = response.read(16*1024**2+1)
                row.update(status=response.status,final_url=response.url,
                           content_type=response.headers.get('Content-Type'))
            if len(data)>16*1024**2:
                raise ValueError('16MiB cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF'):
                raise ValueError('Not a PDF')
            if name.endswith('.py'):
                import ast
                ast.parse(data.decode())
            (out/name).write_bytes(data)
            row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            row['error'] = repr(error)
        rows.append(row)
        (out/'receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
