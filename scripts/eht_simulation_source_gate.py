"""Bounded metadata acquisition; no bulk GRMHD snapshots or author contact."""
import hashlib
import json
from pathlib import Path
import urllib.request
from bs4 import BeautifulSoup

out=Path('data/raw/eht-simulation-source-gate-v1')
out.mkdir(exist_ok=False)
sources=[
    ('illinois.html','https://thz.astro.illinois.edu/v3_grmhd.html'),
    ('resources.html','https://thz.astro.illinois.edu/resources.html'),
    ('mad094.json','https://thz.astro.illinois.edu/fetch_files_v3_grmhd.php?flux=MAD&spin=%2B0.94'),
    ('maps-record.json','https://zenodo.org/api/records/13912497'),
    ('cooling2026.html','https://academic.oup.com/mnras/article/550/1/stag1149/8710003'),
]
receipts=[]
for name,url in sources:
    row=dict(name=name,url=url)
    try:
        with urllib.request.urlopen(url,timeout=35) as response:
            payload=response.read(12000001)
            row.update(status=response.status,final_url=response.url)
        assert len(payload)<=12000000
        (out/name).write_bytes(payload)
        row.update(bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest())
        if name.endswith('.html'):
            text=BeautifulSoup(payload,'html.parser').get_text(' ',strip=True)
            (out/(name+'.txt')).write_text(text)
        if name=='mad094.json':
            records=json.loads(payload)
            print('Inventory count',len(records),'examples',records[:3],flush=True)
        if name=='maps-record.json':
            record=json.loads(payload)
            print('Maps title',record['metadata']['title'],'file count',len(record['files']),flush=True)
    except Exception as error:
        row['error']=str(error)
    receipts.append(row)
    (out/'receipts.json').write_text(json.dumps(dict(sources=receipts,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
    print(json.dumps(row),flush=True)
