"""Record public CyVerse browser metadata; no authentication or CAPTCHA bypass."""
import hashlib
import json
from pathlib import Path
import urllib.parse
import urllib.request


def main():
    out = Path('data/raw/eht-release-inventory-v1')
    out.mkdir(exist_ok=False)
    base = 'https://datacommons.cyverse.org'
    path = '/iplant/home/ckc/EHTC_M87-2018+2021_Jul2026'
    receipts = []
    requests = [
        ('browser.js', base + '/static/sra/js/landingpage.7fb4962d94bb.js'),
        ('routing.js', base + '/static/djng/js/django-angular.min.bd0bed236ce6.js'),
    ]
    for name, action, suffix in [
        ('inventory.json', 'api_list_item', ''),
        ('readme-stat.json', 'api_stat', '/README.md'),
        ('readme-preview.json', 'api_preview_file', '/README.md'),
    ]:
        query = urllib.parse.urlencode(dict(djng_url_name=action,
                                           djng_url_kwarg_path=path + suffix))
        requests.append((name, base + '/angular/reverse/?' + query))
    for name, url in requests:
        row = dict(name=name, url=url)
        try:
            req = urllib.request.Request(url, headers={'X-Requested-With': 'XMLHttpRequest'})
            with urllib.request.urlopen(req, timeout=30) as response:
                data = response.read(2000001)
                row.update(status=response.status, final_url=response.url,
                           content_type=response.headers.get('Content-Type'))
            if len(data) > 2000000:
                raise ValueError('Metadata size cap exceeded')
            (out / name).write_bytes(data)
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if name.endswith('.json'):
                parsed = json.loads(data)
                print(json.dumps(parsed)[:18000], flush=True)
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out / 'receipts.json').write_text(json.dumps(dict(
            sources=receipts, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        ), indent=2) + '\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
