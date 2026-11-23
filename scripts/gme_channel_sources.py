"""Bounded static acquisition of a channel-inference paper and author artifacts."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/raw/gme-channel-sources-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    remaining = 12*1024**2

    def fetch(name, url, kind, cap=3*1024**2):
        nonlocal remaining
        receipt = dict(name=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            limit = min(cap,remaining)
            if limit <= 0:
                raise ValueError('Total acquisition budget exhausted')
            req = urllib.request.Request(url,headers={'User-Agent':'local-research-source-audit/1.0'})
            with urllib.request.urlopen(req,timeout=30) as response:
                raw = response.read(limit+1)
                receipt.update(status=response.status,final_url=response.url)
            remaining -= len(raw)
            if len(raw)>limit:
                raise ValueError('Size limit exceeded')
            if kind=='pdf' and not raw.startswith(b'%PDF-'):
                raise ValueError('Not a PDF')
            parsed = json.loads(raw) if kind=='json' else None
            (out/name).write_bytes(raw)
            receipt.update(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
            return parsed
        except Exception as error:
            receipt['error']=repr(error)
            return None
        finally:
            receipts.append(receipt)
            (out/'receipts.json').write_text(json.dumps(dict(runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                budget_bytes=12*1024**2,remaining_bytes=remaining,receipts=receipts),indent=2)+'\n')
            print(json.dumps(receipt),flush=True)

    commit = fetch('commit.json','https://api.github.com/repos/mplavala/GME-from-Schroedinger/commits/main','json',1024**2)
    if commit is not None:
        sha = commit['sha']
        assert len(sha)==40 and all(c in '0123456789abcdef' for c in sha)
        for name in ('README.md','LICENSE','completely-positive-time-evolution.ipynb','positive-time-evolution.ipynb','state_list-N-1000.npy'):
            fetch(name,'https://raw.githubusercontent.com/mplavala/GME-from-Schroedinger/'+sha+'/'+name,
                  'json' if name.endswith('.ipynb') else 'raw')
    fetch('published.pdf','https://journals.aps.org/prd/pdf/10.1103/87dc-qt73','pdf')
    fetch('arxiv-v4.pdf','https://arxiv.org/pdf/2508.03052v4','pdf')


if __name__=='__main__':
    main()
