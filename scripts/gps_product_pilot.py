"""Acquire one author-example day; inspect headers without fitting measurements."""
from datetime import datetime, timezone
import gzip
import hashlib
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import urllib.request


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.hrefs.append(dict(attrs).get('href', ''))


def fetch(url, cap):
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read(cap+1)
        if len(data) > cap:
            raise ValueError('download size cap exceeded')
        return data, response.status


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/raw/gps-product-pilot-v1'
    out.mkdir(exist_ok=False)
    base = 'https://sideshow.jpl.nasa.gov/pub/jpligsac/2300/'
    listing, status = fetch(base, 2*1024**2)
    (out/'index.html').write_bytes(listing)
    records = [{'name': 'index.html', 'url': base, 'status': status, 'bytes': len(listing),
                'sha256': hashlib.sha256(listing).hexdigest(), 'utc': datetime.now(timezone.utc).isoformat()}]
    (out/'receipt.json').write_text(json.dumps(records, indent=2)+'\n')
    parser = Links()
    parser.feed(listing.decode())
    names = ['JPL0OPSFIN_20240350000_01D_30S_CLK.CLK.gz',
             'JPL0OPSFIN_20240350000_01D_05M_ORB.SP3.gz']
    assert all(n in parser.hrefs for n in names)
    for name in names:
        data, status = fetch(base+name, 16*1024**2)
        # Read to EOF under cap: gzip CRC check, without fitting or parsing biases.
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            plain = stream.read(128*1024**2+1)
        if len(plain)>128*1024**2:
            raise ValueError('decompressed size cap exceeded')
        (out/name).write_bytes(data)
        row = {'name': name, 'url': base+name, 'status': status, 'bytes': len(data),
               'sha256': hashlib.sha256(data).hexdigest(), 'decompressed_bytes': len(plain),
               'decompressed_sha256': hashlib.sha256(plain).hexdigest(),
               'utc': datetime.now(timezone.utc).isoformat()}
        lines = plain.decode('ascii').splitlines()
        if 'CLK.CLK' in name:
            end = next(i for i, line in enumerate(lines) if 'END OF HEADER' in line)
            row['header'] = lines[:end+1]
            counts = {}
            for line in lines[end+1:]:
                fields = line.split()
                if fields and fields[0] == 'AS':
                    counts[fields[1]] = counts.get(fields[1], 0)+1
            row['satellite_record_counts'] = counts
        else:
            end = next(i for i, line in enumerate(lines) if line.startswith('*'))
            row['header'] = lines[:end]
            row['epoch_count'] = sum(line.startswith('*') for line in lines)
        records.append(row)
        (out/'receipt.json').write_text(json.dumps(records, indent=2)+'\n')
        print(json.dumps(row, indent=2), flush=True)


if __name__ == '__main__':
    main()
