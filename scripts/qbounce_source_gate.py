"""Bounded primary-source acquisition; successful HTML is not experimental data."""
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])


def main():
    out = ROOT/'data/raw/qbounce-source-gate-v1'
    out.mkdir(exist_ok=False)
    receipts = []

    def fetch(name, url):
        item = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        payload = b''
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                payload = response.read(25*1024**2+1)
                item.update(status=response.status, final_url=response.url,
                            content_type=response.headers.get('Content-Type'))
            if len(payload) > 25*1024**2:
                raise ValueError('Size cap exceeded')
            (out/name).write_bytes(payload)
            item.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out/'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        print(json.dumps(item), flush=True)
        return payload

    fetch('2023_paper.html', 'https://arxiv.org/html/2301.08583v1')
    base = 'https://repositum.tuwien.at/handle/20.500.12708/228705?mode=full'
    payload = fetch('2026_thesis_record.html', base)
    parser = Links()
    parser.feed(payload.decode('utf-8'))
    pdfs = sorted(set(urllib.parse.urljoin(base, link) for link in parser.links
                      if 'bitstream' in link and '.pdf' in link.lower()))
    if len(pdfs) == 1:
        fetch('2026_thesis.pdf', pdfs[0])
    else:
        print(json.dumps(dict(pdf_candidates=pdfs)), flush=True)
    fetch('ill_record.html', 'https://doi.ill.fr/10.5291/ILL-DATA.3-14-412')


if __name__ == '__main__':
    main()
