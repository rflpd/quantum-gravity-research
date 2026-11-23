"""Retire one explicitly approved closed-branch payload, preserving receipts."""

import argparse
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/physics-bridge-references/TGR_companion_S250114ax_results.tar.gz'
OUT = ROOT / 'data/retention/ringdown-retired-v1'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def record(path):
    return {'path': str(path.relative_to(ROOT)), 'bytes': path.stat().st_size,
            'sha256': digest(path)}


def save(path, value):
    with path.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--delete', action='store_true')
    args = parser.parse_args()
    receipt_path = RAW.with_name(RAW.name + '.receipt.json')
    receipt = json.loads(receipt_path.read_text())
    assert RAW.is_file() and not RAW.is_symlink()
    before = RAW.stat()
    payload = record(RAW)
    assert payload['sha256'] == receipt['sha256']
    assert payload['bytes'] == receipt['bytes'] == receipt['publisher_size']
    subset = json.loads((ROOT / 'data/index/gw250114_reference_subset_manifest.json').read_text())
    assert subset['archive_sha256'] == payload['sha256']
    for item in subset['products']:
        assert record(ROOT / item['path'])['sha256'] == item['sha256']
    kept = {receipt_path, Path(__file__).resolve()}
    for pattern in ('data/derived/gw250114-reference/**/*',
                    'data/raw/physics-bridge-references/reviewed_subset/*',
                    'data/raw/physics-bridge-references/beyond-kerr-subset-v1/**/*',
                    'data/raw/physics-bridge-references/multimode_configs_v1/*',
                    'data/index/gw250114*.json', 'docs/physics_bridge*.md'):
        kept.update(p for p in ROOT.glob(pattern) if p.is_file())
    kept.add(ROOT / 'docs/research_route_review_20260925.md')
    retained = [record(p) for p in sorted(kept)]
    manifest = {
        'utc': datetime.now(timezone.utc).isoformat(),
        'authorization': 'User: just delete things that have proven dead ends and keep track of what we have tried',
        'reason': 'Local independent ringdown route stopped at convergence/cost and likelihood qualification gates; not a scientific rejection of ringdown data or GR.',
        'closure_evidence': ['docs/research_route_review_20260925.md', 'docs/physics_bridge_v3_milestone_20260915.md'],
        'payload': payload, 'original_receipt': receipt,
        'restore_command': f"curl -L --fail -C - -o '{payload['path']}' '{receipt['url']}'",
        'restore_verification': f"printf '%s  %s\\n' '{payload['sha256']}' '{payload['path']}' | sha256sum -c -",
        'retained_evidence': retained,
        'warning': 'Archive-dependent extraction scripts need restoration first. Existing outputs remain intact. Historical acquisition totals are not current storage totals.',
    }
    print(json.dumps({'verified_bytes': payload['bytes'], 'retained_files': len(retained), 'delete': args.delete}))
    if not args.delete:
        return
    OUT.mkdir(parents=True, exist_ok=False)
    save(OUT / 'manifest.json', manifest)
    # Only this exact, previously hashed inode may be removed.
    now = RAW.stat()
    assert (now.st_ino, now.st_size, now.st_mtime_ns) == (before.st_ino, before.st_size, before.st_mtime_ns)
    RAW.unlink()
    assert not RAW.exists()
    for item in retained:
        assert record(ROOT / item['path']) == item
    save(OUT / 'deletion.json', {'utc': datetime.now(timezone.utc).isoformat(),
         'deleted': payload, 'retained_evidence_reverified': True})
    print('Deleted exact payload; retained evidence reverified.')


if __name__ == '__main__':
    main()
