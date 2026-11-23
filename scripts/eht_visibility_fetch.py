"""Fetch small public UVFITS products with publisher checksum verification."""
import hashlib
import json
from pathlib import Path
import urllib.parse
import urllib.request
from astropy.io import fits


def main():
    out = Path('data/raw/eht-visibilities-v1')
    out.mkdir(exist_ok=False)
    files = json.loads(Path('data/raw/eht-release-tree-v1/receipts.json').read_text())['files']
    assert len(files) == 8
    assert sum(f['file-size'] for f in files) < 15000000
    receipts = []
    for index, item in enumerate(files):
        row = dict(path=item['path'], name=f'{index:02d}.uvfits')
        try:
            base = 'https://datacommons.cyverse.org/angular/reverse/?'
            stat_url = base + urllib.parse.urlencode(dict(djng_url_name='api_stat',
                                                          djng_url_kwarg_path=item['path']))
            with urllib.request.urlopen(stat_url, timeout=30) as response:
                stat = json.load(response)
            (out/f'{index:02d}-stat.json').write_text(json.dumps(stat, indent=2)+'\n')
            url = base + urllib.parse.urlencode(dict(djng_url_name='download',
                                                     djng_url_kwarg_path=item['path']))
            row['url'] = url
            with urllib.request.urlopen(url, timeout=45) as response:
                data = response.read(3000001)
                row.update(final_url=response.url, status=response.status)
            assert len(data) == item['file-size'] == stat['file-size']
            assert data.startswith(b'SIMPLE  =')
            assert hashlib.md5(data).hexdigest() == stat['md5']
            (out/row['name']).write_bytes(data)
            row.update(bytes=len(data), md5=stat['md5'], sha256=hashlib.sha256(data).hexdigest(),
                       publisher_checksum_verified=True)
            with fits.open(out/row['name']) as hdus:
                hdus.verify('exception')
                row['hdus'] = [dict(name=h.name, shape=getattr(h.data, 'shape', None)) for h in hdus]
                h = hdus[0]
                row['header'] = {k: h.header[k] for k in h.header if k.startswith(
                    ('CTYPE', 'CRVAL', 'CDELT', 'CRPIX', 'PTYPE', 'PSCAL', 'PZERO', 'GCOUNT', 'DATE-OBS', 'OBJECT'))}
                row['parameter_names'] = h.data.parnames
            print(json.dumps(row), flush=True)
        except Exception as error:
            row['error'] = str(error)
            print(json.dumps(row), flush=True)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(sources=receipts,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')


if __name__ == '__main__':
    main()
