"""Bounded read-only upstream source acquisition; never executes fetched code."""
import hashlib
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
from urllib.parse import quote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
COMMIT = 'ad45c1a24697e6654155da687ce223bc77263416'
FILES = ['bin/mcvt-effective-sample-size', 'bin/mcvt-sensitive-volume',
         'montecarlovt/utils.py', 'montecarlovt/io.py']


def main(summary=False):
    out = ROOT/('data/raw/gw-mixture-summary-v1' if summary else 'data/raw/gw-mixture-source-v1')
    files = ['montecarlovt/summary.py'] if summary else FILES
    previous = (json.loads((ROOT/'data/raw/gw-mixture-source-v1/receipt.json').read_text())
                ['cumulative_retained_source_bytes']) if summary else 3590815143
    if out.exists():
        raise RuntimeError('Existing snapshot; no automatic refetch')
    assert shutil.disk_usage(ROOT).free > 100*1024**3
    out.mkdir(parents=True)
    records = []
    try:
        for name in files:
            url = f'https://git.ligo.org/api/v4/projects/4440/repository/files/{quote(name, safe="")}/raw?ref={COMMIT}'
            with urlopen(url, timeout=45) as response:
                payload = response.read(512*1024+1)
                if len(payload) > 512*1024:
                    raise RuntimeError('Per-file 512KiB cap exceeded')
                resolved = response.url
            path = out/name.replace('/', '__')
            path.write_bytes(payload)
            records.append(dict(path=str(path.relative_to(ROOT)), url=url, resolved_url=resolved,
                                bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest()))
    finally:
        total = sum(r['bytes'] for r in records)
        receipt = dict(utc=datetime.now(timezone.utc).isoformat(), commit=COMMIT,
                       files=records, complete=len(records)==len(files),
                       retained_bytes=total, cumulative_retained_source_bytes=previous+total,
                       fetched_code_executed=False)
        (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--summary', action='store_true')
    main(parser.parse_args().summary)
