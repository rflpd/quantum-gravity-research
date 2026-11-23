"""Acquire a pinned small source package without installing into existing environments."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


def main():
    commit = '58dac1d06edaeb6774d8e0775ead2b34bae573e1'
    out = Path('data/raw/direct-wave-kerrgeopy-runtime-v1')
    out.mkdir(exist_ok=False)
    receipts = []
    def fetch(name,url):
        with urlopen(Request(url,headers={'User-Agent':'local-reproducible-research'}),timeout=30) as response:
            body = response.read(2_000_001)
            assert len(body)<=2_000_000
            row = dict(path=name,url=url,status=response.status,bytes=len(body),
                utc=datetime.now(timezone.utc).isoformat(),sha256=hashlib.sha256(body).hexdigest())
        target = out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(body)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(commit=commit,receipts=receipts,
            script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
        return body
    tree = json.loads(fetch('tree.json',f'https://api.github.com/repos/BlackHolePerturbationToolkit/KerrGeoPy/git/trees/{commit}?recursive=1'))
    assert not tree['truncated']
    selected = [r for r in tree['tree'] if r['type']=='blob' and
                ((r['path'].startswith('kerrgeopy/') and r['path'].endswith('.py'))
                 or r['path'] in ('setup.py','setup.cfg','requirements.txt','LICENSE'))]
    assert len(selected)<=30 and sum(r['size'] for r in selected)<2_000_000
    for row in selected:
        path = Path(row['path'])
        assert not path.is_absolute() and '..' not in path.parts
        body = fetch('package/'+str(path),f'https://raw.githubusercontent.com/BlackHolePerturbationToolkit/KerrGeoPy/{commit}/{path}')
        assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==row['sha']
    print(json.dumps(dict(commit=commit,files=len(selected),bytes=sum(r['bytes'] for r in receipts))))


if __name__=='__main__':
    main()
