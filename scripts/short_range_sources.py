"""Pin bounded primary experiment and group-page sources for a response gate."""
import hashlib
import json
import datetime
from pathlib import Path
import subprocess
import urllib.request


def main():
    out=Path('data/raw/short-range-response-v1')
    out.mkdir(exist_ok=False)
    rows=[]
    for name,url in (
        ('lee2020.pdf','https://arxiv.org/pdf/2002.11761v1'),
        ('group.html','https://www.npl.washington.edu/eotwash/inverse-square-law'),
    ):
        row=dict(name=name,url=url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                payload=response.read(4_000_001)
                assert len(payload)<=4_000_000
                if name.endswith('.pdf'):
                    assert payload.startswith(b'%PDF-')
                (out/name).write_bytes(payload)
                row.update(status=response.status,bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
            if name.endswith('.pdf'):
                subprocess.run(['pdftotext','-layout',str(out/name),str(out/(name+'.txt'))],check=True)
        except Exception as error:
            row['error']=str(error)
        rows.append(row)
    result=dict(sources=rows,runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'receipts.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
