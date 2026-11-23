"""Freeze resolved wheel URLs without installing or implying fork equivalence."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1'


def main():
    raw = (DEST / 'runtime_resolution.json').read_bytes()
    report = json.loads(raw)
    rows = report['install']
    assert len(rows) == 48
    lines = ['# Wheel feasibility baseline only: NOT the author-pinned PyCBC fork.']
    for row in sorted(rows, key=lambda r: r['metadata']['name'].lower()):
        info = row['download_info']
        assert info['url'].endswith('.whl')
        sha = info['archive_info']['hashes']['sha256']
        assert len(sha) == 64
        lines.append(f"{row['metadata']['name']} @ {info['url']} --hash=sha256:{sha}")
    encoded = '\n'.join(lines)+'\n'
    target = DEST / 'runtime_wheels.lock'
    if target.exists():
        assert target.read_text() == encoded
    else:
        target.write_text(encoded)
    print('Wheels:', len(rows), 'resolution SHA256:', hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main()
