"""Bounded acquisition of author methods; downloaded code is never executed."""
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import urllib.request
from urllib.parse import urljoin


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self,tag,attrs):
        if tag == 'a':
            href = dict(attrs).get('href')
            if href:
                self.links.append(href)


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/sparc-covariance-sources-v1'
    out.mkdir(exist_ok=False)
    sources = [('posti.html','https://lposti.github.io/MLPages/gaussian_processes/2022/11/02/gp_rotcurves.html'),
               ('chase.html','https://academic.oup.com/mnras/article/549/3/stag981/8691590'),
               ('chase-minimal.html','https://oup.silverchair-cdn.com/article-minimal/8691590')]
    receipts = []
    for name,url in sources:
        row = dict(name=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                data = response.read(8*1024**2+1)
                row.update(status=response.status,final_url=response.url,
                           content_type=response.headers.get('Content-Type'))
            if len(data)>8*1024**2:
                raise ValueError('Response exceeds8MiB cap')
            (out/name).write_bytes(data)
            row.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
            parser = Links()
            parser.feed(data.decode('utf-8'))
            row['candidate_links'] = sorted(set(urljoin(row['final_url'],x) for x in parser.links
                if any(key in x.lower() for key in ('supp','ipynb','.zip','github.com','stag981'))))
        except Exception as error:
            row['error'] = repr(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
