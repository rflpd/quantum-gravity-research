"""Retain bounded, pinned configuration evidence; do not execute notebooks."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/pta-config-sources-v1'
    out.mkdir(exist_ok=False)
    commit = 'a3e8b8776a646208ca2d307f83c20bc70e029933'
    base = 'https://raw.githubusercontent.com/nanograv/15yr_stochastic_analysis/' + commit + '/'
    sources = [(p.replace('/', '__'), base + p) for p in (
        'README.md', 'known_issues.md', 'tutorials/parameter_est.ipynb',
        'data_release/figure_4/README.md', 'data_release/figure_4/figure_4.ipynb')]
    sources.append(('erratum.pdf', 'https://iopscience.iop.org/article/10.3847/2041-8213/ae8764/pdf'))
    rows = []
    for name, url in sources:
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=25) as response:
                payload = response.read(8 * 1024**2 + 1)
                row.update(status=response.status, final_url=response.url)
            if len(payload) > 8 * 1024**2:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not payload.startswith(b'%PDF-'):
                raise ValueError('Not a PDF')
            if name.endswith('.ipynb'):
                assert isinstance(json.loads(payload)['cells'], list)
            (out / name).write_bytes(payload)
            row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out / 'receipts.json').write_text(json.dumps(rows, indent=2) + '\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
