"""Fetch pinned independent radial-solver source with blob and SHA-256 checks."""
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import Request,urlopen


def main():
    commit='c21fd88704aec780543a7af3b98c9d6b5b0b4f2e'
    parent=Path('data/raw/direct-wave-gsn-code-gate-v1')
    receipts=json.loads((parent/'receipts.json').read_text())
    for row in receipts:
        assert hashlib.sha256((parent/row['name']).read_bytes()).hexdigest()==row['sha256']
    tree=json.loads((parent/'tree.json').read_text())
    assert not tree['truncated']
    selected=[r for r in tree['tree'] if r['type']=='blob' and
              (r['path'].startswith('src/') or r['path'] in ('Project.toml','LICENSE','README.md'))]
    assert len(selected)<50 and sum(r['size'] for r in selected)<5_000_000
    out=Path('data/raw/direct-wave-gsn-runtime-v1')
    out.mkdir(exist_ok=False)
    rows=[]
    for entry in selected:
        name=entry['path']
        assert '..' not in Path(name).parts and not Path(name).is_absolute()
        url=f'https://raw.githubusercontent.com/ricokaloklo/GeneralizedSasakiNakamura.jl/{commit}/{name}'
        with urlopen(Request(url,headers={'User-Agent':'local-reproducible-research'}),timeout=30) as response:
            body=response.read(2_000_001)
            assert len(body)<=2_000_000 and response.status==200
        assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==entry['sha']
        path=out/'package'/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(body)
        rows.append(dict(path=str(path),url=url,bytes=len(body),git_blob=entry['sha'],
                         sha256=hashlib.sha256(body).hexdigest(),utc=datetime.now(timezone.utc).isoformat()))
        (out/'receipts.json').write_text(json.dumps(dict(commit=commit,rows=rows,
            acquisition_complete=len(rows)==len(selected),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
    print(json.dumps(dict(files=len(rows),bytes=sum(r['bytes'] for r in rows),commit=commit)))


if __name__=='__main__':
    main()
