"""Pin and archive author notebook without importing or executing cells."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    revision = 'ccbe780606aa12bc996ea9c039b017a396d47d29'
    out = Path(__file__).resolve().parents[1]/'data/raw/sparc-posti-notebook-v1'
    out.mkdir(exist_ok=False)
    sources = [('commit.json',f'https://api.github.com/repos/lposti/MLPages/commits/{revision}'),
               ('notebook.ipynb',f'https://raw.githubusercontent.com/lposti/MLPages/{revision}/_notebooks/2022-11-02-gp_rotcurves.ipynb')]
    receipts = []
    for name,url in sources:
        row = dict(name=name,url=url,revision=revision,utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                payload = response.read(8*1024**2+1)
                row.update(status=response.status,final_url=response.url)
            if len(payload)>8*1024**2:
                raise ValueError('Payload exceeds8MiB')
            parsed = json.loads(payload)
            if name=='notebook.ipynb':
                assert parsed['nbformat']==4 and isinstance(parsed['cells'],list)
            else:
                assert parsed['sha']==revision
            (out/name).write_bytes(payload)
            row.update(bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = repr(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
