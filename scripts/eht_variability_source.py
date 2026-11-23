"""Pin primary release paper HTML for calibration and variability qualification."""
import hashlib
import json
from pathlib import Path
import urllib.request
from bs4 import BeautifulSoup

out=Path('data/raw/eht-variability-source-v1')
out.mkdir(exist_ok=False)
url='https://arxiv.org/html/2509.24593v1'
with urllib.request.urlopen(url,timeout=35) as response:
    data=response.read(10000001)
    final=response.url
assert len(data)<10000000
(out/'paper.html').write_bytes(data)
soup=BeautifulSoup(data,'html.parser')
(out/'paper.txt').write_text(soup.get_text(' ',strip=True))
sections=[]
for section in soup.find_all('section'):
    heading=section.find(['h2','h3','h4','h5'])
    if heading:
        sections.append(dict(id=section.get('id'),heading=heading.get_text(' ',strip=True),
                             text=section.get_text(' ',strip=True)))
(out/'sections.json').write_text(json.dumps(sections,indent=2)+'\n')
(out/'receipt.json').write_text(json.dumps(dict(url=url,final_url=final,bytes=len(data),
    sha256=hashlib.sha256(data).hexdigest(),runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
print([(s['id'],s['heading']) for s in sections])
