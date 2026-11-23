"""Bounded SGWB source acquisition; author scripts are retained, never executed."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://dcc.ligo.org/public/0204/G2502630/001/'
SOURCES = [
    ('release.html', 'https://dcc.ligo.org/LIGO-G2502630/public', 1024**2),
    ('figure_2.py', BASE + 'figure_2.py', 65536),
    ('plot_spectrum_O1_O4a.py', BASE + 'plot_spectrum_O1_O4a.py', 65536),
    ('O4bc1_Isotropic.pdf', 'https://dcc.ligo.org/public/0207/P2600217/010/O4bc1_Isotropic.pdf', 8*1024**2),
]


def main():
    out = ROOT / 'data/raw/sgwb-source-gate-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url, cap in SOURCES:
        item = {'name': name, 'url': url, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(cap + 1)
                item.update(status=response.status, final_url=response.url)
            if len(data) > cap:
                raise ValueError('Size cap exceeded')
            if name.endswith('.pdf') and not data.startswith(b'%PDF'):
                raise ValueError('Not a PDF')
            (out / name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
        (out / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
        print(json.dumps(item), flush=True)


if __name__ == '__main__':
    main()
