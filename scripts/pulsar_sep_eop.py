#!/usr/bin/env python3
"""Acquire and qualify the provider's 14 C04 candidate, without installing it."""
from bisect import bisect_right
from datetime import date, datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
from urllib.request import urlopen

from pulsar_sep_rows import ROOT, ARCHIVE, parse as timing_rows

RAW = ROOT/'data/raw/pulsar-sep-eop-v1'
OUT = ROOT/'data/derived/pulsar-sep-eop-v1'
URL = 'https://hpiers.obspm.fr/iers/eop/eopc04_14/eopc04_IAU2000.62-now'
FORMAT = 'FORMAT(3(I4),I7,2(F11.6),2(F12.7),2(F11.6),2(F11.6),2(F11.7),2(F12.6))'


def parse(text):
    if FORMAT not in text or '14 C04' not in text:
        raise ValueError('Unqualified series/format')
    rows = []
    for line in text.splitlines():
        parts = line.split()
        if not parts or not parts[0].isdigit() or not 1962 <= int(parts[0]) < 3000:
            continue
        if len(parts) != 16:
            raise ValueError('Unexpected columns')
        year, month, day = map(int, parts[:3])
        values = tuple(map(Decimal, parts[3:]))
        if not all(x.is_finite() for x in values):
            raise ValueError('Nonfinite EOP')
        if values[0] != (date(year, month, day)-date(1858, 11, 17)).days:
            raise ValueError('Calendar/MJD mismatch')
        # Tempo2's loader ignores years before 1967.
        if year > 1966:
            rows.append(values)
    if not rows or any(b[0]-a[0] != 1 for a, b in zip(rows, rows[1:])):
        raise ValueError('Empty, duplicate, unordered or gapped daily table')
    return rows


def audit(blob, old_blob):
    rows, old = parse(blob.decode('ascii')), parse(old_blob.decode('ascii'))
    epochs = [r[0] for r in rows]
    with tarfile.open(ARCHIVE) as archive:
        member = next(m for m in archive if '_clipped' in m.name and m.name.endswith('.tim'))
        observations, _ = timing_rows(archive.extractfile(member).read().decode('ascii'))
    for obs in observations:
        index = bisect_right(epochs, obs['mjd'])
        if not 0 < index < len(rows):
            raise ValueError('Observation lacks strict upper/lower bracket')
    old_map = {r[0]: r for r in old}
    low = min(r['mjd'] for r in observations).to_integral_value(rounding='ROUND_FLOOR')
    common = [r for r in rows if r[0] in old_map and r[0] >= low]
    if not common:
        raise ValueError('No overlap comparison')
    maxima = [max(abs(r[k]-old_map[r[0]][k]) for r in common) for k in (1, 2, 3)]
    return dict(loaded_daily_nodes=len(rows), first_mjd=str(epochs[0]), last_mjd=str(epochs[-1]),
                bracketed_observations=len(observations), all_observations_bracketed=True,
                old_last_mjd=str(old[-1][0]), old_uncovered_observations=sum(r['mjd']>=old[-1][0] for r in observations),
                common_relevant_nodes=len(common), max_overlap_difference=dict(zip(('xp_arcsec','yp_arcsec','UT1_UTC_seconds'),map(str,maxima))),
                original_author_input_established=False, installed=False)


def main():
    if RAW.exists() or OUT.exists():
        raise FileExistsError('Preserve acquisition')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('Disk reserve')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    record = dict(url=URL, started_utc=datetime.now(timezone.utc).isoformat(), status='STARTED')
    try:
        with urlopen(URL, timeout=30) as response:
            blob = response.read(5*1024**2+1)
            record.update(final_url=response.url, headers=dict(response.headers))
        if len(blob)>5*1024**2:
            raise ValueError('Download cap')
        path = RAW/'eopc04_IAU2000.62-now'
        with path.open('xb') as stream:
            stream.write(blob)
        record.update(status='RECEIVED', path=str(path.relative_to(ROOT)), bytes=len(blob), sha256=hashlib.sha256(blob).hexdigest())
    finally:
        with (OUT/'acquisition.json').open('x') as stream:
            json.dump(record,stream,indent=2)
    old = ROOT/'.tools/pulsar-reconstruction-v1/tempo2/T2runtime/earth/eopc04_IAU2000.62-now'
    result = audit(blob, old.read_bytes())
    result['hashes'] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (path, old, ARCHIVE, Path(__file__))}
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
