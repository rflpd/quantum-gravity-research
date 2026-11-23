#!/usr/bin/env python3
"""Strict inventory of the released FORMAT 1 rows, not a timing engine."""
from collections import Counter
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import shlex
import tarfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT/'data/raw/pulsar-sep-v1/Data.tar.bz2'
OUTPUT = ROOT/'data/derived/pulsar-sep-v1/rows.json'


def parse(text):
    rows, comments, header = [], 0, False
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('#'):
            comments += 1
            continue
        parts = shlex.split(line)
        if parts == ['FORMAT', '1'] and not header:
            header = True
            continue
        if not header or len(parts) != 15 or parts[5::2] != ['-i', '-r', '-gof', '-tobs', '-bw']:
            raise ValueError('Unrecognised released-row schema')
        frequency, mjd, error = map(Decimal, parts[1:4])
        if not all(x.is_finite() and x > 0 for x in (frequency, mjd, error)):
            raise ValueError('Invalid numeric column')
        rows.append({'identity': tuple(parts), 'mjd': mjd, 'frequency': frequency,
                     'error_us': error, 'observatory': parts[4]})
    if not header or not rows:
        raise ValueError('Missing FORMAT 1 header or data')
    return rows, comments


def audit(blob):
    groups, summary = {}, {}
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:bz2') as archive:
        for member in archive:
            if not member.name.endswith('.tim'):
                continue
            rows, comments = parse(archive.extractfile(member).read().decode('ascii'))
            groups['clipped' if '_clipped' in member.name else 'unclipped'] = rows
            identities = Counter(row['identity'] for row in rows)
            summary[member.name] = {
                'active_rows': len(rows), 'comment_lines': comments,
                'duplicate_rows': sum(count-1 for count in identities.values()),
                'min_mjd': str(min(r['mjd'] for r in rows)),
                'max_mjd': str(max(r['mjd'] for r in rows)),
                'observatories': dict(Counter(r['observatory'] for r in rows)),
                'in_closed_instrument_interval': sum(Decimal(58631) <= r['mjd'] <= Decimal(58780) for r in rows),
                'sorted_mjd': all(a['mjd'] <= b['mjd'] for a, b in zip(rows, rows[1:])),
            }
    if set(groups) != {'clipped', 'unclipped'}:
        raise ValueError('Expected both released selections')
    clipped = Counter(r['identity'] for r in groups['clipped'])
    parent = Counter(r['identity'] for r in groups['unclipped'])
    expected = Counter(r['identity'] for r in groups['unclipped']
                       if not Decimal(58631) <= r['mjd'] <= Decimal(58780))
    return {'files': summary, 'clipped_subset': not bool(clipped-parent),
            'exact_interval_mask': clipped == expected,
            'removed_active_rows': sum((parent-clipped).values()),
            'matches_published_active_count': sum(clipped.values()) == 12474}


def main():
    result = audit(ARCHIVE.read_bytes())
    result['hashes'] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (ARCHIVE, Path(__file__))}
    with OUTPUT.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
