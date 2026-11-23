"""Bounded primary-source acquisition for an EHT polarization feasibility gate."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/eht-axion-source-gate-v1')
    out.mkdir(exist_ok=False)
    sources = [
        ('eht_products.html', 'https://eventhorizontelescope.org/for-astronomers/data'),
        ('release_readme_page.html', 'https://datacommons.cyverse.org/browse/iplant/home/ckc/EHTC_M87-2018%2B2021_Jul2026/README.md'),
        ('axion2022v2.pdf', 'https://arxiv.org/pdf/2105.04572v2'),
        ('closure2023v1.pdf', 'https://arxiv.org/pdf/2311.01565v1'),
        ('jet2026v1.pdf', 'https://arxiv.org/pdf/2603.03244v1'),
    ]
    receipts = []
    for name, url in sources:
        row = dict(name=name, url=url)
        try:
            with urllib.request.urlopen(url, timeout=35) as response:
                data = response.read(12000001)
                row.update(status=response.status, final_url=response.url)
            assert len(data) <= 12000000
            if name.endswith('.pdf'):
                assert data.startswith(b'%PDF-')
            (out/name).write_bytes(data)
            row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            if name.endswith('.pdf'):
                subprocess.run(['pdftotext', '-layout', str(out/name), str(out/(name+'.txt'))],
                               check=True, timeout=30)
        except Exception as error:
            row['error'] = str(error)
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(sources=receipts,
            runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
