"""Pin public manuscripts behind candidate simulation sources."""
import hashlib
import json
from pathlib import Path
import urllib.request
from bs4 import BeautifulSoup

out=Path('data/raw/eht-simulation-papers-v1')
out.mkdir(exist_ok=False)
receipts=[]
for name,url in [('cooling','https://arxiv.org/html/2606.16818v1'),
                 ('survey','https://arxiv.org/html/2411.12647v1')]:
    row=dict(name=name,url=url)
    try:
        with urllib.request.urlopen(url,timeout=35) as r:
            data=r.read(12000001)
            row.update(status=r.status,final_url=r.url)
        assert len(data)<=12000000
        (out/(name+'.html')).write_bytes(data)
        soup=BeautifulSoup(data,'html.parser')
        (out/(name+'.txt')).write_text(soup.get_text(' ',strip=True))
        paragraphs=[p.get_text(' ',strip=True) for p in soup.find_all('p')]
        chosen=[p for p in paragraphs if any(w in p.lower() for w in
                    ['cadence','snapshot','availability','request','public','dump'])]
        (out/(name+'-selected.json')).write_text(json.dumps(chosen,indent=2)+'\n')
        row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
        print(name,'\n'+'\n'.join(chosen)[:18000],flush=True)
    except Exception as error:
        row['error']=str(error)
    receipts.append(row)
    (out/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
    print(json.dumps(row),flush=True)
