"""Bounded source snapshots only; no bulk measurements or author-code execution."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/clock-source-recheck-v1'
    out.mkdir(exist_ok=False)
    sources = {
        'campaign_metadata.json': 'https://zenodo.org/api/records/16539534',
        'gps_author_README.md': 'https://raw.githubusercontent.com/benroberts999/gps-analysis/4832c565e35ef8c4cf4629480b109bf8715b7e17/README.md',
        'jpl_index.html': 'https://sideshow.jpl.nasa.gov/pub/jpligsac/',
        'jpl_week729.html': 'https://sideshow.jpl.nasa.gov/pub/jpligsac/729/',
    }
    receipt = []
    for name, url in sources.items():
        row = {'name': name, 'url': url, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                payload = response.read(2*1024**2+1)
                if len(payload)>2*1024**2:
                    raise ValueError('source exceeds 2MiB cap')
                row.update(status=response.status, final_url=response.url,
                           bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
            (out/name).write_bytes(payload)
        except Exception as exc:
            row['error'] = str(exc)
        receipt.append(row)
        (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
