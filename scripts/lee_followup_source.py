"""Pin one primary rotational-noise lead and inventory existing group links."""
import datetime
import hashlib
import json
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup


def main():
    out = Path('data/raw/lee-followup-v1')
    out.mkdir(exist_ok=False)
    group = Path('data/raw/short-range-response-v1/group.html')
    payload = group.read_bytes()
    soup = BeautifulSoup(payload, 'html.parser')
    links = [dict(text=a.get_text(' ', strip=True), href=a['href'])
             for a in soup.select('a[href]')]
    result = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  group_sha256=hashlib.sha256(payload).hexdigest(), group_links=links)
    url = 'https://arxiv.org/html/2402.13057v2'
    source = dict(url=url, cap_bytes=2_000_000)
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            body = response.read(2_000_001)
            if len(body) > 2_000_000:
                raise ValueError('Source exceeds cap')
            if b'2402.13057' not in body:
                raise ValueError('Unexpected source content')
            (out / 'rotational-csl-v2.html').write_bytes(body)
            source.update(status=response.status, bytes=len(body),
                          sha256=hashlib.sha256(body).hexdigest())
    except Exception as error:
        source['error'] = str(error)
    result.update(source=source, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out / 'receipt.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(source))


if __name__ == '__main__':
    main()
