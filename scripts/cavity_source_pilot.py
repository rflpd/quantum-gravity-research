"""Acquire one pinned Zenodo segment; inspect integrity, not significance."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/cavity-source-pilot-v1'
API = 'https://zenodo.org/api/records/5717954'
KEY = '833000_s_874000_s_data_for_fig_2.txt'


def fetch(url, limit):
    with urlopen(url, timeout=30) as response:
        body = response.read(limit + 1)
        if len(body) > limit:
            raise ValueError('Response exceeds acquisition limit')
        return body, response.geturl()


def main():
    OUT.mkdir(exist_ok=False)
    receipt = {'started_utc': datetime.now(timezone.utc).isoformat(),
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'status': 'incomplete', 'inference_performed': False}
    try:
        metadata, resolved = fetch(API, 1024 * 1024)
        record = json.loads(metadata)
        if record['id'] != 5717954:
            raise ValueError('Wrong record')
        (OUT / 'record.json').write_bytes(metadata)
        receipt['metadata'] = {'url': API, 'resolved_url': resolved,
                               'sha256': hashlib.sha256(metadata).hexdigest()}
        entry, = [item for item in record['files'] if item['key'] == KEY]
        if entry['size'] > 2 * 1024 * 1024:
            raise ValueError('Segment exceeds planned size')
        url = entry['links']['self']
        if not url.startswith(API + '/files/'):
            raise ValueError('Unexpected file host/path')
        body, resolved = fetch(url, 2 * 1024 * 1024)
        if len(body) != entry['size']:
            raise ValueError('Size mismatch')
        if entry['checksum'] != 'md5:' + hashlib.md5(body).hexdigest():
            raise ValueError('Repository checksum mismatch')
        (OUT / KEY).write_bytes(body)
        receipt['file'] = {'path': str((OUT / KEY).relative_to(ROOT)),
                           'url': url, 'resolved_url': resolved, 'bytes': len(body),
                           'repository_checksum': entry['checksum'],
                           'sha256': hashlib.sha256(body).hexdigest()}
        rows = [line.split() for line in body.decode('ascii').splitlines() if line.strip()]
        receipt['layout'] = {'rows': len(rows),
                             'column_counts': sorted({len(row) for row in rows}),
                             'first_three_rows': rows[:3], 'last_row': rows[-1]}
        receipt['status'] = 'acquired_integrity_checked_not_analysis_qualified'
    except Exception as error:
        receipt['error'] = f'{type(error).__name__}: {error}'
        raise
    finally:
        receipt['finished_utc'] = datetime.now(timezone.utc).isoformat()
        (OUT / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
