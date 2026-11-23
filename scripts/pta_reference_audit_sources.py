"""Snapshot public reference-audit metadata without executing remote code."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path(__file__).resolve().parents[1] / 'data/raw/pta-reference-audit-v1'
    out.mkdir(exist_ok=False)
    urls = {
        'update_issue.json': 'https://api.github.com/repos/andrea-mitridate/PTArcade/issues/72',
        'update_comments.json': 'https://api.github.com/repos/andrea-mitridate/PTArcade/issues/72/comments?per_page=100',
        'companion_commit.json': 'https://api.github.com/repos/nanograv/15yr_stochastic_analysis/commits/a3e8b8776a646208ca2d307f83c20bc70e029933',
        'release.json': 'https://zenodo.org/api/records/21844115',
    }
    rows = []
    for name, url in urls.items():
        row = dict(name=name, url=url, utc=datetime.now(timezone.utc).isoformat())
        try:
            with urllib.request.urlopen(url, timeout=25) as response:
                payload = response.read(4 * 1024**2 + 1)
                row['status'] = response.status
            if len(payload) > 4 * 1024**2:
                raise ValueError('Size cap exceeded')
            json.loads(payload)
            (out / name).write_bytes(payload)
            row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        except Exception as error:
            row['error'] = str(error)
        rows.append(row)
        (out / 'receipts.json').write_text(json.dumps(rows, indent=2) + '\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
