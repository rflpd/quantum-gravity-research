"""Retain pinned author source as data; never import or execute it."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/gps-source-gate-v1'
    out.mkdir(exist_ok=False)
    base = 'https://raw.githubusercontent.com/benroberts999/gps-analysis/4832c565e35ef8c4cf4629480b109bf8715b7e17/'
    records = []
    for name in ['AnalyseGPS.py', 'analyse_gps_sats.ipynb']:
        url = base+name
        with urllib.request.urlopen(url, timeout=30) as response:
            payload = response.read(4*1024**2+1)
            assert len(payload) <= 4*1024**2
            status = response.status
        (out/name).write_bytes(payload)
        records.append({'url': url, 'name': name, 'bytes': len(payload), 'status': status,
                        'sha256': hashlib.sha256(payload).hexdigest(),
                        'utc': datetime.now(timezone.utc).isoformat()})
        (out/'receipt.json').write_text(json.dumps(records, indent=2)+'\n')
        print(records[-1], flush=True)
    notebook = json.loads((out/'analyse_gps_sats.ipynb').read_text())
    for index, cell in enumerate(notebook['cells']):
        source = ''.join(cell.get('source', []))
        if cell['cell_type'] == 'code':
            print('CELL', index, source[:3500])


if __name__ == '__main__':
    main()
