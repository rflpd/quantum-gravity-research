"""One checksum-pinned reference JSON, plain parsing only, no deserialization hooks."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import shutil
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = json.loads((ROOT/'data/derived/gw-input-audit-v1/manifest.json').read_text())['reference_output']
    out = ROOT/'data/raw/gw-reference-v1'
    if out.exists():
        raise RuntimeError('Existing acquisition; inspect receipt, do not overwrite')
    assert source['size'] <= 40*1024**2
    assert shutil.disk_usage(ROOT).free-source['size'] > 100*1024**3
    out.mkdir(parents=True)
    partial = out/(source['key']+'.partial')
    md5, sha = hashlib.md5(), hashlib.sha256()
    n = 0
    start = time.monotonic()
    receipt = dict(source=source, status='STARTED', utc=datetime.now(timezone.utc).isoformat())
    try:
        with urlopen(source['links']['self'], timeout=60) as response, partial.open('xb') as f:
            receipt['resolved_url'] = response.url
            for chunk in iter(lambda: response.read(1024**2), b''):
                if n+len(chunk) > source['size'] or time.monotonic()-start > 600:
                    raise RuntimeError('Size or time cap exceeded')
                f.write(chunk); md5.update(chunk); sha.update(chunk); n += len(chunk)
        assert n == source['size']
        assert 'md5:'+md5.hexdigest() == source['checksum']
        partial.rename(out/source['key'])
        receipt['status'] = 'VERIFIED'
    finally:
        receipt.update(bytes=n, md5=md5.hexdigest(), sha256=sha.hexdigest(),
                       elapsed_seconds=time.monotonic()-start,
                       cumulative_retained_source_bytes=3590859271+n)
        (out/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
        print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
