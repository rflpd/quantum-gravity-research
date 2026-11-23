"""Retire only four raw strain files from the documented closed local route."""

import argparse
import json
import shlex
import urllib.request
from datetime import datetime, timezone

from retire_ringdown_archive import ROOT, record, save

OUT = ROOT / 'data/retention/ringdown-strain-retired-v1'
RAW = ROOT / 'data/raw/gw250114-pilot'
NAMES = tuple(
    f'{prefix}_GWOSC_O4b_{rate}KHZ_R1-1420877824-4096.hdf5'
    for prefix in ('H-H1', 'L-L1') for rate in (4, 16)
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--delete', action='store_true')
    args = parser.parse_args()
    if OUT.exists():
        raise RuntimeError('Retirement already recorded; inspect it before proceeding.')
    payloads = []
    identities = {}
    for name in NAMES:
        path = RAW / name
        if path.is_symlink() or not path.is_file():
            raise RuntimeError(f'Not a regular payload: {path}')
        before = path.stat()
        identities[name] = (before.st_ino, before.st_size, before.st_mtime_ns)
        item = record(path)
        receipt = json.loads(path.with_name(name + '.receipt.json').read_text())
        if any(item[key] != receipt[key] for key in ('path', 'bytes', 'sha256')):
            raise RuntimeError(f'Acquisition receipt mismatch: {name}')
        request = urllib.request.Request(receipt['url'], method='HEAD')
        with urllib.request.urlopen(request, timeout=30) as response:
            status = response.status
            length = response.headers.get('Content-Length')
            if status != 200 or (length is not None and int(length) != item['bytes']):
                raise RuntimeError(f'Redownload endpoint mismatch: {name}')
            endpoint = {'status': status, 'content_length': length,
                        'final_url': response.url}
        item.update(original_receipt=receipt, source_check=endpoint,
                    restore_command='curl -L --fail -C - -o '
                    + shlex.quote(item['path']) + ' ' + shlex.quote(receipt['url']),
                    restore_verification='printf "%s  %s\\n" '
                    + shlex.quote(item['sha256']) + ' ' + shlex.quote(item['path'])
                    + ' | sha256sum -c -')
        payloads.append(item)
    kept = set()
    for pattern in ('docs/**/*.md', 'scripts/*.py', 'config/**/*', 'tests/*.py',
                    'data/derived/gw250114*/**/*', 'data/index/gw250114*',
                    'data/raw/gw250114-pilot/*'):
        kept.update(p for p in ROOT.glob(pattern) if p.is_file())
    kept.difference_update(RAW / name for name in NAMES)
    retained = [record(p) for p in sorted(kept)]
    manifest = {
        'utc': datetime.now(timezone.utc).isoformat(),
        'authorization': 'User requested deletion of proven dead ends with a record of attempts.',
        'reason': 'Independent ringdown route closed at convergence/cost and likelihood qualification gates. Not a rejection of the data or GR.',
        'closure_evidence': ['docs/physics_bridge_v3_milestone_20260915.md',
                             'docs/research_route_review_20260925.md',
                             'docs/target_selection_results_20260922.md'],
        'payloads': payloads, 'retained_evidence': retained,
        'warning': 'Raw-strain replay requires restoration and SHA256 verification. HEAD checks do not guarantee future availability. Historical acquisition totals are unchanged.',
    }
    print(json.dumps({'delete': args.delete, 'verified_bytes': sum(p['bytes'] for p in payloads),
                      'retained_files': len(retained)}))
    if not args.delete:
        return
    OUT.mkdir(parents=True, exist_ok=False)
    save(OUT / 'manifest.json', manifest)
    for item in payloads:
        path = ROOT / item['path']
        now = path.stat()
        if path.is_symlink() or (now.st_ino, now.st_size, now.st_mtime_ns) != identities[path.name]:
            raise RuntimeError(f'Payload changed: {path}')
        path.unlink()
        save(OUT / (path.name + '.deleted.json'), {
            'utc': datetime.now(timezone.utc).isoformat(), 'deleted': item['path'],
            'bytes': item['bytes'], 'sha256': item['sha256']})
    for item in retained:
        if record(ROOT / item['path']) != item:
            raise RuntimeError(f'Retained evidence changed: {item["path"]}')
    save(OUT / 'deletion.json', {
        'utc': datetime.now(timezone.utc).isoformat(),
        'deleted_bytes': sum(p['bytes'] for p in payloads),
        'retained_evidence_reverified': True, 'retained_files': len(retained)})
    print('Four exact payloads removed; retained evidence reverified.')


if __name__ == '__main__':
    main()
