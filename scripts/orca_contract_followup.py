"""Bounded current-reader snapshot and original ORCA decoherence methods."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out=Path('data/raw/orca-contract-followup-v1')
    out.mkdir(exist_ok=False)
    sources=[
        ('tree.json','https://api.github.com/repos/KM3NeT/KM3OpenOsc.jl/git/trees/461bd1d2655443caf29264646fc0a4a36c24b82e?recursive=1',500000),
        ('decoherence.pdf','https://arxiv.org/pdf/2410.01388v2',8000000),
    ]
    rows=[]
    for name,url,cap in sources:
        try:
            with urllib.request.urlopen(url,timeout=40) as response:
                payload=response.read(cap+1)
            assert len(payload)<=cap
            if name.endswith('.pdf'):
                assert payload.startswith(b'%PDF-')
            else:
                json.loads(payload)
            (out/name).write_bytes(payload)
            rows.append(dict(name=name,url=url,bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
            if name.endswith('.pdf'):
                subprocess.run(['pdftotext','-layout',str(out/name),str(out/(name+'.txt'))],check=True)
        except Exception as error:
            rows.append(dict(name=name,url=url,error=str(error)))
    tree=json.loads((out/'tree.json').read_text())
    assert not tree.get('truncated')
    import base64
    for entry in tree['tree']:
        if entry['path'] not in ['src/root/osc_opendata.jl','README.md']:
            continue
        url='https://api.github.com/repos/KM3NeT/KM3OpenOsc.jl/git/blobs/'+entry['sha']
        with urllib.request.urlopen(url,timeout=30) as response:
            metadata=response.read(200001)
        assert len(metadata)<=200000
        blob=json.loads(metadata)
        assert blob['encoding']=='base64'
        payload=base64.b64decode(blob['content'])
        assert hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()==entry['sha']
        name=Path(entry['path']).name
        (out/name).write_bytes(payload)
        rows.append(dict(name=name,url=url,git_blob=entry['sha'],sha256=hashlib.sha256(payload).hexdigest(),bytes=len(payload)))
    report=dict(sources=rows,runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        access_note='CERN release review PDF web request403; not retried or bypassed')
    (out/'receipts.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
