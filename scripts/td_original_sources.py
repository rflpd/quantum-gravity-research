"""Bounded pinned original-model source capture, not data acquisition."""
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/td-original-sources-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for name,url in (
        ('td2016', 'https://arxiv.org/pdf/1509.08705v2'),
        ('least2017', 'https://arxiv.org/pdf/1706.01856v1'),
    ):
        row = dict(name=name,url=url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                payload = response.read(3_000_001)
                assert len(payload)<=3_000_000 and payload.startswith(b'%PDF-')
                (out/(name+'.pdf')).write_bytes(payload)
                row.update(status=response.status,bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
            subprocess.run(['pdftotext','-layout',str(out/(name+'.pdf')),str(out/(name+'.txt'))],check=True)
            row['text_sha256']=hashlib.sha256((out/(name+'.txt')).read_bytes()).hexdigest()
        except Exception as error:
            row['error']=str(error)
        rows.append(row)
    result=dict(runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sources=rows)
    (out/'receipts.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
