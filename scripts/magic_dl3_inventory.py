"""Audit observation identity without treating alternative IRFs as new data."""
import gzip
import json
from collections import defaultdict
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from astropy.io import fits


def main():
    observations = defaultdict(list)
    groups = []
    with ZipFile('data/raw/magic-dl3-v03-v1/magic_dl3_pdr1.zip') as archive:
        for name in archive.namelist():
            if not name.endswith('/obs-index.fits.gz'):
                continue
            group = name.split('/CrabNebula/')[1].rsplit('/', 1)[0]
            with fits.open(BytesIO(gzip.decompress(archive.read(name)))) as hdus:
                table = hdus[1].data
                ids = [int(row['OBS_ID']) for row in table]
                assert len(ids) == len(set(ids))
                for row in table:
                    assert row['TSTOP'] > row['TSTART']
                    observations[int(row['OBS_ID'])].append(dict(
                        group=group, start=float(row['TSTART']), stop=float(row['TSTOP'])))
                groups.append(dict(group=group, count=len(ids), ids=ids))
    duplicates = {str(k): v for k, v in observations.items() if len(v) > 1}
    time_mismatches = {k: v for k, v in duplicates.items()
                       if len({(r['start'], r['stop']) for r in v}) != 1}
    report = dict(groups=groups, index_rows=sum(g['count'] for g in groups),
                  unique_observation_ids=len(observations), duplicates=duplicates,
                  duplicate_id_time_mismatches=time_mismatches,
                  scope='Index identity/time check, not byte-level event identity or fit')
    out = Path('data/derived/magic-dl3-inventory-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ('groups', 'duplicates')}))
    print('Duplicate IDs:', list(duplicates))
    print('Time mismatches:', json.dumps(time_mismatches))


if __name__ == '__main__':
    main()
