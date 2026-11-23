"""Bounded traversal of the release's ordinary public metadata interface."""
import hashlib
import json
from pathlib import Path
import urllib.parse
import urllib.request


def main():
    out = Path('data/raw/eht-release-tree-v1')
    out.mkdir(exist_ok=False)
    root = '/iplant/home/ckc/EHTC_M87-2018+2021_Jul2026'
    queue = [('api_list_item', root + '/2018'),
             ('api_list_item', root + '/2021'),
             ('api_preview_file', root + '/INVENTORY.txt')]
    receipts, files = [], []
    for index, (action, path) in enumerate(queue):
        if index >= 20:
            raise RuntimeError('Traversal cap reached')
        assert path.startswith(root + '/')
        query = urllib.parse.urlencode(dict(djng_url_name=action, djng_url_kwarg_path=path))
        url = 'https://datacommons.cyverse.org/angular/reverse/?' + query
        row = dict(url=url, path=path, action=action)
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(2000001)
                row.update(status=response.status, final_url=response.url)
            if len(data) > 2000000:
                raise ValueError('Size cap')
            name = f'{index:02d}.json' if action == 'api_list_item' else f'{index:02d}.txt'
            (out/name).write_bytes(data)
            row.update(name=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if action == 'api_list_item':
                obj = json.loads(data)
                assert obj['total'] == len(obj['folders']) + len(obj['files']), 'Pagination required'
                files.extend(obj['files'])
                queue.extend(('api_list_item', d['path']) for d in obj['folders'])
            print(data.decode(), flush=True)
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(sources=receipts, files=files,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
    preview = Path('data/raw/eht-release-inventory-v1/readme-preview.json').read_bytes()
    stat = json.loads(Path('data/raw/eht-release-inventory-v1/readme-stat.json').read_text())
    assert len(preview) == stat['file-size']
    assert hashlib.md5(preview).hexdigest() == stat['md5']
    (out/'README.verified.md').write_bytes(preview)
    print('README byte count and publisher MD5 verified', flush=True)


if __name__ == '__main__':
    main()
