"""Pinned primary prior-art and candidate model sources; no empirical fit."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out=Path('data/raw/neutrino-identifiability-v1')
    out.mkdir(exist_ok=False)
    rows=[]
    for name,url in [
        ('orca2019.pdf','https://ecap.nat.fau.de/wp-content/uploads/2019/02/2019-02_MaxFahn_RP_KM3NeT.pdf'),
        ('wavepacket2022v2.pdf','https://arxiv.org/pdf/2208.03736v2'),
        ('spacetime2026v3.pdf','https://arxiv.org/pdf/2503.13061v3')]:
        row=dict(name=name,url=url)
        try:
            with urllib.request.urlopen(url,timeout=40) as response:
                payload=response.read(8000001)
            assert len(payload)<=8000000 and payload.startswith(b'%PDF-')
            (out/name).write_bytes(payload)
            subprocess.run(['pdftotext','-layout',str(out/name),str(out/(name+'.txt'))],check=True)
            row.update(bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest(),
                       text_sha256=hashlib.sha256((out/(name+'.txt')).read_bytes()).hexdigest())
        except Exception as error:
            row['error']=str(error)
        rows.append(row)
        print(json.dumps(row),flush=True)
        (out/'receipts.json').write_text(json.dumps(dict(sources=rows,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')


if __name__=='__main__':
    main()
