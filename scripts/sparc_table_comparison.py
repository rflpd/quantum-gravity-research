"""Compare original author Table 2 with rotation ZIP, without changing cuts."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
import zipfile

import numpy as np
from astropy.table import Table


def compare_arrays(left, right):
    if left.shape != right.shape:
        return dict(same_shape=False, left_shape=list(left.shape),
                    right_shape=list(right.shape), exact=False)
    if not np.isfinite(left).all() or not np.isfinite(right).all():
        raise ValueError('Nonfinite source values')
    return dict(same_shape=True, exact=bool(np.array_equal(left, right)),
                unequal_by_column=np.sum(left != right, axis=0).tolist(),
                maximum_absolute_difference=np.max(np.abs(left-right), axis=0).tolist())


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/sparc-table-comparison-v1'
    raw.mkdir(exist_ok=False)
    name = 'MassModels_Lelli2016c.mrt'
    url = 'https://astroweb.case.edu/SPARC/' + name
    with urllib.request.urlopen(url, timeout=30) as response:
        payload = response.read(4*1024**2+1)
        receipt = dict(url=url, final_url=response.url, status=response.status,
                       utc=datetime.now(timezone.utc).isoformat())
    if len(payload) > 4*1024**2 or not payload.startswith(b'Title: SPARC:'):
        raise ValueError('Unexpected source payload')
    receipt.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
    (raw / name).write_bytes(payload)
    (raw / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    # Explicit whitespace schema follows the inspected Table 2 header.
    columns = ['ID', 'D', 'R', 'Vobs', 'e_Vobs', 'Vgas', 'Vdisk', 'Vbul',
               'SBdisk', 'SBbul']
    table = Table.read(raw / name, format='ascii.no_header', data_start=25,
                       names=columns, guess=False)
    previous = root / 'data/raw/sparc-source-gate-v1'
    for item in json.loads((previous / 'receipts.json').read_text()):
        assert hashlib.sha256((previous / item['name']).read_bytes()).hexdigest() == item['sha256']
    records = []
    with zipfile.ZipFile(previous / 'Rotmod_LTG.zip') as archive:
        ids = sorted(set(str(value) for value in table['ID']))
        assert set(archive.namelist()) == {value+'_rotmod.dat' for value in ids}
        for galaxy in ids:
            subset = table[table['ID'] == galaxy]
            left = np.column_stack([subset[c] for c in columns[2:]])
            content = archive.read(galaxy+'_rotmod.dat')
            right = np.loadtxt(io.BytesIO(content), ndmin=2)
            header = content.decode('ascii').splitlines()[0].split()
            assert header[:3] == ['#', 'Distance', '='] and header[-1] == 'Mpc'
            distance = float(header[3])
            result = compare_arrays(left, right)
            result.update(galaxy=galaxy, rows=len(left),
                          distance_exact=bool(np.all(subset['D'] == distance)))
            records.append(result)
    result = dict(source=receipt, columns=columns[2:], galaxies=len(records),
                  rows=len(table), all_values_exact=all(r['exact'] for r in records),
                  all_distances_exact=all(r['distance_exact'] for r in records),
                  comparison='same galaxy and original row order; no tolerance or rounding',
                  membership=records)
    out = root / 'data/derived/sparc-table-comparison-v1'
    out.mkdir(exist_ok=False)
    (out / 'comparison.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'membership'}, indent=2))
    print(json.dumps([r for r in records if not r['exact'] or not r['distance_exact']], indent=2))


if __name__ == '__main__':
    main()
