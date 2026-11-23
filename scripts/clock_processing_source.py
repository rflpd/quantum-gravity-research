"""Retain a pinned related implementation without executing downloaded code."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen


def main():
    out = Path(__file__).resolve().parents[1]/'data/raw/clock-processing-source-v1'
    out.mkdir(exist_ok=False)
    rows = []
    def fetch(url, name):
        with urlopen(url, timeout=30) as r:
            payload = r.read(1024*1024+1)
            assert len(payload) <= 1024*1024
        (out/name).write_bytes(payload)
        rows.append({'url': url, 'name': name, 'bytes': len(payload),
                     'sha256': hashlib.sha256(payload).hexdigest(),
                     'utc': datetime.now(timezone.utc).isoformat()})
        (out/'receipt.json').write_text(json.dumps(rows, indent=2)+'\n')
        return payload
    base = 'https://api.github.com/repos/INRIM/tock-2025-analysis'
    commit = json.loads(fetch(base+'/commits/main', 'commit.json'))['sha']
    for name in ['README.md', '06-calc-clocks.py', '07-proc-clocks.py', 'pyproject.toml']:
        fetch(f'https://raw.githubusercontent.com/INRIM/tock-2025-analysis/{commit}/{name}', name)
    print(commit)
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
