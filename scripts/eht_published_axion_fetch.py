"""Pin author analysis and numerical inputs without executing notebooks."""
import hashlib
import json
from pathlib import Path
import urllib.request

repo='XueXiao-Physics/Axion_EHT_2021'
commit='6eea903c704db53110ed426be5b18c02f2e9533d'
out=Path('data/raw/eht-published-axion-v1')
out.mkdir(exist_ok=False)
url=f'https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1'
with urllib.request.urlopen(url,timeout=30) as response:
    payload=response.read(2000001)
assert len(payload)<=2000000
tree=json.loads(payload)
assert not tree['truncated']
(out/'tree.json').write_bytes(payload)
files=[r for r in tree['tree'] if r['type']=='blob' and
       (Path(r['path']).suffix in ('.csv','.npy','.md','.ipynb') or r['path']=='LICENSE')]
assert sum(f['size'] for f in files)<2500000
receipts=[]
for f in files:
    row=dict(path=f['path'],git_blob=f['sha'])
    try:
        path=out/f['path']
        assert '..' not in Path(f['path']).parts
        url=f'https://raw.githubusercontent.com/{repo}/{commit}/{f["path"]}'
        with urllib.request.urlopen(url,timeout=30) as response:
            data=response.read(f['size']+1)
        assert len(data)==f['size']
        assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==f['sha']
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
        row.update(url=url,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        if path.suffix=='.ipynb':
            nb=json.loads(data)
            cells=[dict(index=i,type=c['cell_type'],source=''.join(c['source']))
                   for i,c in enumerate(nb['cells'])]
            path.with_suffix('.cells.json').write_text(json.dumps(cells,indent=2)+'\n')
    except Exception as error:
        row['error']=str(error)
    receipts.append(row)
    (out/'receipts.json').write_text(json.dumps(dict(repo=repo,commit=commit,files=receipts,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
    print(json.dumps(row),flush=True)
