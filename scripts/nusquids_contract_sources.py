"""Pin the public decoherence example as text; never execute upstream code."""
import datetime
import hashlib
import json
from pathlib import Path
import urllib.request

COMMIT = '104914da5a25cb0d1548d19dd9f3161c693ce153'


def main():
    out = Path('data/raw/nusquids-contract-v1')
    out.mkdir(exist_ok=False)
    rows = []
    urls = [('tree.json', f'https://api.github.com/repos/arguelles/nuSQuIDS/git/trees/{COMMIT}?recursive=1')]
    urls += [(name, f'https://raw.githubusercontent.com/arguelles/nuSQuIDS/{COMMIT}/examples/Decoherence/{name}')
             for name in ['main.cpp', 'nuSQUIDSDecoh.cpp', 'nuSQUIDSDecoh.h']]
    for name, url in urls:
        row = dict(name=name, url=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                body = response.read(1_000_001)
                if len(body)>1_000_000:
                    raise ValueError('Source exceeds cap')
                if name=='tree.json':
                    tree = json.loads(body)
                    if tree['truncated'] or tree['sha']!=COMMIT:
                        raise ValueError('Incomplete or mismatched tree')
                else:
                    entry = next(x for x in tree['tree'] if x['path']=='examples/Decoherence/'+name)
                    blob = hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
                    if blob!=entry['sha']:
                        raise ValueError('Git blob mismatch')
                    row['git_blob'] = blob
                (out/name).write_bytes(body)
                row.update(status=response.status, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        print(json.dumps(row), flush=True)
    (out/'receipts.json').write_text(json.dumps(dict(commit=COMMIT, sources=rows,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')


if __name__ == '__main__':
    main()
