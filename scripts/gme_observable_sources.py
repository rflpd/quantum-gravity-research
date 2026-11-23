"""Bounded source capture for the channel observable audit; no bulk data."""
import datetime
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/raw/gme-observable-audit-v1'
    out.mkdir(exist_ok=False)
    rows = []
    for name, url in (
        ('proposal-v2.html', 'https://arxiv.org/html/2502.03489v2'),
        ('lattice-record.json', 'https://zenodo.org/api/records/10995225'),
    ):
        row = dict(name=name, url=url, utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'local-research-source-audit/1.0'})
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = response.read(2_000_001)
                if len(payload) > 2_000_000:
                    raise ValueError('Source exceeds 2 MB cap')
                if name.endswith('.json'):
                    record = json.loads(payload)
                    row['files'] = [dict(name=f['key'], size=f['size'], checksum=f['checksum'], links=f['links']) for f in record.get('files', [])]
                row.update(status=response.status, final_url=response.url,
                           bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
                (out/name).write_bytes(payload)
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
    receipt = dict(runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), sources=rows)
    (out/'receipts.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt))


if __name__ == '__main__':
    main()
