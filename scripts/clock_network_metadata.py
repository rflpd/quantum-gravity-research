"""Bounded metadata-only acquisition for two named clock-network releases."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/clock-network-metadata-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for record in [17107693, 16539534]:
        url = f'https://zenodo.org/api/records/{record}'
        row = {'url': url, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urlopen(url, timeout=30) as response:
                payload = response.read(2*1024*1024+1)
                if len(payload) > 2*1024*1024:
                    raise ValueError('Metadata size cap exceeded')
                obj = json.loads(payload)
                row.update(status=response.status, bytes=len(payload),
                           sha256=hashlib.sha256(payload).hexdigest())
            (out/f'{record}.json').write_bytes(payload)
            row['files'] = [{'key': f['key'], 'size': f['size'],
                             'checksum': f['checksum'], 'links': f['links']}
                            for f in obj.get('files', [])]
        except HTTPError as error:
            row['status'] = error.code
        receipts.append(row)
        (out/'receipt.json').write_text(json.dumps(receipts, indent=2)+'\n')
    print(json.dumps(receipts, indent=2))


if __name__ == '__main__':
    main()
