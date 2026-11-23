"""Acquire the prespecified next-lower-resolution SXS pair with receipts."""
import hashlib
import json
from pathlib import Path

from scripts.holometer_source_fetch import main as fetch


def main():
    out = Path('data/raw/direct-wave-resolution-v1')
    selections = (
        ('0305', 'Lev5', Path('data/raw/direct-wave-sxs-records-v2/0305.json')),
        ('0178', 'Lev4', Path('data/raw/direct-wave-sxs-0178-v1/record.json')),
    )
    sources, expected = {}, []
    for sim, level, path in selections:
        record = json.loads(path.read_text())
        for suffix in ('metadata.json', 'Strain_N2.json', 'Strain_N2.h5'):
            key = f'{level}:{suffix}'
            item = next(f for f in record['files'] if f['key'] == key)
            name = f'{sim}_{suffix}'
            sources[name] = item['links']['self']
            expected.append(dict(name=name, key=key, record=str(path),
                                 record_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                                 size=item['size'], checksum=item['checksum']))
    fetch(out, sources)
    checks = []
    for item in expected:
        path = out / item['name']
        row = dict(item)
        if path.exists():
            payload = path.read_bytes()
            row.update(size_ok=len(payload) == item['size'],
                       checksum_ok='md5:' + hashlib.md5(payload).hexdigest() == item['checksum'])
        else:
            row.update(size_ok=False, checksum_ok=False)
        checks.append(row)
    (out / 'validation.json').write_text(json.dumps(checks, indent=2) + '\n')
    assert all(r['size_ok'] and r['checksum_ok'] for r in checks), checks
    print('All six publisher size and checksum checks passed.')


if __name__ == '__main__':
    main()
