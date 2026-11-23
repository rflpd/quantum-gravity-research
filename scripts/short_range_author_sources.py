"""Bounded public accepted-manuscript and author-thesis acquisition."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out=Path('data/raw/short-range-author-sources-v1')
    out.mkdir(exist_ok=False)
    rows=[]
    for name,url,cap in (
        ('accepted','https://link.aps.org/accepted/10.1103/PhysRevLett.124.101101',4_000_000),
        ('lee-thesis','https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download',20_000_000),
    ):
        row=dict(name=name,url=url,cap_bytes=cap,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=45) as response:
                data=response.read(cap+1)
                assert len(data)<=cap and data.startswith(b'%PDF-')
                (out/(name+'.pdf')).write_bytes(data)
                row.update(status=response.status,final_url=response.url,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
            subprocess.run(['pdftotext','-layout',str(out/(name+'.pdf')),str(out/(name+'.txt'))],check=True)
            row['text_sha256']=hashlib.sha256((out/(name+'.txt')).read_bytes()).hexdigest()
        except Exception as error:
            row['error']=str(error)
        rows.append(row)
    result=dict(sources=rows,runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'receipts.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
